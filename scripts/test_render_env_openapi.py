"""Regression checks for environment-specific OpenAPI generation."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
IMAGE_PATHS = ("/v1/images/generations", "/v1/images/edits")
EMBEDDING_PATH = "/v1/embeddings"
RESPONSE_PATH = "/v1/responses"
MESSAGES_PATH = "/v1/messages"
FULL_RESPONSE_EXAMPLES = {
    "default",
    "streaming",
    "image_url_input",
    "image_data_url_input",
    "file_url_input",
    "file_base64_input",
}
FULL_RESPONSE_DETAILS = {
    ("global", "en", vendor)
    for vendor in ("anthropic", "google", "minimax", "moonshotai")
} | {
    ("global", "zh", vendor)
    for vendor in ("anthropic", "google", "minimax", "moonshotai")
}
FULL_MESSAGE_DETAILS = {
    ("global", lang, vendor)
    for lang in ("en", "zh")
    for vendor in ("google", "dashscope", "minimax", "zai")
}
ENV_MODEL_FILES = {
    "cn": ROOT / "scripts/data/cn_model_info.json",
    "global": ROOT / "scripts/data/global_model_info.json",
}


def read_yaml(path):
    return json.loads(subprocess.check_output(
        ["ruby", "-r", "yaml", "-r", "json", "-e",
         "puts JSON.generate(YAML.load_file(ARGV.fetch(0)))", str(path)],
        text=True,
    ))


def capability_vendors(env, paths):
    payload = json.loads(ENV_MODEL_FILES[env].read_text(encoding="utf-8"))
    vendors = set()
    for item in payload.get("data", []):
        info = item.get("model_info") or {}
        vendor = (info.get("original_provider") or "").strip().lower()
        model_name = (item.get("model_name") or "").strip()
        endpoints = info.get("supported_endpoints") or []
        if vendor and model_name and "/" not in model_name and any(path in endpoints for path in paths):
            vendors.add(vendor)
    return vendors


def image_vendors(env):
    return capability_vendors(env, IMAGE_PATHS)


class ImageTemplateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.specs = []
        for env in ("cn", "global"):
            output = Path(cls.temp.name) / env
            subprocess.run(
                ["ruby", str(ROOT / "scripts/render_env_openapi.rb"), env, str(output)],
                check=True,
            )
            for path in sorted(output.glob("*/openapi/*.yaml")):
                if path.stem != "_common":
                    cls.specs.append((env, path.parent.parent.name, path.stem, read_yaml(path)))

    def test_other_providers_do_not_inherit_gpt_image_parameters(self):
        covered = set()
        for env, lang, vendor, spec in self.specs:
            if vendor == "openai":
                continue
            for path in IMAGE_PATHS:
                if path not in spec["paths"]:
                    continue
                with self.subTest(env=env, lang=lang, vendor=vendor, path=path):
                    operation = spec["paths"][path]["post"]
                    self.assertNotIn("gpt-image-2", json.dumps(operation))
                    for content in operation["requestBody"]["content"].values():
                        self.assertIn("$ref", content["schema"])
                    if vendor in ("dashscope", "zai"):
                        self.assertNotIn("text/event-stream", operation["responses"]["200"]["content"])
                    covered.add((env, lang, vendor))
        expected = {
            (env, lang, vendor)
            for env in ("cn", "global")
            for lang in ("en", "zh")
            for vendor in image_vendors(env)
            if vendor != "openai"
        }
        self.assertEqual(covered, expected)

    def test_openai_keeps_its_dedicated_image_operations(self):
        covered = set()
        for env, lang, vendor, spec in self.specs:
            if vendor != "openai" or not any(path in spec["paths"] for path in IMAGE_PATHS):
                continue
            template = read_yaml(ROOT / "docs/templates" / lang / "openapi/openai.yaml")
            for path in IMAGE_PATHS:
                with self.subTest(env=env, lang=lang, path=path):
                    self.assertEqual(spec["paths"][path], template["paths"][path])
                    self.assertIn("gpt-image-2", json.dumps(spec["paths"][path]))
            covered.add((env, lang))
        expected = {
            (env, lang)
            for env in ("cn", "global")
            for lang in ("en", "zh")
            if "openai" in image_vendors(env)
        }
        self.assertEqual(covered, expected)

    def test_embeddings_follow_the_model_endpoint_inventory(self):
        covered = set()
        for env, lang, vendor, spec in self.specs:
            if EMBEDDING_PATH not in spec["paths"]:
                continue
            with self.subTest(env=env, lang=lang, vendor=vendor):
                operation = spec["paths"][EMBEDDING_PATH]["post"]
                self.assertEqual(operation["tags"], [f"embeddings_{vendor}"])
                self.assertIn("CreateEmbeddingRequest", json.dumps(operation))
                covered.add((env, lang, vendor))

        expected = {
            (env, lang, vendor)
            for env in ("cn", "global")
            for lang in ("en", "zh")
            for vendor in capability_vendors(env, (EMBEDDING_PATH,))
        }
        self.assertEqual(covered, expected)

    def test_deepseek_responses_only_publish_text_examples_in_both_languages(self):
        examples_by_env = {}
        for env, lang, vendor, spec in self.specs:
            if vendor != "deepseek" or RESPONSE_PATH not in spec["paths"]:
                continue
            examples = spec["paths"][RESPONSE_PATH]["post"]["requestBody"]["content"]["application/json"]["examples"]
            with self.subTest(env=env, lang=lang):
                self.assertEqual(set(examples), {"default", "streaming"})
                for example in examples.values():
                    value = example["value"]
                    self.assertNotIn("input_image", json.dumps(value))
                    self.assertNotIn("input_file", json.dumps(value))
            examples_by_env.setdefault(env, {})[lang] = {
                name: example["value"] for name, example in examples.items()
            }
        self.assertIn("global", examples_by_env)
        for env, examples in examples_by_env.items():
            self.assertEqual(examples["en"], examples["zh"], env)

    def test_bge_m3_does_not_inherit_adjustable_dimensions(self):
        covered = set()
        for env, lang, vendor, spec in self.specs:
            if EMBEDDING_PATH not in spec["paths"]:
                continue
            examples = spec["paths"][EMBEDDING_PATH]["post"]["requestBody"]["content"]["application/json"]["examples"]
            for example in examples.values():
                value = example["value"]
                if value.get("model") == "bge-m3":
                    with self.subTest(env=env, lang=lang, vendor=vendor):
                        self.assertNotIn("dimensions", value)
                    covered.add((env, lang))
        self.assertTrue({("cn", "en"), ("cn", "zh")} <= covered)

    def test_full_responses_details_are_scoped_to_requested_global_pages(self):
        covered = set()
        for env, lang, vendor, spec in self.specs:
            if vendor == "openai" or RESPONSE_PATH not in spec["paths"]:
                continue
            operation = spec["paths"][RESPONSE_PATH]["post"]
            examples = set(operation["requestBody"]["content"]["application/json"]["examples"])
            key = (env, lang, vendor)
            with self.subTest(env=env, lang=lang, vendor=vendor):
                if key in FULL_RESPONSE_DETAILS:
                    self.assertEqual(examples, FULL_RESPONSE_EXAMPLES)
                    covered.add(key)
                else:
                    self.assertEqual(examples, {"default", "streaming"})
        self.assertEqual(covered, FULL_RESPONSE_DETAILS)

    def test_full_messages_details_are_scoped_to_requested_global_pages(self):
        covered = set()
        for env, lang, vendor, spec in self.specs:
            if MESSAGES_PATH not in spec["paths"]:
                continue
            operation = spec["paths"][MESSAGES_PATH]["post"]
            content = operation["responses"]["200"]["content"]
            examples = set(operation["requestBody"]["content"]["application/json"]["examples"])
            key = (env, lang, vendor)
            with self.subTest(env=env, lang=lang, vendor=vendor):
                if key in FULL_MESSAGE_DETAILS:
                    self.assertEqual(examples, {"default", "streaming", "system_prompt", "tool_calling"})
                    self.assertIn("text/event-stream", content)
                    covered.add(key)
                else:
                    self.assertEqual(examples, {"default"})
                    self.assertNotIn("text/event-stream", content)
        self.assertEqual(covered, FULL_MESSAGE_DETAILS)

    def test_gemini_native_uses_documented_request_and_response_schemas(self):
        google_specs = {
            lang: spec
            for env, lang, vendor, spec in self.specs
            if env == "global" and vendor == "google"
        }
        self.assertEqual(set(google_specs), {"en", "zh"})
        for lang, spec in google_specs.items():
            for path in ("/v1/models/{model}:generateContent", "/v1/models/{model}:streamGenerateContent"):
                with self.subTest(lang=lang, path=path):
                    operation = spec["paths"][path]["post"]
                    self.assertEqual(
                        operation["requestBody"]["content"]["application/json"]["schema"]["$ref"],
                        "#/components/schemas/GeminiGenerateContentRequest",
                    )
                    self.assertEqual(
                        operation["responses"]["200"]["content"]["application/json"]["schema"]["$ref"],
                        "#/components/schemas/GeminiGenerateContentResponse",
                    )


if __name__ == "__main__":
    unittest.main()

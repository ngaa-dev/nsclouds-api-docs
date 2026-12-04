"""Regression checks for environment-specific OpenAPI generation."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
IMAGE_PATHS = ("/v1/images/generations", "/v1/images/edits")
EMBEDDING_PATH = "/v1/embeddings"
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


if __name__ == "__main__":
    unittest.main()

"""Regression checks for generated Markdown model lists and API blocks."""

import json
import re
import unittest
from pathlib import Path

import generate_env_docs


class GeneratedMarkdownTests(unittest.TestCase):
    def test_provider_prefixed_model_aliases_are_excluded(self):
        payload = json.loads(generate_env_docs.ENV_MODEL_FILES["cn"].read_text(encoding="utf-8"))
        prefixed_names = {
            item.get("model_name", "")
            for item in payload.get("data", [])
            if "/" in (item.get("model_name") or "")
        }
        self.assertTrue(prefixed_names)

        records = generate_env_docs.load_model_records("cn")
        self.assertFalse({record.model_name for record in records} & prefixed_names)
        self.assertTrue(all("/" not in record.model_name for record in records))

    def test_cn_embeddings_match_the_latest_inventory(self):
        env_index = generate_env_docs.build_env_index("cn")
        self.assertEqual(env_index["embedding_vendors"], ["dashscope", "openai"])
        self.assertEqual(
            generate_env_docs.models_for_capability(env_index, "dashscope", "embeddings"),
            ["Qwen3-Embedding-V4"],
        )
        self.assertEqual(
            generate_env_docs.models_for_capability(env_index, "openai", "embeddings"),
            ["bge-m3"],
        )

    def test_openai_messages_keeps_section_three_api_details(self):
        env_index = generate_env_docs.build_env_index("global")
        models = generate_env_docs.models_for_capability(env_index, "openai", "messages")

        english = generate_env_docs.build_capability_page("global", "en", "openai", "messages", models)
        self.assertIn("### 3. API Details", english)
        self.assertIn('spec="openai-en-global" path="/v1/messages" method="post"', english)

        chinese = generate_env_docs.build_capability_page("global", "zh", "openai", "messages", models)
        self.assertIn("### 3. 接口详情", chinese)
        self.assertIn('spec="openai-zh-global" path="/v1/messages" method="post"', chinese)

    def test_generated_cn_pages_match_the_latest_inventory(self):
        env_index = generate_env_docs.build_env_index("cn")
        expected_pages = {}

        for vendor in env_index["chat_vendors"]:
            for capability in env_index["chat_capabilities"][vendor]:
                expected_pages[Path("conversation") / vendor / generate_env_docs.chat_capability_filename(capability)] = (
                    vendor,
                    capability,
                )

        for index_key, directory, capability in (
            ("image_gen_vendors", "image-generations", "image_generations"),
            ("image_edit_vendors", "image-edits", "image_edits"),
            ("audio_vendors", "audio-transcriptions", "audio_transcriptions"),
            ("embedding_vendors", "embeddings", "embeddings"),
        ):
            for vendor in env_index[index_key]:
                expected_pages[Path(directory) / f"{vendor}.md"] = (vendor, capability)

        for lang in generate_env_docs.LANGS:
            base = generate_env_docs.DOCS_DIR / "cn" / lang
            actual_pages = {
                path.relative_to(base)
                for directory in ("conversation", "image-generations", "image-edits", "audio-transcriptions", "embeddings")
                for path in (base / directory).rglob("*.md")
                if path.name != "README.md"
            }
            self.assertEqual(actual_pages, set(expected_pages), lang)

            summary = (base / "SUMMARY.md").read_text(encoding="utf-8")
            for relative_path, (vendor, capability) in expected_pages.items():
                content = (base / relative_path).read_text(encoding="utf-8")
                actual_models = re.findall(r"^\* `([^`]+)`$", content, re.MULTILINE)
                expected_models = generate_env_docs.models_for_capability(env_index, vendor, capability)
                self.assertEqual(actual_models, expected_models, str(relative_path))
                self.assertTrue(all("/" not in model for model in actual_models), str(relative_path))
                self.assertIn(f"]({relative_path.as_posix()})", summary)

                spec_vendor = generate_env_docs.openapi_spec_vendor(vendor, capability)
                for api_path in generate_env_docs.openapi_path(capability):
                    self.assertIn(
                        f'spec="{spec_vendor}-{lang}-cn" path="{api_path}" method="post"',
                        content,
                        str(relative_path),
                    )


if __name__ == "__main__":
    unittest.main()

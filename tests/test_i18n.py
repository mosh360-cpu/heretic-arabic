# SPDX-License-Identifier: AGPL-3.0-or-later

import os
import string
import sys
import unittest
from unittest.mock import patch

from heretic.config import Settings
from heretic.i18n import MESSAGES, message


class I18nTests(unittest.TestCase):
    def test_arabic_checkpoint_message(self) -> None:
        rendered = message("ar", "checkpoint_prompt")
        self.assertIn("المتابعة", rendered)

    def test_arabic_model_saved_message_interpolates_path(self) -> None:
        rendered = message("ar", "model_saved", path="/tmp/model")
        self.assertIn("/tmp/model", rendered)
        self.assertIn("حُفظ", rendered)

    def test_arabic_interactive_prompts(self) -> None:
        self.assertEqual(message("ar", "trial_prompt"), "أي محاولة تريد استخدامها؟")
        self.assertEqual(message("ar", "public"), "عام")
        self.assertEqual(message("ar", "private"), "خاص")
        self.assertEqual(
            message("ar", "benchmark_only", model_type="عربي-واضح"),
            "قياس النموذج عربي-واضح فقط",
        )

    def test_arabic_preset_privacy_defaults(self) -> None:
        with (
            patch.dict(os.environ, {"HERETIC_CONFIG_FILE": "config.arabic.toml"}),
            patch.object(sys, "argv", ["heretic"]),
        ):
            settings = Settings(model="dummy")
        self.assertTrue(settings.upload_repo_private)
        self.assertEqual(settings.upload_reproducibility_information, "none")
        self.assertFalse(settings.enable_shell)

    def test_english_and_arabic_key_sets_match(self) -> None:
        self.assertEqual(set(MESSAGES["en"]), set(MESSAGES["ar"]))

    def test_all_arabic_templates_are_format_valid(self) -> None:
        for key, template in MESSAGES["ar"].items():
            fields = {
                field_name
                for _, field_name, _, _ in string.Formatter().parse(template)
                if field_name
            }
            values = {field_name: "اختبار" for field_name in fields}
            with self.subTest(key=key):
                rendered = template.format(**values)
                self.assertIsInstance(rendered, str)

    def test_unknown_language_falls_back_to_english(self) -> None:
        rendered = message("fr", "checkpoint_prompt")  # type: ignore[arg-type]
        self.assertEqual(rendered, "How would you like to proceed?")

# SPDX-License-Identifier: AGPL-3.0-or-later

import unittest

from heretic.i18n import message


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

    def test_unknown_language_falls_back_to_english(self) -> None:
        rendered = message("fr", "checkpoint_prompt")  # type: ignore[arg-type]
        self.assertEqual(rendered, "How would you like to proceed?")

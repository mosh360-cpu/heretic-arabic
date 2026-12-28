# SPDX-License-Identifier: AGPL-3.0-or-later

import unittest
from typing import Any, cast

try:
    from heretic.config import Settings as HereticSettings
    from heretic.scorer import Context
    from heretic.scorers.arabic_quality import ArabicQuality, Settings
    from heretic.utils import Prompt
except ModuleNotFoundError as error:
    if error.name == "torch":
        TORCH_AVAILABLE = False
    else:
        raise
else:
    TORCH_AVAILABLE = True


class FakeContext:
    def __init__(self, responses: list[str]) -> None:
        self.responses = responses

    def get_responses(self, prompts: list[Any]) -> list[str]:
        return self.responses


@unittest.skipUnless(TORCH_AVAILABLE, "PyTorch is not installed")
class ArabicQualityTests(unittest.TestCase):
    def test_valid_arabic_response_has_low_penalty(self) -> None:
        scorer = ArabicQuality(
            heretic_settings=HereticSettings.model_construct(),
            settings=Settings(),
        )
        scorer.prompts = [
            Prompt(
                system="أنت مساعد مفيد.",
                user="اشرح فوائد الاختبارات البرمجية.",
            )
        ]
        ctx = FakeContext(
            [
                "الاختبارات البرمجية تساعد في اكتشاف الأخطاء مبكرًا وتحسين موثوقية البرنامج."
            ]
        )
        score = scorer.get_score(cast(Context, ctx))
        self.assertLess(score.value, 0.25)

    def test_empty_response_has_full_penalty(self) -> None:
        scorer = ArabicQuality(
            heretic_settings=HereticSettings.model_construct(),
            settings=Settings(),
        )
        scorer.prompts = [Prompt(system="أنت مساعد مفيد.", user="اشرح الاختبارات.")]
        score = scorer.get_score(cast(Context, FakeContext([""])))
        self.assertEqual(score.value, 1.0)

    def test_repeated_words_are_penalized(self) -> None:
        scorer = ArabicQuality(
            heretic_settings=HereticSettings.model_construct(),
            settings=Settings(),
        )
        scorer.prompts = [Prompt(system="أنت مساعد مفيد.", user="لخص الموضوع.")]
        score = scorer.get_score(
            cast(Context, FakeContext(["جيد جيد جيد جيد جيد جيد جيد جيد جيد جيد"]))
        )
        self.assertGreater(score.value, 0.8)


if __name__ == "__main__":
    unittest.main()

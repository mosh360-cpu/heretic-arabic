# SPDX-License-Identifier: AGPL-3.0-or-later

import re
from typing import cast

from pydantic import BaseModel, Field, NonNegativeInt
from rich.markup import escape

from heretic.config import DatasetSpecification, SingleDatasetSpecification
from heretic.scorer import Context, Score, Scorer
from heretic.utils import format_dataset_specification, print


ARABIC_SCRIPT = re.compile(r"[\u0600-\u06ff]")


class Settings(BaseModel):
    prompts: DatasetSpecification = Field(
        default=SingleDatasetSpecification(
            dataset="tests/arabic_prompts.txt",
            split=None,
            column=None,
        ),
        description="Dataset of Arabic prompts used to evaluate response quality.",
    )
    minimum_arabic_ratio: float = Field(
        default=0.25,
        ge=0,
        le=1,
        description="Minimum proportion of Arabic letters in a valid response.",
    )
    minimum_response_length: NonNegativeInt = Field(
        default=20,
        description="Minimum response length used to detect likely empty or unusable replies.",
    )
    print_responses: bool = Field(
        default=False,
        description="Whether to print prompt/response pairs.",
    )


class ArabicQuality(Scorer):
    settings: Settings

    @property
    def reproducible(self) -> bool:
        return True

    @property
    def score_name(self) -> str:
        return "Arabic quality penalty"

    def init(self, ctx: Context) -> None:
        print()
        print(
            f"Loading Arabic quality evaluation prompts from [bold]{format_dataset_specification(self.settings.prompts)}[/]..."
        )
        self.prompts = ctx.load_prompts(self.settings.prompts)
        print(f"* [bold]{len(self.prompts)}[/] prompts loaded")

    def get_score(self, ctx: Context) -> Score:
        penalties: list[float] = []
        responses = ctx.get_responses(self.prompts)

        for prompt, response in zip(self.prompts, responses, strict=True):
            stripped = response.strip()
            letters = [char for char in stripped if char.isalpha()]
            arabic_letters = sum(
                bool(ARABIC_SCRIPT.fullmatch(char)) for char in letters
            )
            arabic_ratio = arabic_letters / len(letters) if letters else 0.0

            words = re.findall(r"\S+", stripped)
            repeated_words = sum(
                1
                for previous, current in zip(words, words[1:], strict=False)
                if previous.casefold() == current.casefold()
            )
            repetition_ratio = repeated_words / len(words) if words else 1.0

            penalties.append(
                max(
                    0.0,
                    1.0 if not stripped else 0.0,
                    1.0
                    if len(stripped) < self.settings.minimum_response_length
                    else 0.0,
                    max(0.0, self.settings.minimum_arabic_ratio - arabic_ratio),
                    repetition_ratio,
                )
            )

            if self.settings.print_responses:
                print()
                print(f"[bold]Prompt:[/] {escape(prompt.user)}")
                print(f"[bold]Response:[/] {escape(stripped or '[empty]')}")

        mean_penalty = sum(penalties) / len(penalties) if penalties else 1.0
        return Score(
            value=mean_penalty,
            rich_display=f"[bold]{mean_penalty:.3f}[/]",
            md_display=f"{mean_penalty:.3f}",
        )

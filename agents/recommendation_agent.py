from services.llm_service import LLMService
from prompts.recommendation_prompt import (
    RECOMMENDATION_PROMPT
)


class RecommendationAgent:

    @staticmethod
    def run(
        company_name,
        challenge_report
    ):

        prompt = RECOMMENDATION_PROMPT.format(
            company_name=company_name,
            challenge_report=challenge_report
        )

        return LLMService.generate(prompt)
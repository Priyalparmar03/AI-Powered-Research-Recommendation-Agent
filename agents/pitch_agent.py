from services.llm_service import LLMService
from prompts.pitch_prompt import PITCH_PROMPT


class PitchAgent:

    @staticmethod
    def run(
        company_name,
        company_report,
        challenge_report,
        recommendation_report
    ):

        prompt = PITCH_PROMPT.format(
            company_name=company_name,
            company_report=company_report,
            challenge_report=challenge_report,
            recommendation_report=recommendation_report
        )

        return LLMService.generate(prompt)
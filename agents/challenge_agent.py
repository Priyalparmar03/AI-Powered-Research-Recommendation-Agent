from services.llm_service import LLMService
from prompts.challenge_prompt import CHALLENGE_PROMPT


class ChallengeAgent:

    @staticmethod
    def run(company_report):

        prompt = CHALLENGE_PROMPT.format(
            company_report=company_report
        )

        return LLMService.generate(prompt)
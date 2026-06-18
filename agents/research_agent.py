from services.search_service import SearchService
from services.llm_service import LLMService

from prompts.research_prompt import RESEARCH_PROMPT


class ResearchAgent:

    @staticmethod
    def run(company_name):

        search_results = SearchService.search_company(
            company_name
        )

        prompt = RESEARCH_PROMPT.format(
            company_name=company_name,
            search_results=search_results
        )

        report = LLMService.generate(prompt)

        return report
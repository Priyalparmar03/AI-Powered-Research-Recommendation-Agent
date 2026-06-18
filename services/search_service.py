from duckduckgo_search import DDGS


class SearchService:

    @staticmethod
    def search_company(company_name: str):

        queries = [
            f"{company_name} company overview",
            f"{company_name} recent news",
            f"{company_name} expansion plans",
            f"{company_name} projects",
            f"{company_name} business information"
        ]

        results = []

        with DDGS() as ddgs:

            for query in queries:

                try:

                    search_results = ddgs.text(
                        query,
                        max_results=5
                    )

                    for item in search_results:

                        results.append({
                            "title": item.get("title", ""),
                            "body": item.get("body", ""),
                            "href": item.get("href", "")
                        })

                except Exception as e:
                    print(e)

        return results
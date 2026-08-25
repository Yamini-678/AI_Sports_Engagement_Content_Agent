from tavily import TavilyClient
from Backend.config import settings

class SportWebSearch:

    def __init__(self):

        self.client = TavilyClient(
            api_key = settings.tavily_api_key
        )


    def search(self , query , sport:str|None=None , max_results: int =3):

        if sport:
            search_query = (f"{sport} {query}")

        else:
            search_query = query

        response = self.client.search(
            query = search_query,
            search_depth = "advanced",
            topic = "general",
            max_results = max_results,
            include_answer = True,
            include_raw_content = False,
        )

        normalized_results = []

        for result in response.get("results", []):

            normalized_results.append({
                "title": result.get("title", ""),
                "url": result.get("url", ""),
                "content": result.get("content", ""),
                "score": result.get("score", 0.0),
                "source_type": "web",
            })

        return {
            "query": search_query,
            "answer": response.get("answer"),
            "results": normalized_results,
        }

           
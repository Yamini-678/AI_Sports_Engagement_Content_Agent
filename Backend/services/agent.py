from Backend.services.gemini_service import GeminiService
from Backend.services.vector_store import SportVectorStore
from Backend.services.web_search import SportWebSearch


class SportsAgent:

    def __init__(self):

        self.vector_store = SportVectorStore()
        self.web_search = SportWebSearch()
        self.gemini = GeminiService()

    def retrieve_historical(
        self,
        query: str,
        sport: str,
        top_k: int = 5,
    ):

        return self.vector_store.search(
            query=query,
            sport=sport,
            top_k=top_k,
        )

    # --------------------------------------------------
    # WEB SEARCH
    # --------------------------------------------------

    def retrieve_recent(
        self,
        query: str,
        sport: str,
        max_results: int = 5,
    ):

        return self.web_search.search(
            query=query,
            sport=sport,
            max_results=max_results,
        )

    # --------------------------------------------------
    # FORMAT CHROMADB RESULTS
    # --------------------------------------------------

    def _format_chroma_context(self, results):

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        context = []
        sources = []
        seen_sources = set()

        for document, metadata in zip(documents, metadatas):

            source = metadata.get("source", "ChromaDB")

            context.append(
                f"Fact: {document}\n"
                f"Sport: {metadata.get('sport', '')}\n"
                f"Topic: {metadata.get('topic', '')}\n"
                f"Source: {source}"
            )

            if source not in seen_sources:

                sources.append({
                    "title": source,
                    "source_type": "chromadb",
                })

                seen_sources.add(source)

        return "\n\n".join(context), sources
        # --------------------------------------------------
        # FORMAT WEB RESULTS
        # --------------------------------------------------

    def _format_web_context(self, results):

        context = []
        sources = []
        seen_urls = set()

        for result in results.get("results", []):

            title = result.get("title", "")
            content = result.get("content", "")
            url = result.get("url", "")

            context.append(
                f"Title: {title}\n"
                f"Content: {content}"
            )

            if url and url not in seen_urls:

                sources.append({
                    "title": title,
                    "url": url,
                    "source_type": "web",
                })

                seen_urls.add(url)

        return "\n\n".join(context), sources
    # --------------------------------------------------
    # MAIN AGENT
    # --------------------------------------------------
    
    def _generate(
        self,
        content_type: str,
        sport: str,
        topic: str,
        context: str,
    ):
        if content_type == "mcq":

            return self.gemini.generate_mcq(
                sport=sport,
                topic=topic,
                context=context,
            )

        elif content_type == "true_false":

            return self.gemini.generate_true_false(
                sport=sport,
                topic=topic,
                context=context,
            )

        elif content_type == "poll":

            return self.gemini.generate_poll(
                sport=sport,
                topic=topic,
                context=context,
            )

        elif content_type == "fill_blank":

            return self.gemini.generate_fill_blank(
                sport=sport,
                topic=topic,
                context=context,
            )

        elif content_type == "guess_number":

            return self.gemini.generate_guess_number(
                sport=sport,
                topic=topic,
                context=context,
            )

        else:

            raise ValueError(
                f"Unsupported content type: {content_type}"
            )

    def generate_content(
        self,
        sport: str,
        topic: str,
        content_type: str,
        difficulty: str = "medium",
        recent: bool = False,
    ):

        query = f"{sport} {topic}"

        # ----------------------------------------------
        # SELECT RETRIEVAL TOOL
        # ----------------------------------------------

        if recent:

            search_results = self.retrieve_recent(
                query=query,
                sport=sport,
            )

            context, sources = (
                self._format_web_context(
                    search_results
                )
            )

            retrieval_mode = "web"

        else:

            chroma_results = self.retrieve_historical(
                query=query,
                sport=sport,
            )

            context, sources = (
                self._format_chroma_context(
                    chroma_results
                )
            )

            retrieval_mode = "chromadb"

        # ----------------------------------------------
        # CHECK EVIDENCE
        # ----------------------------------------------

        if not context.strip():

            raise ValueError(
                "No supporting evidence was found."
            )

        # ----------------------------------------------
        # GENERATE CONTENT
        # ----------------------------------------------

        result = self._generate(
            content_type=content_type,
            sport=sport,
            topic=topic,
            context=context,
        )

        # ----------------------------------------------
        # RETURN
        # ----------------------------------------------

        return {
            "item": result.model_dump(),

            "sources": sources,

            "retrieval_mode": (
                "web"
                if recent
                else "chromadb"
            ),
            "difficulty": difficulty,
        }
from fastapi import FastAPI
from Backend.schemas import GenerateRequest , GenerateResponse
from Backend.services.vector_store import SportVectorStore
from Backend.services.web_search import SportWebSearch
from Backend.services.agent import SportsAgent

app = FastAPI(
    title = "StapuBox Sports Engagement AI",
    description = "AI-powered sports engagement content generation agent",
    version = "0.2.0",
)

vector_store = SportVectorStore()
web_search = SportWebSearch()
agent = SportsAgent()

@app.get("/")
def root():
    return {
        "message" : "StapuBox Sports Engagement AI is running",
        "docs" : "/docs",
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "StapuBox Sports Engagement AI",
        "chromadb_documents": vector_store.collection.count(),
        "web_search": "enabled",
        "llm": "Gemini",
    }

@app.get("/search")
def search_sports(query:str , sport:str | None =None, top_k:int=3):

    results = vector_store.search(
        query=query,
        sport = sport,
        top_k = top_k
    )

    return results

@app.get("/web_search")
def web_search_endpoint(query:str, sport:str|None=None, max_results: int=3):

    return web_search.search(
        query = query,
        sport=sport,
        max_results = max_results,
    )

@app.post("/generate" , response_model = GenerateResponse)
def generate_content(request : GenerateRequest):

    try:
        result = agent.generate_content(
            sport = request.sport,
            topic=request.topic,
            content_type = request.content_type,
            difficulty = request.difficulty,
            recent = request.recent,
        )

        return GenerateResponse(
            status = "success",
            message = "Content generated successfully",
            item = result["item"],
            sources = result["sources"],
        )

    except Exception as e:
        return GenerateResponse(
            status = "error",
            message = str(e),
            item = None,
            sources = [],
        )

@app.post("/generate/recent", response_model=GenerateResponse)
def generate_recent_content(request: GenerateRequest):

    try:

        result = agent.generate_content(
            sport=request.sport,
            topic=request.topic,
            content_type=request.content_type,
            difficulty=request.difficulty,
            recent=True,
        )

        return GenerateResponse(
            status="success",
            message="Recent content generated successfully",
            item=result["item"],
            sources=result["sources"],
        )

    except Exception as e:

        return GenerateResponse(
            status="error",
            message=str(e),
            item=None,
            sources=[],
        )

    




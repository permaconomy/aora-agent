from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from router import AORARouter

app = FastAPI(title="AORA Core", version="0.1.0")

# Allow the dashboard (anywhere) to talk to this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

router = AORARouter()


class InferRequest(BaseModel):
    prompt: str


class InferResponse(BaseModel):
    prompt: str
    selected_model: str
    score: float
    category: str
    complexity: str
    response: str
    explanation: str
    alternatives: list


@app.get("/health")
def health():
    return {"status": "ok", "service": "aora-core"}


@app.get("/models")
def list_models():
    models = router.discover_models()
    return {"models": models}


@app.post("/infer", response_model=InferResponse)
def infer(req: InferRequest):
    if not req.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")
    result = router.route(req.prompt)
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
    return InferResponse(**result)

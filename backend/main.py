"""
FastAPI entrypoint for Content Factory OS
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

from core.schemas import GenerateRequest, GenerateResponse, Section
from core.agents.bundle_assembler import BundleAssembler
from core.agents.orchestrator_agent import OrchestratorAgent
from core.agents.voice_profile_agent import VoiceProfileAgent
from core.llm_client import LLMClient

# Load environment variables
load_dotenv()

app = FastAPI(title="Content Factory OS", version="1.0.0")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite default ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_llm_client() -> LLMClient:
    """Get LLM client, reloading env vars to pick up changes."""
    load_dotenv()  # Reload to pick up .env changes
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_openai_api_key_here":
        raise ValueError(
            "OPENAI_API_KEY not set. Please update backend/.env with your actual API key."
        )
    return LLMClient(
        api_key=api_key,
        model_name=os.getenv("MODEL_NAME", "gpt-4o-mini")
    )


# Initialize LLM client (will be recreated per request to pick up env changes)
llm_client = get_llm_client()


@app.get("/")
def root():
    return {"message": "Content Factory OS API"}


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/generate", response_model=GenerateResponse)
async def generate_content(request: GenerateRequest):
    """
    Main endpoint to generate a content bundle from a single prompt.
    """
    try:
        # Get fresh LLM client to pick up any .env changes
        current_llm_client = get_llm_client()
        
        # Step 1: Generate voice profile
        voice_agent = VoiceProfileAgent(current_llm_client)
        voice_profile = await voice_agent.generate_voice_profile(
            prompt=request.prompt,
            user_voice_profile=request.voice_profile
        )

        # Step 2: Orchestrate content plan
        orchestrator = OrchestratorAgent(current_llm_client)
        content_plan = await orchestrator.create_content_plan(
            prompt=request.prompt,
            pack_type=request.pack_type,
            voice_profile=voice_profile
        )

        # Step 3: Generate all sections using specialist agents
        assembler = BundleAssembler(current_llm_client)
        sections = await assembler.generate_all_sections(
            prompt=request.prompt,
            voice_profile=voice_profile,
            content_plan=content_plan
        )

        # Step 4: Assemble bundle response
        bundle_id = f"bundle_{abs(hash(request.prompt))}_{abs(hash(request.pack_type.value))}"
        
        return GenerateResponse(
            bundle_id=bundle_id,
            voice_profile_summary=voice_profile.get("summary", ""),
            sections=sections
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating content: {str(e)}")

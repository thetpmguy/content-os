"""
Basic unit tests for orchestrator agent logic.
"""
import pytest
from unittest.mock import Mock, AsyncMock
from core.agents.orchestrator_agent import OrchestratorAgent, ContentPlan
from core.schemas import PackType


@pytest.fixture
def mock_llm_client():
    """Create a mock LLM client."""
    client = Mock()
    client.chat_completion_json = AsyncMock()
    return client


@pytest.mark.asyncio
async def test_orchestrator_creates_plan(mock_llm_client):
    """Test that orchestrator creates a reasonable content plan."""
    # Mock response
    mock_llm_client.chat_completion_json.return_value = {
        "sections": [
            {
                "type": "longform_article",
                "description": "Comprehensive article",
                "purpose": "Main content piece"
            },
            {
                "type": "linkedin_post_set",
                "description": "LinkedIn posts",
                "purpose": "Social media engagement"
            }
        ]
    }
    
    agent = OrchestratorAgent(mock_llm_client)
    plan = await agent.create_content_plan(
        prompt="Test prompt",
        pack_type=PackType.GENERIC,
        voice_profile={"summary": "Test voice"}
    )
    
    assert isinstance(plan, ContentPlan)
    assert len(plan.sections) == 2
    assert plan.sections[0]["type"] == "longform_article"


@pytest.mark.asyncio
async def test_orchestrator_handles_empty_plan(mock_llm_client):
    """Test that orchestrator handles empty sections gracefully."""
    mock_llm_client.chat_completion_json.return_value = {"sections": []}
    
    agent = OrchestratorAgent(mock_llm_client)
    plan = await agent.create_content_plan(
        prompt="Test prompt",
        pack_type=PackType.GENERIC,
        voice_profile={"summary": "Test voice"}
    )
    
    assert isinstance(plan, ContentPlan)
    assert len(plan.sections) == 0

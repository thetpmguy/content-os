"""
Orchestrator Agent - Creates content plans based on prompts and pack types.
"""
from typing import Dict, Any, List
from pathlib import Path
from core.llm_client import LLMClient
from core.schemas import PackType


class ContentPlan:
    """Represents a plan for content generation."""
    
    def __init__(self, sections: List[Dict[str, str]]):
        self.sections = sections


class OrchestratorAgent:
    """Orchestrates content generation by creating a content plan."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.prompt_template = self._load_prompt_template()
    
    def _load_prompt_template(self) -> str:
        """Load the orchestrator prompt template."""
        prompt_path = Path(__file__).parent.parent / "prompts" / "orchestrator_agent.txt"
        return prompt_path.read_text()
    
    async def create_content_plan(
        self,
        prompt: str,
        pack_type: PackType,
        voice_profile: Dict[str, Any]
    ) -> ContentPlan:
        """
        Create a content plan based on prompt, pack type, and voice profile.
        
        Args:
            prompt: User's main content prompt
            pack_type: Preset pack type
            voice_profile: Generated voice profile
            
        Returns:
            ContentPlan with sections to generate
        """
        user_messages = [
            f"User's content prompt: {prompt}",
            f"Pack type: {pack_type.value}",
            f"Voice profile summary: {voice_profile.get('summary', 'N/A')}"
        ]
        
        response = await self.llm_client.chat_completion_json(
            system_prompt=self.prompt_template,
            user_messages=user_messages,
            temperature=0.6
        )
        
        return ContentPlan(sections=response.get("sections", []))

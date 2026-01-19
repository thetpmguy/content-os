"""
Image Prompt Agent - Generates thumbnail prompts for AI image tools.
"""
from pathlib import Path
from typing import Dict, Any
from core.llm_client import LLMClient


class ThumbnailAgent:
    """Generates thumbnail prompts for AI image generation."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.prompt_template = self._load_prompt_template()
    
    def _load_prompt_template(self) -> str:
        """Load the thumbnail prompt template."""
        prompt_path = Path(__file__).parent.parent / "prompts" / "thumbnail_agent.txt"
        return prompt_path.read_text()
    
    async def generate(
        self,
        prompt: str,
        voice_profile: Dict[str, Any],
        section_metadata: Dict[str, str]
    ) -> str:
        """Generate thumbnail prompts."""
        user_messages = [
            f"Content prompt: {prompt}",
            f"Section description: {section_metadata.get('description', '')}",
            "Generate 3-5 thumbnail prompts that would work well for this content."
        ]
        
        response = await self.llm_client.chat_completion(
            system_prompt=self.prompt_template,
            user_messages=user_messages,
            temperature=0.7,
            max_tokens=500
        )
        
        return response

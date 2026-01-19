"""
Voice Profile Agent - Analyzes prompts to create consistent voice profiles.
"""
import os
from typing import Dict, Any, Optional
from pathlib import Path
from core.llm_client import LLMClient


class VoiceProfileAgent:
    """Generates voice profiles for consistent content generation."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.prompt_template = self._load_prompt_template()
    
    def _load_prompt_template(self) -> str:
        """Load the voice profile prompt template."""
        prompt_path = Path(__file__).parent.parent / "prompts" / "voice_profile_agent.txt"
        return prompt_path.read_text()
    
    async def generate_voice_profile(
        self,
        prompt: str,
        user_voice_profile: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generate a voice profile from the prompt and optional user description.
        
        Args:
            prompt: User's main content prompt
            user_voice_profile: Optional voice/style description from user
            
        Returns:
            Dict with voice profile fields (tone, pacing, complexity, etc.)
        """
        user_message_parts = [
            f"User's content prompt: {prompt}"
        ]
        
        if user_voice_profile:
            user_message_parts.append(f"User's voice/style preferences: {user_voice_profile}")
        else:
            user_message_parts.append("No explicit voice preferences provided. Infer voice characteristics from the prompt.")
        
        response = await self.llm_client.chat_completion_json(
            system_prompt=self.prompt_template,
            user_messages=user_message_parts,
            temperature=0.5
        )
        
        return response

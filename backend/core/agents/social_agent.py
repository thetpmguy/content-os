"""
Social Media Agents - LinkedIn and Twitter content generators.
"""
from pathlib import Path
from typing import Dict, Any
from core.llm_client import LLMClient


class LinkedInAgent:
    """Generates LinkedIn post sets."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.prompt_template = self._load_prompt_template()
    
    def _load_prompt_template(self) -> str:
        """Load the LinkedIn prompt template."""
        prompt_path = Path(__file__).parent.parent / "prompts" / "linkedin_agent.txt"
        return prompt_path.read_text()
    
    async def generate(
        self,
        prompt: str,
        voice_profile: Dict[str, Any],
        section_metadata: Dict[str, str]
    ) -> str:
        """Generate LinkedIn posts."""
        user_messages = [
            f"Content prompt: {prompt}",
            f"Voice profile: Tone={voice_profile.get('tone')}, Pacing={voice_profile.get('pacing')}",
            f"Example phrases: {', '.join(voice_profile.get('example_phrases', []))}",
            f"Section description: {section_metadata.get('description', '')}"
        ]
        
        response = await self.llm_client.chat_completion(
            system_prompt=self.prompt_template,
            user_messages=user_messages,
            temperature=0.6,
            max_tokens=1500
        )
        
        return response


class TwitterAgent:
    """Generates Twitter/X threads."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.prompt_template = self._load_prompt_template()
    
    def _load_prompt_template(self) -> str:
        """Load the Twitter prompt template."""
        prompt_path = Path(__file__).parent.parent / "prompts" / "twitter_agent.txt"
        return prompt_path.read_text()
    
    async def generate(
        self,
        prompt: str,
        voice_profile: Dict[str, Any],
        section_metadata: Dict[str, str]
    ) -> str:
        """Generate Twitter thread."""
        user_messages = [
            f"Content prompt: {prompt}",
            f"Voice profile: Tone={voice_profile.get('tone')}, Pacing={voice_profile.get('pacing')}",
            f"Example phrases: {', '.join(voice_profile.get('example_phrases', []))}",
            f"Section description: {section_metadata.get('description', '')}"
        ]
        
        response = await self.llm_client.chat_completion(
            system_prompt=self.prompt_template,
            user_messages=user_messages,
            temperature=0.6,
            max_tokens=2000
        )
        
        return response

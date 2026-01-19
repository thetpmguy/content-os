"""
Long-form Content Agent - Generates 800-1200 word articles.
"""
from pathlib import Path
from core.llm_client import LLMClient


class LongformAgent:
    """Generates long-form articles and essays."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.prompt_template = self._load_prompt_template()
    
    def _load_prompt_template(self) -> str:
        """Load the long-form prompt template."""
        prompt_path = Path(__file__).parent.parent / "prompts" / "longform_agent.txt"
        return prompt_path.read_text()
    
    async def generate(
        self,
        prompt: str,
        voice_profile: dict,
        section_metadata: dict
    ) -> str:
        """
        Generate long-form content.
        
        Args:
            prompt: User's main prompt
            voice_profile: Voice profile dict
            section_metadata: Section description and purpose
            
        Returns:
            Generated article content
        """
        user_messages = [
            f"Content prompt: {prompt}",
            f"Voice profile: Tone={voice_profile.get('tone')}, Pacing={voice_profile.get('pacing')}, Complexity={voice_profile.get('complexity')}",
            f"Example phrases: {', '.join(voice_profile.get('example_phrases', []))}",
            f"Section description: {section_metadata.get('description', '')}",
            f"Section purpose: {section_metadata.get('purpose', '')}"
        ]
        
        response = await self.llm_client.chat_completion(
            system_prompt=self.prompt_template,
            user_messages=user_messages,
            temperature=0.6,
            max_tokens=2000
        )
        
        return response

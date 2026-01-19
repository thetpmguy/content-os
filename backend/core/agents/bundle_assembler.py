"""
Bundle Assembler - Coordinates all specialist agents and assembles the final bundle.
"""
import asyncio
from typing import List, Dict, Any
from core.llm_client import LLMClient
from core.schemas import Section, SectionType
from core.agents.longform_agent import LongformAgent
from core.agents.social_agent import LinkedInAgent, TwitterAgent
from core.agents.script_agent import VideoScriptAgent
from core.agents.image_prompt_agent import ThumbnailAgent

from core.agents.newsletter_agent import NewsletterAgent
from core.agents.carousel_agent import CarouselAgent


class BundleAssembler:
    """Assembles content bundle from multiple specialist agents."""
    
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.agents = {
            SectionType.LONGFORM_ARTICLE: LongformAgent(llm_client),
            SectionType.LINKEDIN_POST_SET: LinkedInAgent(llm_client),
            SectionType.TWITTER_THREAD: TwitterAgent(llm_client),
            SectionType.VIDEO_SCRIPT: VideoScriptAgent(llm_client),
            SectionType.THUMBNAIL_PROMPTS: ThumbnailAgent(llm_client),
            SectionType.NEWSLETTER: NewsletterAgent(llm_client),
            SectionType.CAROUSEL_OUTLINE: CarouselAgent(llm_client),
        }
    
    async def generate_all_sections(
        self,
        prompt: str,
        voice_profile: Dict[str, Any],
        content_plan
    ) -> List[Section]:
        """
        Generate all sections from the content plan.
        
        Args:
            prompt: User's main prompt
            voice_profile: Voice profile dict
            content_plan: ContentPlan object with sections to generate
            
        Returns:
            List of Section objects
        """
        sections = []
        
        # Generate all sections (can be parallelized for better performance)
        tasks = []
        for idx, section_plan in enumerate(content_plan.sections):
            section_type_str = section_plan.get("type", "").lower()
            
            try:
                section_type = SectionType(section_type_str)
            except ValueError:
                # Skip unknown section types
                continue
            
            if section_type in self.agents:
                agent = self.agents[section_type]
                task = self._generate_section(
                    agent=agent,
                    prompt=prompt,
                    voice_profile=voice_profile,
                    section_metadata=section_plan,
                    section_type=section_type,
                    section_id=f"section_{idx}",
                    title=self._generate_section_title(section_type_str, section_plan),
                    description=section_plan.get("description", "")
                )
                tasks.append(task)
        
        # Wait for all sections to generate (with error handling)
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Process results and filter out failures
        for result in results:
            if isinstance(result, Exception):
                # Log error but continue with other sections
                print(f"Error generating section: {result}")
                continue
            if result:
                sections.append(result)
        
        return sections
    
    async def _generate_section(
        self,
        agent,
        prompt: str,
        voice_profile: Dict[str, Any],
        section_metadata: Dict[str, str],
        section_type: SectionType,
        section_id: str,
        title: str,
        description: str
    ) -> Section:
        """Generate a single section using the appropriate agent."""
        try:
            content = await agent.generate(
                prompt=prompt,
                voice_profile=voice_profile,
                section_metadata=section_metadata
            )
            
            return Section(
                id=section_id,
                type=section_type,
                title=title,
                description=description,
                content=content
            )
        except Exception as e:
            raise Exception(f"Failed to generate {section_type.value}: {str(e)}")
    
    def _generate_section_title(self, section_type: str, section_plan: Dict[str, str]) -> str:
        """Generate a title for a section."""
        # Use description if available, otherwise generate from type
        description = section_plan.get("description", "")
        if description and len(description) < 60:
            return description
        
        # Generate title from type
        type_names = {
            "longform_article": "Long-Form Article",
            "linkedin_post_set": "LinkedIn Posts",
            "twitter_thread": "Twitter Thread",
            "video_script": "Video Script",
            "thumbnail_prompts": "Thumbnail Prompts",
            "newsletter": "Newsletter",
            "carousel_outline": "Carousel Outline"
        }
        
        return type_names.get(section_type, section_type.replace("_", " ").title())

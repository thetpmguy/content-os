"""
Pydantic models for request/response schemas.
"""
from typing import List, Optional
from pydantic import BaseModel, Field
from enum import Enum


class SectionType(str, Enum):
    """Content section types."""
    LONGFORM_ARTICLE = "longform_article"
    LINKEDIN_POST_SET = "linkedin_post_set"
    TWITTER_THREAD = "twitter_thread"
    VIDEO_SCRIPT = "video_script"
    THUMBNAIL_PROMPTS = "thumbnail_prompts"
    NEWSLETTER = "newsletter"
    CAROUSEL_OUTLINE = "carousel_outline"


class PackType(str, Enum):
    """Preset content pack types."""
    CREATOR_LAUNCH = "creator_launch"
    PRODUCT_LAUNCH = "product_launch"
    EDUCATIONAL_THREAD = "educational_thread"
    GENERIC = "generic"


class Section(BaseModel):
    """A single content section in the bundle."""
    id: str
    type: SectionType
    title: str
    description: str
    content: str


class GenerateRequest(BaseModel):
    """Request body for /api/generate."""
    prompt: str = Field(..., description="User's main intent/prompt")
    voice_profile: Optional[str] = Field(None, description="Optional voice/style description")
    pack_type: PackType = Field(PackType.GENERIC, description="Preset content pack type")


class GenerateResponse(BaseModel):
    """Response body for /api/generate."""
    bundle_id: str
    voice_profile_summary: str
    sections: List[Section]

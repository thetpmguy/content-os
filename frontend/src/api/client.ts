/**
 * API client types and utilities for Content Factory OS
 */

export enum SectionType {
  LONGFORM_ARTICLE = 'longform_article',
  LINKEDIN_POST_SET = 'linkedin_post_set',
  TWITTER_THREAD = 'twitter_thread',
  VIDEO_SCRIPT = 'video_script',
  THUMBNAIL_PROMPTS = 'thumbnail_prompts',
  NEWSLETTER = 'newsletter',
  CAROUSEL_OUTLINE = 'carousel_outline',
}

export enum PackType {
  CREATOR_LAUNCH = 'creator_launch',
  PRODUCT_LAUNCH = 'product_launch',
  EDUCATIONAL_THREAD = 'educational_thread',
  GENERIC = 'generic',
}

export interface Section {
  id: string
  type: SectionType | string
  title: string
  description: string
  content: string
}

export interface GenerateRequest {
  prompt: string
  voice_profile?: string | null
  pack_type: PackType | string
}

export interface GenerateResponse {
  bundle_id: string
  voice_profile_summary: string
  sections: Section[]
}

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || ''

export async function generateContent(
  prompt: string,
  voiceProfile?: string | null,
  packType: PackType | string = PackType.GENERIC
): Promise<GenerateResponse> {
  const url = `${API_BASE_URL}/api/generate`
  const response = await fetch(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      prompt,
      voice_profile: voiceProfile || null,
      pack_type: packType,
    }),
  })

  if (!response.ok) {
    const error = await response.json()
    throw new Error(error.detail || 'Failed to generate content')
  }

  return response.json()
}

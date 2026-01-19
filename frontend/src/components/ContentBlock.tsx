import { Section } from '../api/client'
import './ContentBlock.css'

interface ContentBlockProps {
  section: Section
  isExpanded: boolean
  onToggle: () => void
}

function ContentBlock({ section, isExpanded, onToggle }: ContentBlockProps) {
  const copyToClipboard = async () => {
    try {
      await navigator.clipboard.writeText(section.content)
      // Simple feedback - could be enhanced with a toast notification
      alert('Content copied to clipboard!')
    } catch (err) {
      console.error('Failed to copy:', err)
      alert('Failed to copy to clipboard')
    }
  }

  const getTypeLabel = (type: string) => {
    const labels: Record<string, string> = {
      longform_article: 'Long-Form Article',
      linkedin_post_set: 'LinkedIn Posts',
      twitter_thread: 'Twitter Thread',
      video_script: 'Video Script',
      thumbnail_prompts: 'Thumbnail Prompts',
      newsletter: 'Newsletter',
      carousel_outline: 'Carousel Outline',
    }
    return labels[type] || type.replace(/_/g, ' ').replace(/\b\w/g, (l) => l.toUpperCase())
  }

  return (
    <div className="content-block">
      <div className="content-block-header" onClick={onToggle}>
        <div className="header-content">
          <h3>{section.title}</h3>
          <span className="type-badge">{getTypeLabel(section.type)}</span>
        </div>
        <button className="toggle-button" aria-label={isExpanded ? 'Collapse' : 'Expand'}>
          {isExpanded ? '−' : '+'}
        </button>
      </div>

      {section.description && (
        <div className="content-block-description">{section.description}</div>
      )}

      {isExpanded && (
        <div className="content-block-body">
          <div className="content-actions">
            <button className="copy-button" onClick={copyToClipboard}>
              Copy Content
            </button>
          </div>
          <pre className="content-text">{section.content}</pre>
        </div>
      )}
    </div>
  )
}

export default ContentBlock

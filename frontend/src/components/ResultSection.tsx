import { useState } from 'react'
import ContentBlock from './ContentBlock'
import { GenerateResponse } from '../api/client'
import './ResultSection.css'

interface ResultSectionProps {
  result: GenerateResponse
}

function ResultSection({ result }: ResultSectionProps) {
  const [expandedSections, setExpandedSections] = useState<Set<string>>(new Set())

  const toggleSection = (sectionId: string) => {
    const newExpanded = new Set(expandedSections)
    if (newExpanded.has(sectionId)) {
      newExpanded.delete(sectionId)
    } else {
      newExpanded.add(sectionId)
    }
    setExpandedSections(newExpanded)
  }

  return (
    <div className="result-section">
      <div className="result-header">
        <h2>Generated Content Bundle</h2>
        <div className="voice-profile-summary">
          <strong>Voice Profile:</strong> {result.voice_profile_summary}
        </div>
      </div>

      <div className="sections-list">
        {result.sections.map((section) => (
          <ContentBlock
            key={section.id}
            section={section}
            isExpanded={expandedSections.has(section.id)}
            onToggle={() => toggleSection(section.id)}
          />
        ))}
      </div>

      {result.sections.length === 0 && (
        <div className="no-sections">
          No content sections were generated. Please try again with a different prompt.
        </div>
      )}
    </div>
  )
}

export default ResultSection

import { useState, FormEvent } from 'react'
import './PromptForm.css'

interface PromptFormProps {
  onSubmit: (prompt: string, voiceProfile: string, packType: string) => void
  loading: boolean
}

const PACK_TYPES = [
  { value: 'generic', label: 'Generic' },
  { value: 'creator_launch', label: 'Creator Launch Pack' },
  { value: 'product_launch', label: 'Product Launch Pack' },
  { value: 'educational_thread', label: 'Educational Thread Pack' },
]

function PromptForm({ onSubmit, loading }: PromptFormProps) {
  const [prompt, setPrompt] = useState('')
  const [voiceProfile, setVoiceProfile] = useState('')
  const [packType, setPackType] = useState('generic')

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault()
    if (!prompt.trim()) return
    onSubmit(prompt, voiceProfile, packType)
  }

  return (
    <form className="prompt-form" onSubmit={handleSubmit}>
      <div className="form-group">
        <label htmlFor="prompt">
          Content Prompt <span className="required">*</span>
        </label>
        <textarea
          id="prompt"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          placeholder="e.g., I want a content series on AI agents for founders"
          rows={4}
          required
          disabled={loading}
        />
      </div>

      <div className="form-group">
        <label htmlFor="voice-profile">Voice/Style Profile (Optional)</label>
        <textarea
          id="voice-profile"
          value={voiceProfile}
          onChange={(e) => setVoiceProfile(e.target.value)}
          placeholder="e.g., calm, nerdy, explanatory, short sentences"
          rows={2}
          disabled={loading}
        />
        <small className="help-text">
          Describe the tone and style you want for your content
        </small>
      </div>

      <div className="form-group">
        <label htmlFor="pack-type">Content Pack Type</label>
        <select
          id="pack-type"
          value={packType}
          onChange={(e) => setPackType(e.target.value)}
          disabled={loading}
        >
          {PACK_TYPES.map((type) => (
            <option key={type.value} value={type.value}>
              {type.label}
            </option>
          ))}
        </select>
      </div>

      <button type="submit" className="generate-button" disabled={loading || !prompt.trim()}>
        {loading ? 'Generating...' : 'Generate Content'}
      </button>
    </form>
  )
}

export default PromptForm

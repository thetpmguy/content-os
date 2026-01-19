import { useState } from 'react'
import PromptForm from './components/PromptForm'
import ResultSection from './components/ResultSection'
import { GenerateResponse } from './api/client'
import './App.css'

function App() {
  const [result, setResult] = useState<GenerateResponse | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleGenerate = async (prompt: string, voiceProfile: string, packType: string) => {
    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await fetch('/api/generate', {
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
        const errorData = await response.json()
        throw new Error(errorData.detail || 'Failed to generate content')
      }

      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An unexpected error occurred')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>Content Factory OS</h1>
        <p>Generate complete, multi-format content bundles from a single prompt</p>
      </header>

      <main className="app-main">
        <PromptForm onSubmit={handleGenerate} loading={loading} />

        {error && (
          <div className="error-message">
            <strong>Error:</strong> {error}
          </div>
        )}

        {loading && (
          <div className="loading-state">
            <div className="spinner"></div>
            <p>Generating your content bundle...</p>
          </div>
        )}

        {result && <ResultSection result={result} />}
      </main>
    </div>
  )
}

export default App

import { useState } from 'react'
import Upload from './components/Upload'
import ResultCard from './components/ResultCard'
import Loader from './components/Loader'
export default function App() {
  const [result, setResult]   = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError]     = useState(null)
  const [preview, setPreview] = useState(null)
  const handleDiagnose = async (file) => {
    setLoading(true)
    setResult(null)
    setError(null)
    const formData = new FormData()
    formData.append('file', file)
    try {
      const response = await fetch('http://localhost:8000/diagnose', {
        method: 'POST',
        body: formData
      })
      if (!response.ok) {
        const err = await response.json()
        throw new Error(err.detail || 'Diagnosis failed.')
      }
      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }
  const handleReset = () => {
    setResult(null)
    setPreview(null)
    setError(null)
  }
  return (
    <div className="app">
      <header>
        <h1>🌿 PlantDoc</h1>
        <p>Upload a photo of your plant leaf for an instant AI diagnosis</p>
      </header>
      <main>
        {!result && (
          <Upload onDiagnose={handleDiagnose} setPreview={setPreview} />
        )}
        {preview && !result && (
          <div className="preview-wrapper">
            <img src={preview} alt="Uploaded plant" className="preview-img" />
          </div>
        )}
        {loading && <Loader />}
        {error && (
          <div className="error-box">
            ⚠️ {error}
            <button onClick={handleReset} className="btn-reset">Try Again</button>
          </div>
        )}
        {result && (
          <>
            <div className="preview-wrapper">
              <img src={preview} alt="Diagnosed plant" className="preview-img" />
            </div>
            <ResultCard result={result} />
            <button onClick={handleReset} className="btn-reset">
              🔄 Diagnose Another Plant
            </button>
          </>
        )}
      </main>
      <footer>
        <p>Powered by MobileNetV2 + Google Gemini ✨</p>
      </footer>
    </div>
  )
}
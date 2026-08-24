import { useRef, useState } from 'react'
function Upload({ onDiagnose, setPreview }) {
  const inputRef = useRef()
  const [dragging, setDragging] = useState(false)
  const handleFile = (file) => {
    if (!file || !file.type.startsWith('image/')) {
      alert('⚠️ Please upload a valid image (JPG, PNG or WEBP).')
      return
    }
    // Show preview
    const reader = new FileReader()
    reader.onload = (e) => setPreview(e.target.result)
    reader.readAsDataURL(file)
    // Send to backend
    onDiagnose(file)
  }
  const handleDrop = (e) => {
    e.preventDefault()
    setDragging(false)
    handleFile(e.dataTransfer.files[0])
  }
  return (
    <div
      className={`upload-box ${dragging ? 'dragging' : ''}`}
      onDrop={handleDrop}
      onDragOver={(e) => { e.preventDefault(); setDragging(true) }}
      onDragLeave={() => setDragging(false)}
      onClick={() => inputRef.current.click()}
    >
      <input
        type="file"
        accept="image/*"
        ref={inputRef}
        style={{ display: 'none' }}
        onChange={(e) => handleFile(e.target.files[0])}
      />
      <span className="upload-icon">📸</span>
      <p className="upload-title">Drag & drop a plant photo here</p>
      <p className="upload-sub">or <span className="upload-link">click to browse</span></p>
      <p className="upload-hint">Supports JPG · PNG · WEBP</p>
    </div>
  )
}
export default Upload
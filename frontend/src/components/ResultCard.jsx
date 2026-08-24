function ResultCard({ result }) {
  const severityColors = {
    Healthy:  { bg: 'E8F5E9_1', border: '4CAF50_1', text: '2E7D32_1' },
    Mild:     { bg: 'FFF8E1_1', border: 'FFC107_1', text: 'F57F17_1' },
    Moderate: { bg: 'FFF3E0_1', border: 'FF9800_1', text: 'E65100_1' },
    Severe:   { bg: 'FFEBEE_1', border: 'F44336_1', text: 'B71C1C_1' }
  }
  const colors = severityColors[result.severity] || severityColors['Mild']
  return (
    <div className="result-card" style={{ borderColor: colors.border }}>
      {/* Severity Badge */}
      <div className="severity-badge" style={{ backgroundColor: colors.border }}>
        {result.is_healthy ? '✅ Healthy Plant' : `⚠️ ${result.severity} Condition`}
      </div>
      {/* Disease Name */}
      <h2 className="disease-name">{result.disease}</h2>
      {/* Confidence Bar */}
      <div className="confidence-section">
        <span>Confidence</span>
        <span><strong>{result.confidence}%</strong></span>
      </div>
      <div className="confidence-bar-bg">
        <div
          className="confidence-bar-fill"
          style={{
            width: `${result.confidence}%`,
            backgroundColor: colors.border
          }}
        />
      </div>
      {/* Treatment Advice */}
      <div className="advice-box" style={{ backgroundColor: colors.bg }}>
        <h3>💊 Treatment Advice</h3>
        <p className="advice-text">{result.advice}</p>
      </div>
    </div>
  )
}
export default ResultCard
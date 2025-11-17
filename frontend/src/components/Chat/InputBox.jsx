import { useState, useRef } from 'react'

function InputBox({ onSend, disabled }) {
  const [text, setText] = useState('')
  const [files, setFiles] = useState([])
  const fileInputRef = useRef()

  const handleSubmit = () => {
    if (!text.trim() && files.length === 0) return
    
    onSend(text, files)
    setText('')
    setFiles([])
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSubmit()
    }
  }

  const handleFileSelect = (e) => {
    setFiles(Array.from(e.target.files))
  }

  return (
    <div className="input-container">
      {files.length > 0 && (
        <div style={{ marginBottom: '10px', fontSize: '12px', color: '#888' }}>
          {files.map((f, i) => (
            <div key={i}>📎 {f.name}</div>
          ))}
        </div>
      )}
      
      <div className="input-box">
        <button 
          onClick={() => fileInputRef.current?.click()}
          style={{
            background: '#3a3a3a',
            border: 'none',
            color: '#fff',
            padding: '12px',
            borderRadius: '8px',
            cursor: 'pointer'
          }}
        >
          📎
        </button>
        
        <input 
          ref={fileInputRef}
          type="file"
          multiple
          onChange={handleFileSelect}
          style={{ display: 'none' }}
        />
        
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Type a message..."
          disabled={disabled}
        />
        
        <button 
          onClick={handleSubmit}
          disabled={disabled || (!text.trim() && files.length === 0)}
        >
          Send
        </button>
      </div>
    </div>
  )
}

export default InputBox
function Message({ message }) {
  const isCode = message.content.includes('```') || message.content.includes('def ') || message.content.includes('function ')
  
  return (
    <div className={`message ${message.role}`}>
      <div style={{ fontSize: '12px', color: '#888', marginBottom: '8px' }}>
        {message.role === 'user' ? 'You' : 'AI'}
      </div>
      
      {isCode ? (
        <pre><code>{message.content}</code></pre>
      ) : (
        <div>{message.content}</div>
      )}
      
      {message.files && message.files.length > 0 && (
        <div style={{ marginTop: '10px', fontSize: '12px', color: '#888' }}>
          📎 {message.files.length} file(s) attached
        </div>
      )}
    </div>
  )
}

export default Message
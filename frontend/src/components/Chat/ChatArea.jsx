import { useState } from 'react'
import Message from './Message'
import InputBox from './InputBox'

function ChatArea({ currentChat }) {
  const [messages, setMessages] = useState([])
  const [isLoading, setIsLoading] = useState(false)

  const handleSendMessage = async (content, files) => {
    const userMessage = {
      id: Date.now(),
      role: 'user',
      content,
      files,
      timestamp: new Date()
    }
    
    setMessages(prev => [...prev, userMessage])
    setIsLoading(true)

    try {
      const response = await fetch('http://localhost:8000/ai/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          description: content,
          language: 'python'
        })
      })
      
      const data = await response.json()
      
      const aiMessage = {
        id: Date.now() + 1,
        role: 'assistant',
        content: data.code || data.message || 'No response',
        timestamp: new Date()
      }
      
      setMessages(prev => [...prev, aiMessage])
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="chat-area">
      <div className="messages-container">
        {messages.length === 0 ? (
          <div style={{ 
            textAlign: 'center', 
            color: '#666', 
            marginTop: '100px' 
          }}>
            <h2>Start a conversation</h2>
            <p>Ask me anything!</p>
          </div>
        ) : (
          messages.map(msg => (
            <Message key={msg.id} message={msg} />
          ))
        )}
        {isLoading && (
          <div style={{ textAlign: 'center', color: '#666' }}>
            Thinking...
          </div>
        )}
      </div>
      
      <InputBox 
        onSend={handleSendMessage}
        disabled={isLoading}
      />
    </div>
  )
}

export default ChatArea
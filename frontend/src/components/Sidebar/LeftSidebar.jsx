import { useState } from 'react'

function LeftSidebar({ currentChat, currentProject, onChatSelect, onProjectSelect }) {
  const [chatsOpen, setChatsOpen] = useState(true)
  const [projectsOpen, setProjectsOpen] = useState(true)
  
  const [chats] = useState([
    { id: 1, title: 'Chat 1', date: '2025-01-15' },
    { id: 2, title: 'Chat 2', date: '2025-01-14' }
  ])
  
  const [projects] = useState([
    { id: 1, name: 'AranAI', path: '/aranai' }
  ])

  return (
    <div className="sidebar left-sidebar">
      <div className="accordion-section">
        <button 
          className="accordion-header"
          onClick={() => setChatsOpen(!chatsOpen)}
        >
          <span>💬 Chats</span>
          <span>{chatsOpen ? '▼' : '▶'}</span>
        </button>
        
        {chatsOpen && (
          <div className="accordion-content">
            {chats.map(chat => (
              <div 
                key={chat.id}
                className={`chat-item ${currentChat?.id === chat.id ? 'active' : ''}`}
                onClick={() => onChatSelect(chat)}
                style={{
                  padding: '10px',
                  cursor: 'pointer',
                  borderRadius: '6px',
                  marginBottom: '5px',
                  background: currentChat?.id === chat.id ? '#3a3a3a' : 'transparent'
                }}
              >
                <div style={{ fontWeight: '500', marginBottom: '4px' }}>
                  {chat.title}
                </div>
                <div style={{ fontSize: '12px', color: '#888' }}>
                  {chat.date}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="accordion-section">
        <button 
          className="accordion-header"
          onClick={() => setProjectsOpen(!projectsOpen)}
        >
          <span>📁 Projects</span>
          <span>{projectsOpen ? '▼' : '▶'}</span>
        </button>
        
        {projectsOpen && (
          <div className="accordion-content">
            {projects.map(project => (
              <div 
                key={project.id}
                className={`project-item ${currentProject?.id === project.id ? 'active' : ''}`}
                onClick={() => onProjectSelect(project)}
                style={{
                  padding: '10px',
                  cursor: 'pointer',
                  borderRadius: '6px',
                  background: currentProject?.id === project.id ? '#3a3a3a' : 'transparent'
                }}
              >
                <div style={{ fontWeight: '500' }}>{project.name}</div>
                <div style={{ fontSize: '12px', color: '#888' }}>{project.path}</div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default LeftSidebar
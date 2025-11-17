import { useState } from 'react'
import LeftSidebar from './components/Sidebar/LeftSidebar'
import RightSidebar from './components/Sidebar/RightSidebar'
import ChatArea from './components/Chat/ChatArea'
import './App.css'

function App() {
  const [leftOpen, setLeftOpen] = useState(true)
  const [rightOpen, setRightOpen] = useState(true)
  const [currentChat, setCurrentChat] = useState(null)
  const [currentProject, setCurrentProject] = useState(null)

  return (
    <div className="app">
      <header className="header">
        <div className="header-left">
          <button onClick={() => setLeftOpen(!leftOpen)}>☰</button>
          <h1>AranAI</h1>
        </div>
        <div className="header-right">
          <button onClick={() => setRightOpen(!rightOpen)}>⚙️</button>
        </div>
      </header>

      <div className="main-container">
        {leftOpen && (
          <LeftSidebar 
            currentChat={currentChat}
            currentProject={currentProject}
            onChatSelect={setCurrentChat}
            onProjectSelect={setCurrentProject}
          />
        )}

        <ChatArea currentChat={currentChat} />

        {rightOpen && (
          <RightSidebar currentProject={currentProject} />
        )}
      </div>
    </div>
  )
}

export default App
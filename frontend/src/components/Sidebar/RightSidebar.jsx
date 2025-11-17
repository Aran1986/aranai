import { useState, useEffect } from 'react'
import api from '../../services/api'

function RightSidebar({ currentProject }) {
  const [instructionsOpen, setInstructionsOpen] = useState(true)
  const [structureOpen, setStructureOpen] = useState(true)
  const [memoryOpen, setMemoryOpen] = useState(true)
  
  const [projectStructure, setProjectStructure] = useState(null)
  const [codeMemory, setCodeMemory] = useState('')

  useEffect(() => {
    if (currentProject) {
      loadProjectData()
    }
  }, [currentProject])

  const loadProjectData = async () => {
    try {
      const structure = await api.getProjectStructure()
      setProjectStructure(structure)
      
      const files = await api.getCodeFiles()
      const fullCode = files.files.map(f => 
        `// ${f.path}\n${f.content}\n\n`
      ).join('---\n\n')
      setCodeMemory(fullCode)
    } catch (error) {
      console.error('Error loading project data:', error)
    }
  }

  return (
    <div className="sidebar right-sidebar">
      <div className="accordion-section">
        <button 
          className="accordion-header"
          onClick={() => setInstructionsOpen(!instructionsOpen)}
        >
          <span>📋 Instructions</span>
          <span>{instructionsOpen ? '▼' : '▶'}</span>
        </button>
        
        {instructionsOpen && (
          <div className="accordion-content">
            <textarea 
              placeholder="Add instructions here..."
              style={{
                width: '100%',
                minHeight: '100px',
                background: '#1a1a1a',
                border: '1px solid #3a3a3a',
                borderRadius: '6px',
                padding: '10px',
                color: '#fff',
                fontFamily: 'monospace',
                fontSize: '12px'
              }}
            />
          </div>
        )}
      </div>

      <div className="accordion-section">
        <button 
          className="accordion-header"
          onClick={() => setStructureOpen(!structureOpen)}
        >
          <span>🗂️ Project Structure</span>
          <span>{structureOpen ? '▼' : '▶'}</span>
        </button>
        
        {structureOpen && (
          <div className="accordion-content">
            {projectStructure ? (
              <pre style={{
                fontSize: '11px',
                color: '#888',
                overflow: 'auto',
                maxHeight: '300px'
              }}>
                {JSON.stringify(projectStructure, null, 2)}
              </pre>
            ) : (
              <p style={{ color: '#666' }}>No project loaded</p>
            )}
          </div>
        )}
      </div>

      <div className="accordion-section">
        <button 
          className="accordion-header"
          onClick={() => setMemoryOpen(!memoryOpen)}
        >
          <span>🧠 Memory (Code)</span>
          <span>{memoryOpen ? '▼' : '▶'}</span>
        </button>
        
        {memoryOpen && (
          <div className="accordion-content">
            <pre style={{
              fontSize: '10px',
              color: '#888',
              overflow: 'auto',
              maxHeight: '400px',
              background: '#0a0a0a',
              padding: '10px',
              borderRadius: '4px'
            }}>
              {codeMemory || 'No code in memory'}
            </pre>
          </div>
        )}
      </div>
    </div>
  )
}

export default RightSidebar
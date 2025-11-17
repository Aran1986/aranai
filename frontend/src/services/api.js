const BASE_URL = 'http://localhost:8000'

const api = {
  async getProjectStructure() {
    const response = await fetch(`${BASE_URL}/project/structure`)
    return response.json()
  },

  async getCodeFiles() {
    const response = await fetch(`${BASE_URL}/project/files`)
    return response.json()
  },

  async generateCode(description, language = 'python') {
    const response = await fetch(`${BASE_URL}/ai/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ description, language })
    })
    return response.json()
  },

  async fixCode(filePath, errorMessage) {
    const response = await fetch(`${BASE_URL}/ai/fix`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ file_path: filePath, error_message: errorMessage })
    })
    return response.json()
  }
}

export default api
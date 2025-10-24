// Use a relative base by default so the dev server can proxy requests to the
// backend (configured in vite.config.ts). You can override with
// VITE_API_BASE_URL when needed.
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || ''

export const api = {
  // Document endpoints
  uploadDocument: async (file: File) => {
    const formData = new FormData()
    formData.append('file', file)

    const response = await fetch(`${API_BASE_URL}/api/v1/upload`, {
      method: 'POST',
      body: formData,
    })

    if (!response.ok) {
      throw new Error('Failed to upload document')
    }

    return response.json()
  },

  listDocuments: async () => {
    const response = await fetch(`${API_BASE_URL}/api/v1/documents`)
    if (!response.ok) {
      throw new Error('Failed to fetch documents')
    }
    return response.json()
  },

  deleteDocument: async (documentId: string) => {
    const response = await fetch(`${API_BASE_URL}/api/v1/documents/${documentId}`, {
      method: 'DELETE',
    })
    if (!response.ok) {
      throw new Error('Failed to delete document')
    }
    return response.json()
  },

  // Job endpoints
  generateAnswers: async (assignmentFileId: string, useHandwriting: boolean = false, tone: string = 'academic') => {
    const response = await fetch(`${API_BASE_URL}/api/v1/generate-answers`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        assignment_file_id: assignmentFileId,
        use_handwriting: useHandwriting,
        tone,
      }),
    })

    if (!response.ok) {
      throw new Error('Failed to start answer generation')
    }

    return response.json()
  },

  getJobStatus: async (jobId: string) => {
    const response = await fetch(`${API_BASE_URL}/api/v1/jobs/${jobId}/status`)
    if (!response.ok) {
      throw new Error('Failed to fetch job status')
    }
    return response.json()
  },

  listGeneratedDocuments: async () => {
    const response = await fetch(`${API_BASE_URL}/api/v1/generated-documents`)
    if (!response.ok) {
      throw new Error('Failed to fetch generated documents')
    }
    return response.json()
  },
}

export const getWebSocketUrl = () => {
  // If API_BASE_URL is set and includes a protocol, use it; otherwise
  // construct the websocket URL from the current page location so dev server
  // proxying works correctly.
  if (API_BASE_URL && (API_BASE_URL.startsWith('http://') || API_BASE_URL.startsWith('https://'))) {
    const wsProtocol = API_BASE_URL.startsWith('https://') ? 'wss:' : 'ws:'
    const host = API_BASE_URL.replace('http://', '').replace('https://', '')
    return `${wsProtocol}//${host}/api/v1/ws/chat`
  }

  const wsProtocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
  return `${wsProtocol}//${window.location.host}/api/v1/ws/chat`
}


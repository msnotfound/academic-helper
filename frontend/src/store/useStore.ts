import { create } from 'zustand'

interface Message {
  id: string
  role: 'user' | 'assistant'
  content: string
  timestamp: Date
  // optional flag to mark messages as errors from the server
  error?: boolean
}

interface Document {
  id: string
  filename: string
  uploaded_at: string
  size: number
}

interface Job {
  id: string
  status: 'pending' | 'processing' | 'completed' | 'failed'
  progress: number
  message: string
  result?: any
  error?: string
}

interface AppState {
  // Chat state
  messages: Message[]
  addMessage: (message: Omit<Message, 'id' | 'timestamp'>) => void
  clearMessages: () => void

  // Documents state
  documents: Document[]
  setDocuments: (documents: Document[]) => void
  addDocument: (document: Document) => void
  removeDocument: (id: string) => void

  // Jobs state
  jobs: Map<string, Job>
  addJob: (id: string, job: Job) => void
  updateJob: (id: string, updates: Partial<Job>) => void

  // UI state
  currentMode: 'chat' | 'generate'
  setCurrentMode: (mode: 'chat' | 'generate') => void
  
  isLoading: boolean
  setIsLoading: (loading: boolean) => void
}

export const useStore = create<AppState>((set) => ({
  // Chat state
  messages: [],
  addMessage: (message) =>
    set((state) => ({
      messages: [
        ...state.messages,
        {
          ...message,
          id: Math.random().toString(36).substr(2, 9),
          timestamp: new Date(),
        },
      ],
    })),
  clearMessages: () => set({ messages: [] }),

  // Documents state
  documents: [],
  setDocuments: (documents) => set({ documents }),
  addDocument: (document) =>
    set((state) => ({
      documents: [...state.documents, document],
    })),
  removeDocument: (id) =>
    set((state) => ({
      documents: state.documents.filter((doc) => doc.id !== id),
    })),

  // Jobs state
  jobs: new Map(),
  addJob: (id, job) =>
    set((state) => {
      const newJobs = new Map(state.jobs)
      newJobs.set(id, job)
      return { jobs: newJobs }
    }),
  updateJob: (id, updates) =>
    set((state) => {
      const newJobs = new Map(state.jobs)
      const existingJob = newJobs.get(id)
      if (existingJob) {
        newJobs.set(id, { ...existingJob, ...updates })
      }
      return { jobs: newJobs }
    }),

  // UI state
  currentMode: 'chat',
  setCurrentMode: (mode) => set({ currentMode: mode }),
  
  isLoading: false,
  setIsLoading: (loading) => set({ isLoading: loading }),
}))


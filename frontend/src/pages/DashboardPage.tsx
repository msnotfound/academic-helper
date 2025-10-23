import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { useNavigate } from 'react-router-dom'
import { useStore } from '../store/useStore'
import { ChatInterface } from '../components/ChatInterface'
import { GenerateAnswers } from '../components/GenerateAnswers'
import { Button } from '../components/ui/Button'
import { MessageSquare, FileText, ArrowLeft, Sparkles } from 'lucide-react'
import { api } from '../lib/api'

export function DashboardPage() {
  const navigate = useNavigate()
  const { currentMode, setCurrentMode, setDocuments } = useStore()

  useEffect(() => {
    // Load documents on mount
    loadDocuments()
  }, [])

  const loadDocuments = async () => {
    try {
      const response = await api.listDocuments()
      setDocuments(response.documents || [])
    } catch (error) {
      console.error('Failed to load documents:', error)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-900 to-black">
      {/* Header */}
      <header className="border-b border-gray-800 bg-gray-900/50 backdrop-blur-lg sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Button
                variant="ghost"
                size="sm"
                onClick={() => navigate('/')}
              >
                <ArrowLeft className="w-5 h-5 mr-2" />
                Back
              </Button>
              <div>
                <h1 className="text-2xl font-bold text-white flex items-center gap-2">
                  <Sparkles className="w-6 h-6 text-primary-500" />
                  Exam Helper
                </h1>
              </div>
            </div>

            <div className="flex gap-2">
              <Button
                variant={currentMode === 'chat' ? 'primary' : 'outline'}
                onClick={() => setCurrentMode('chat')}
              >
                <MessageSquare className="w-5 h-5 mr-2" />
                Chat Mode
              </Button>
              <Button
                variant={currentMode === 'generate' ? 'primary' : 'outline'}
                onClick={() => setCurrentMode('generate')}
              >
                <FileText className="w-5 h-5 mr-2" />
                Generate Mode
              </Button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <motion.div
          key={currentMode}
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          exit={{ opacity: 0, x: -20 }}
          transition={{ duration: 0.3 }}
        >
          {currentMode === 'chat' ? (
            <div className="bg-gray-800/50 rounded-xl border border-gray-700 overflow-hidden" style={{ height: 'calc(100vh - 200px)' }}>
              <ChatInterface />
            </div>
          ) : (
            <div className="max-w-4xl mx-auto">
              <GenerateAnswers />
            </div>
          )}
        </motion.div>
      </main>
    </div>
  )
}


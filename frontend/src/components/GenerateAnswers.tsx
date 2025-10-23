import { useState, useEffect } from 'react'
import { FileUploader } from './FileUploader'
import { Card } from './ui/Card'
import { Button } from './ui/Button'
import { useStore } from '../store/useStore'
import { api } from '../lib/api'
import { FileText, Sparkles, Download, CheckCircle2, Clock, AlertCircle } from 'lucide-react'
import { motion, AnimatePresence } from 'framer-motion'

export function GenerateAnswers() {
  const { documents } = useStore()
  const [selectedDoc, setSelectedDoc] = useState<string>('')
  const [tone, setTone] = useState('academic')
  const [activeJobs, setActiveJobs] = useState<Map<string, any>>(new Map())

  const handleGenerate = async () => {
    if (!selectedDoc) return

    try {
      const response = await api.generateAnswers(selectedDoc, false, tone)
      
      // Add to active jobs
      setActiveJobs(prev => new Map(prev).set(response.job_id, {
        id: response.job_id,
        documentId: selectedDoc,
        status: 'pending',
        progress: 0,
      }))

      // Start polling for status
      pollJobStatus(response.job_id)
    } catch (error) {
      console.error('Failed to start generation:', error)
    }
  }

  const pollJobStatus = async (jobId: string) => {
    const interval = setInterval(async () => {
      try {
        const status = await api.getJobStatus(jobId)
        
        setActiveJobs(prev => {
          const newJobs = new Map(prev)
          newJobs.set(jobId, status)
          return newJobs
        })

        if (status.status === 'completed' || status.status === 'failed') {
          clearInterval(interval)
        }
      } catch (error) {
        console.error('Failed to fetch job status:', error)
        clearInterval(interval)
      }
    }, 2000)

    // Cleanup after 5 minutes
    setTimeout(() => clearInterval(interval), 5 * 60 * 1000)
  }

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'pending':
      case 'processing':
        return <Clock className="w-5 h-5 text-yellow-500 animate-spin" />
      case 'completed':
        return <CheckCircle2 className="w-5 h-5 text-green-500" />
      case 'failed':
        return <AlertCircle className="w-5 h-5 text-red-500" />
      default:
        return <Clock className="w-5 h-5 text-gray-500" />
    }
  }

  return (
    <div className="space-y-6">
      {/* Upload Section */}
      <div>
        <h2 className="text-xl font-semibold text-white mb-4">Upload Assignment</h2>
        <FileUploader />
      </div>

      {/* Document Selection */}
      {documents.length > 0 && (
        <div>
          <h2 className="text-xl font-semibold text-white mb-4">Select Document</h2>
          <div className="grid gap-3">
            {documents.map((doc) => (
              <motion.div
                key={doc.id}
                whileHover={{ scale: 1.01 }}
                whileTap={{ scale: 0.99 }}
              >
                <Card
                  className={`cursor-pointer transition-colors ${
                    selectedDoc === doc.id
                      ? 'border-2 border-primary-500 bg-primary-500/10'
                      : 'border border-gray-700 hover:border-gray-600'
                  }`}
                  onClick={() => setSelectedDoc(doc.id)}
                >
                  <div className="flex items-center gap-3">
                    <FileText className="w-8 h-8 text-primary-500" />
                    <div className="flex-1">
                      <p className="font-medium text-white">{doc.filename}</p>
                      <p className="text-xs text-gray-400">
                        {new Date(doc.uploaded_at).toLocaleDateString()}
                      </p>
                    </div>
                    {selectedDoc === doc.id && (
                      <CheckCircle2 className="w-6 h-6 text-primary-500" />
                    )}
                  </div>
                </Card>
              </motion.div>
            ))}
          </div>
        </div>
      )}

      {/* Tone Selection */}
      {selectedDoc && (
        <div>
          <h2 className="text-xl font-semibold text-white mb-4">Select Tone</h2>
          <div className="flex gap-3">
            {['academic', 'casual', 'concise'].map((t) => (
              <Button
                key={t}
                variant={tone === t ? 'primary' : 'outline'}
                onClick={() => setTone(t)}
              >
                {t.charAt(0).toUpperCase() + t.slice(1)}
              </Button>
            ))}
          </div>
        </div>
      )}

      {/* Generate Button */}
      {selectedDoc && (
        <Button
          onClick={handleGenerate}
          size="lg"
          className="w-full"
        >
          <Sparkles className="w-5 h-5 mr-2" />
          Generate Answers
        </Button>
      )}

      {/* Active Jobs */}
      {activeJobs.size > 0 && (
        <div>
          <h2 className="text-xl font-semibold text-white mb-4">Generation Progress</h2>
          <div className="space-y-3">
            <AnimatePresence>
              {Array.from(activeJobs.values()).map((job) => (
                <motion.div
                  key={job.job_id || job.id}
                  initial={{ opacity: 0, y: -20 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, x: 100 }}
                >
                  <Card>
                    <div className="flex items-center gap-3">
                      {getStatusIcon(job.status)}
                      <div className="flex-1">
                        <p className="font-medium text-white">
                          {job.status === 'completed' ? 'Generation Complete' : job.message || 'Processing...'}
                        </p>
                        {job.progress !== undefined && job.progress > 0 && (
                          <div className="mt-2 w-full bg-gray-700 rounded-full h-2">
                            <motion.div
                              initial={{ width: 0 }}
                              animate={{ width: `${job.progress}%` }}
                              className="bg-primary-500 h-2 rounded-full"
                            />
                          </div>
                        )}
                      </div>
                      {job.status === 'completed' && job.result?.output_path && (
                        <Button size="sm" variant="outline">
                          <Download className="w-4 h-4 mr-2" />
                          Download
                        </Button>
                      )}
                    </div>
                  </Card>
                </motion.div>
              ))}
            </AnimatePresence>
          </div>
        </div>
      )}
    </div>
  )
}


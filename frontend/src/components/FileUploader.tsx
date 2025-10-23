import { useCallback, useState } from 'react'
import { useDropzone } from 'react-dropzone'
import { Upload, File, X, CheckCircle, AlertCircle } from 'lucide-react'
import { motion, AnimatePresence } from 'framer-motion'
import { Card } from './ui/Card'
import { Button } from './ui/Button'
import { api } from '../lib/api'
import { useStore } from '../store/useStore'
import { cn } from '../lib/utils'

interface UploadedFile {
  file: File
  status: 'uploading' | 'success' | 'error'
  progress: number
  error?: string
}

export function FileUploader() {
  const [uploadedFiles, setUploadedFiles] = useState<UploadedFile[]>([])
  const { addDocument } = useStore()

  const onDrop = useCallback(async (acceptedFiles: File[]) => {
    for (const file of acceptedFiles) {
      // Add file to list with uploading status
      const uploadFile: UploadedFile = {
        file,
        status: 'uploading',
        progress: 0,
      }

      setUploadedFiles((prev) => [...prev, uploadFile])

      try {
        // Upload file
        const response = await api.uploadDocument(file)
        
        // Update status to success
        setUploadedFiles((prev) =>
          prev.map((f) =>
            f.file === file
              ? { ...f, status: 'success', progress: 100 }
              : f
          )
        )

        // Add to documents store
        addDocument({
          id: response.document_id,
          filename: file.name,
          uploaded_at: new Date().toISOString(),
          size: file.size,
        })

        // Remove from list after 3 seconds
        setTimeout(() => {
          setUploadedFiles((prev) => prev.filter((f) => f.file !== file))
        }, 3000)
      } catch (error) {
        setUploadedFiles((prev) =>
          prev.map((f) =>
            f.file === file
              ? {
                  ...f,
                  status: 'error',
                  error: error instanceof Error ? error.message : 'Upload failed',
                }
              : f
          )
        )
      }
    }
  }, [addDocument])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
    },
    multiple: true,
  })

  const removeFile = (file: File) => {
    setUploadedFiles((prev) => prev.filter((f) => f.file !== file))
  }

  return (
    <div className="space-y-4">
      <div
        {...getRootProps()}
        className={cn(
          'relative overflow-hidden rounded-xl border-2 border-dashed transition-all duration-300 cursor-pointer',
          isDragActive
            ? 'border-primary-500 bg-primary-500/10'
            : 'border-gray-700 hover:border-gray-600 bg-gray-800/30'
        )}
      >
        <input {...getInputProps()} />
        
        <div className="p-12 text-center">
          <motion.div
            animate={{
              y: isDragActive ? -10 : 0,
              scale: isDragActive ? 1.1 : 1,
            }}
            className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-primary-500/20 mb-4"
          >
            <Upload className={cn(
              'w-8 h-8 transition-colors',
              isDragActive ? 'text-primary-400' : 'text-primary-500'
            )} />
          </motion.div>

          <h3 className="text-lg font-semibold text-white mb-2">
            {isDragActive ? 'Drop files here' : 'Upload Documents'}
          </h3>
          <p className="text-gray-400 text-sm mb-4">
            Drag and drop PDF files here, or click to browse
          </p>
          <Button variant="outline" size="sm">
            Select Files
          </Button>
        </div>

        {/* Animated background effect */}
        {isDragActive && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="absolute inset-0 bg-gradient-to-r from-primary-500/10 to-primary-600/10 pointer-events-none"
          />
        )}
      </div>

      {/* Uploaded files list */}
      <AnimatePresence>
        {uploadedFiles.length > 0 && (
          <div className="space-y-2">
            {uploadedFiles.map((uploadFile, index) => (
              <motion.div
                key={`${uploadFile.file.name}-${index}`}
                initial={{ opacity: 0, y: -20 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, x: 100 }}
              >
                <Card className="flex items-center gap-3 p-4">
                  <File className="w-8 h-8 text-primary-500 flex-shrink-0" />
                  
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-white truncate">
                      {uploadFile.file.name}
                    </p>
                    <p className="text-xs text-gray-400">
                      {(uploadFile.file.size / 1024 / 1024).toFixed(2)} MB
                    </p>
                    
                    {uploadFile.status === 'uploading' && (
                      <div className="mt-2 w-full bg-gray-700 rounded-full h-1.5">
                        <motion.div
                          initial={{ width: 0 }}
                          animate={{ width: '100%' }}
                          transition={{ duration: 2, ease: 'easeInOut' }}
                          className="bg-primary-500 h-1.5 rounded-full"
                        />
                      </div>
                    )}
                  </div>

                  {uploadFile.status === 'success' && (
                    <CheckCircle className="w-6 h-6 text-green-500" />
                  )}
                  
                  {uploadFile.status === 'error' && (
                    <AlertCircle className="w-6 h-6 text-red-500" />
                  )}

                  {uploadFile.status !== 'success' && (
                    <button
                      onClick={() => removeFile(uploadFile.file)}
                      className="p-1 hover:bg-gray-700 rounded-lg transition-colors"
                    >
                      <X className="w-5 h-5 text-gray-400" />
                    </button>
                  )}
                </Card>
              </motion.div>
            ))}
          </div>
        )}
      </AnimatePresence>
    </div>
  )
}


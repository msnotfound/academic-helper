# 🚀 Deployment Checklist

Use this checklist when deploying Exam Helper to production.

## Pre-Deployment

### Environment Setup
- [ ] Verify Docker and Docker Compose are installed
- [ ] Ensure sufficient disk space (min 20GB)
- [ ] Ensure sufficient RAM (min 8GB, recommended 16GB)
- [ ] Check port availability (5173, 8000, 6379, 11434)

### Configuration
- [ ] Review `.env` file settings
- [ ] Update `OLLAMA_MODEL` if needed
- [ ] Configure `BACKEND_CORS_ORIGINS` for production domain
- [ ] Set appropriate resource limits in docker-compose.yml

## Build & Test

### Local Testing
- [ ] Build all containers: `docker-compose build`
- [ ] Start services: `docker-compose up`
- [ ] Wait for Ollama model download (~5-10 minutes first time)
- [ ] Check all services are running: `docker-compose ps`
- [ ] Verify frontend loads: http://localhost:5173
- [ ] Verify backend API: http://localhost:8000/health
- [ ] Test document upload
- [ ] Test chat functionality
- [ ] Test answer generation
- [ ] Check logs for errors: `docker-compose logs`

### Performance Testing
- [ ] Upload multiple documents
- [ ] Test concurrent chat sessions
- [ ] Monitor memory usage
- [ ] Monitor CPU usage
- [ ] Check response times

## Production Configuration

### Frontend (Production Build)
Update `frontend/Dockerfile` to use multi-stage build:

```dockerfile
FROM node:20-alpine as builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
RUN npm run build

FROM nginx:stable-alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### Backend Security
- [ ] Remove `--reload` flag from backend command
- [ ] Set strong Redis password
- [ ] Configure firewall rules
- [ ] Enable HTTPS/TLS
- [ ] Set up rate limiting
- [ ] Add authentication if needed

### docker-compose.yml Updates
```yaml
# Update frontend port for production
frontend:
  ports:
    - "80:80"  # or "443:443" for HTTPS

# Add Redis password
redis:
  command: redis-server --requirepass YOUR_PASSWORD

# Add resource limits
backend:
  deploy:
    resources:
      limits:
        cpus: '2'
        memory: 4G
```

## Deployment Steps

### 1. Server Setup
- [ ] Provision server (cloud or on-premise)
- [ ] Install Docker and Docker Compose
- [ ] Configure firewall
- [ ] Set up domain name and DNS
- [ ] Configure SSL/TLS certificates (Let's Encrypt)

### 2. Application Deployment
```bash
# Clone or copy project to server
git clone <repository> exam-helper
cd exam-helper

# Copy and configure environment
cp .env.example .env
nano .env

# Build and start
docker-compose build
docker-compose up -d

# View logs
docker-compose logs -f
```

### 3. Post-Deployment Checks
- [ ] All containers running: `docker-compose ps`
- [ ] Frontend accessible via domain
- [ ] Backend API responding: `curl https://yourdomain.com/api/health`
- [ ] WebSocket connections working
- [ ] File uploads functioning
- [ ] Background workers processing tasks
- [ ] Redis connection successful
- [ ] Ollama model loaded

## Monitoring

### Health Checks
Add to your monitoring system:
- [ ] Frontend uptime (port 80/443)
- [ ] Backend API health endpoint
- [ ] Redis connectivity
- [ ] Ollama service status
- [ ] Worker queue length
- [ ] Disk space monitoring
- [ ] Memory usage monitoring

### Logging
- [ ] Set up log aggregation
- [ ] Configure log rotation
- [ ] Monitor error rates
- [ ] Set up alerts for critical errors

```bash
# View logs by service
docker-compose logs -f backend
docker-compose logs -f worker
docker-compose logs -f ollama
```

## Backup Strategy

### Data to Backup
- [ ] `/data/uploads` - Uploaded documents
- [ ] `/data/vector_store` - ChromaDB embeddings
- [ ] `/data/generated` - Generated PDFs
- [ ] `.env` file
- [ ] `docker-compose.yml` (if customized)

### Backup Script Example
```bash
#!/bin/bash
BACKUP_DIR="/backups/exam-helper-$(date +%Y%m%d)"
mkdir -p $BACKUP_DIR
cp -r ./data $BACKUP_DIR/
cp .env $BACKUP_DIR/
tar -czf $BACKUP_DIR.tar.gz $BACKUP_DIR
rm -rf $BACKUP_DIR
```

## Scaling Considerations

### Horizontal Scaling
To scale workers:
```bash
docker-compose up -d --scale worker=3
```

### Resource Optimization
- [ ] Adjust Ollama model size based on server capacity
- [ ] Configure Celery worker concurrency
- [ ] Tune ChromaDB settings
- [ ] Optimize Redis memory settings

## Troubleshooting

### Common Issues

**Ollama fails to start**
- Check available memory
- Try smaller model: `OLLAMA_MODEL=mistral`

**Worker tasks failing**
- Check worker logs: `docker-compose logs -f worker`
- Verify Redis connection
- Check disk space

**Frontend can't reach backend**
- Verify CORS settings
- Check nginx configuration
- Verify network connectivity

**High memory usage**
- Reduce worker concurrency
- Use smaller Ollama model
- Increase server resources

## Rollback Plan

### Quick Rollback
```bash
# Stop current deployment
docker-compose down

# Restore from backup
tar -xzf /backups/exam-helper-YYYYMMDD.tar.gz
cp -r exam-helper-YYYYMMDD/data ./

# Start previous version
docker-compose up -d
```

## Security Checklist

- [ ] All secrets in environment variables (not hardcoded)
- [ ] HTTPS enabled with valid certificate
- [ ] CORS properly configured
- [ ] Redis password protected
- [ ] File upload size limits set
- [ ] Rate limiting implemented
- [ ] Regular security updates
- [ ] Firewall configured (only necessary ports open)
- [ ] No debug mode in production
- [ ] Secure headers configured in nginx

## Post-Deployment

### Documentation
- [ ] Update internal documentation with server details
- [ ] Document any custom configurations
- [ ] Create runbook for common operations
- [ ] Train team on deployment process

### Monitoring Setup
- [ ] Set up uptime monitoring
- [ ] Configure error alerting
- [ ] Set up performance monitoring
- [ ] Create dashboard for key metrics

### User Communication
- [ ] Announce launch to users
- [ ] Provide user documentation
- [ ] Set up support channel
- [ ] Create feedback mechanism

## Maintenance

### Regular Tasks
- [ ] Weekly: Review logs for errors
- [ ] Weekly: Check disk space usage
- [ ] Monthly: Update dependencies
- [ ] Monthly: Review and optimize performance
- [ ] Quarterly: Security audit
- [ ] Quarterly: Backup restoration test

### Update Procedure
```bash
# Pull latest changes
git pull

# Rebuild containers
docker-compose build

# Restart with zero downtime (if configured)
docker-compose up -d

# Verify deployment
docker-compose ps
docker-compose logs -f
```

## Success Criteria

Deployment is successful when:
- ✅ All services are running
- ✅ Frontend is accessible
- ✅ Users can upload documents
- ✅ Chat functionality works
- ✅ Answer generation completes
- ✅ No critical errors in logs
- ✅ Response times are acceptable
- ✅ Monitoring is active

---

**Remember**: Always test in a staging environment before production deployment!


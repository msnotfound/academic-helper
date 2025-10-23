# Docker Commands Quick Reference

## ⚠️ Important: Docker Compose V2

This project uses **Docker Compose V2** which uses `docker compose` (with a space) instead of the old `docker-compose` (with a hyphen).

If you have the old version, either:
- Update Docker to get Compose V2
- Replace `docker compose` with `docker-compose` in all commands

---

## Starting & Stopping

```bash
# Build and start all services
docker compose up --build

# Start in detached mode (background)
docker compose up -d

# Stop all services
docker compose down

# Stop and remove volumes (fresh start)
docker compose down -v
```

---

## Viewing Logs

```bash
# All services
docker compose logs -f

# Specific service
docker compose logs -f backend
docker compose logs -f frontend
docker compose logs -f worker
docker compose logs -f ollama
docker compose logs -f redis

# Last 100 lines
docker compose logs --tail=100 backend
```

---

## Service Management

```bash
# Check service status
docker compose ps

# Restart a service
docker compose restart backend

# Restart all services
docker compose restart

# Stop a specific service
docker compose stop worker

# Start a stopped service
docker compose start worker
```

---

## Scaling Services

```bash
# Scale workers to 3 instances
docker compose up -d --scale worker=3

# Scale back to 1
docker compose up -d --scale worker=1
```

---

## Executing Commands

```bash
# Enter backend container
docker compose exec backend bash

# Enter frontend container
docker compose exec frontend sh

# Run Python command in backend
docker compose exec backend python -c "print('Hello')"

# Pull Ollama model manually
docker compose exec ollama ollama pull llama3.1:8b

# List Ollama models
docker compose exec ollama ollama list
```

---

## Building & Updating

```bash
# Rebuild a specific service
docker compose build backend

# Rebuild without cache
docker compose build --no-cache

# Pull latest images
docker compose pull
```

---

## Debugging

```bash
# View container resource usage
docker compose stats

# Inspect a service
docker compose config

# Validate docker-compose.yml
docker compose config --quiet

# View service ports
docker compose port backend 8000
```

---

## Database & Volumes

```bash
# List volumes
docker volume ls

# Inspect volume
docker volume inspect academic_helper_ollama_data

# Remove all volumes (⚠️ deletes data)
docker compose down -v
```

---

## Cleanup

```bash
# Remove stopped containers
docker compose rm

# Remove all containers and networks
docker compose down

# Remove everything including volumes
docker compose down -v

# Prune unused Docker resources
docker system prune -a
```

---

## Health Checks

```bash
# Check backend health
curl http://localhost:8000/health

# Check if frontend is responding
curl http://localhost:5173

# Check Redis
docker compose exec redis redis-cli ping

# Check Ollama
curl http://localhost:11434/api/tags
```

---

## Troubleshooting Commands

```bash
# Service won't start - check logs
docker compose logs backend

# Port conflict - check what's using port
sudo lsof -i :8000
sudo lsof -i :5173

# Container keeps restarting - check logs
docker compose logs --tail=50 worker

# Out of memory - check resource usage
docker compose stats

# Network issues - restart networking
docker compose down
docker compose up -d

# Fresh start - remove everything
docker compose down -v
docker system prune -a
docker compose up --build
```

---

## Development Workflow

```bash
# Start development
docker compose up

# Make changes to code (auto-reload enabled)
# Frontend: Vite HMR
# Backend: uvicorn --reload

# View live logs
docker compose logs -f backend frontend

# Restart after config changes
docker compose restart

# Rebuild after dependency changes
docker compose build
docker compose up -d
```

---

## Production Commands

```bash
# Build for production
docker compose -f docker-compose.prod.yml build

# Start production
docker compose -f docker-compose.prod.yml up -d

# View production logs
docker compose -f docker-compose.prod.yml logs -f
```

---

## Quick Aliases (Optional)

Add to your `~/.bashrc` or `~/.zshrc`:

```bash
alias dc='docker compose'
alias dcu='docker compose up'
alias dcd='docker compose down'
alias dcl='docker compose logs -f'
alias dcp='docker compose ps'
alias dcr='docker compose restart'
```

Then use:
```bash
dc up -d
dcl backend
dcp
```

---

## Common Issues

### "docker-compose: command not found"
You have Compose V2. Use `docker compose` instead of `docker-compose`

### "port is already allocated"
Another service is using that port:
```bash
sudo lsof -i :8000
# Kill the process or change the port in docker-compose.yml
```

### "Cannot connect to Docker daemon"
Start Docker Desktop or Docker service:
```bash
sudo systemctl start docker
```

### "No space left on device"
Clean up Docker resources:
```bash
docker system prune -a --volumes
```

---

For more help, see the official docs:
https://docs.docker.com/compose/reference/


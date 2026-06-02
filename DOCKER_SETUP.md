# Docker Setup Guide for Full-Stack AI Application

## Overview
This guide explains how to build and run your full-stack AI application using Docker and Docker Compose.

## Project Structure
```
.
├── backend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── main.py
│   ├── engine.py
│   └── requirements.txt
├── frontend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── package.json
│   └── src/
├── notebooks/my_assignment_vector_db/  # ChromaDB data
│   └── chroma.sqlite3
├── docker-compose.yml
└── .env.example
```

## Services Configuration

### Backend Service
- **Base Image**: `python:3.11-slim`
- **Port**: 8000 (exposed)
- **Runs**: FastAPI application via Uvicorn
- **Volume**: ChromaDB mounted at `/app/chroma_db`
- **Environment Variable**: `CHROMA_DB_PATH=/app/chroma_db`

### Frontend Service
- **Base Image**: `node:18-alpine` (multi-stage build)
- **Port**: 3000 (exposed)
- **Runs**: Next.js application in production mode
- **Depends On**: Backend service (waits for health check)
- **API URL**: Points to backend service via `http://backend:8000`

### Volume Mounting
- Host path: `./notebooks/my_assignment_vector_db`
- Container path: `/app/chroma_db`
- This ensures ChromaDB data persists between container runs

---

## Quick Start

### Prerequisites
- Docker installed (v20.10+)
- Docker Compose installed (v2.0+)

### Step 1: Build the Images
```bash
docker-compose build
```
This will build both the backend and frontend images.

### Step 2: Start the Services
```bash
docker-compose up -d
```
The `-d` flag runs containers in detached mode (background).

### Step 3: Verify Services are Running
```bash
docker-compose ps
```
You should see:
- `ai_backend` (Port 8000)
- `ai_frontend` (Port 3000)

### Step 4: Access Your Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

---

## Common Commands

### View Logs
```bash
# View all logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Stop Services
```bash
docker-compose down
```
This stops and removes containers (volumes are preserved).

### Rebuild and Restart
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Execute Commands in Running Container
```bash
# Backend
docker-compose exec backend python -c "import chroma; print('Chroma working')"

# Frontend
docker-compose exec frontend npm list
```

### Check Container Health
```bash
docker-compose ps
```
Look at the STATUS column to see health status.

---

## Environment Variables

The `docker-compose.yml` sets the following environment variables:

**Backend:**
- `PYTHONUNBUFFERED=1` - Ensure Python output is logged immediately
- `CHROMA_DB_PATH=/app/chroma_db` - Path to ChromaDB inside the container

**Frontend:**
- `NODE_ENV=production` - Production environment
- `NEXT_PUBLIC_API_URL=http://backend:8000` - Backend API endpoint

To override, create a `.env` file in the root directory or modify `docker-compose.yml`.

---

## Database Persistence

Your ChromaDB data in `./notebooks/my_assignment_vector_db` is automatically mounted to `/app/chroma_db` in the backend container. This ensures:
- ✅ Data persists between container restarts
- ✅ Host machine can directly access/modify the database
- ✅ No data loss when containers are removed (as long as `docker-compose down` is used without `-v`)

---

## Troubleshooting

### Containers Keep Restarting
Check logs:
```bash
docker-compose logs backend
docker-compose logs frontend
```

### Port Already in Use
If ports 3000 or 8000 are already in use:
1. Modify the port mapping in `docker-compose.yml`
2. Example: Change `"3000:3000"` to `"3001:3000"`

### Backend Can't Access ChromaDB
Verify the volume mount:
```bash
docker-compose exec backend ls -la /app/chroma_db
```

### Frontend Can't Connect to Backend
Ensure backend is healthy:
```bash
docker-compose ps
```
The backend should show `(healthy)` status.

---

## Best Practices Applied

✅ **Multi-stage builds** (Frontend) - Reduces final image size by building in one stage and copying only production artifacts
✅ **Health checks** - Both services include health checks for better orchestration
✅ **Environment variables** - Configuration is externalized for flexibility
✅ **Volume mounting** - Database data persists across container lifecycle
✅ **.dockerignore files** - Reduces image size by excluding unnecessary files
✅ **Service dependencies** - Frontend waits for backend to be healthy before starting
✅ **Network isolation** - Services communicate via custom bridge network
✅ **Restart policy** - Containers automatically restart unless manually stopped

---

## Production Considerations

For production deployments:
1. Use specific image versions (not `latest`)
2. Set `restart_policy` to `always` or use Kubernetes
3. Implement secrets management for sensitive data
4. Add resource limits in `docker-compose.yml`
5. Use a reverse proxy (nginx) for the frontend
6. Implement proper logging and monitoring

---

## Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Reference](https://docs.docker.com/compose/compose-file/)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [Next.js Docker Deployment](https://nextjs.org/docs/deployment/docker)

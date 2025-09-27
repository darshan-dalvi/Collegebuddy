# Docker Setup and Usage Guide

This document provides detailed instructions for running CollegeBuddy using Docker with the `uv` package manager.

## Prerequisites

- Docker installed on your system
- Docker Compose (optional, for easier management)
- Your Groq API key

## Quick Start with Docker Compose (Recommended)

1. **Set up environment variables:**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env and add your GROQ_API_KEY
   nano .env  # or use your preferred editor
   ```

2. **Start the application:**
   ```bash
   docker-compose up -d
   ```

3. **Access the application:**
   - Main interface: http://localhost:8000
   - API documentation: http://localhost:8000/docs
   - Health check: http://localhost:8000/health

4. **View logs:**
   ```bash
   docker-compose logs -f
   ```

5. **Stop the application:**
   ```bash
   docker-compose down
   ```

## Manual Docker Commands

### Building the Image

**Development build:**
```bash
docker build -t collegebuddy:latest .
```

**Production build (multi-stage):**
```bash
docker build -f Dockerfile.production -t collegebuddy:production .
```

### Running the Container

**Development container:**
```bash
docker run -d \
  --name collegebuddy-app \
  -p 8000:8000 \
  --env-file .env \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/logs:/app/logs" \
  -v "$(pwd)/cache:/app/cache" \
  collegebuddy:latest
```

**Production container:**
```bash
docker run -d \
  --name collegebuddy-app \
  -p 8000:8000 \
  --env-file .env \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/logs:/app/logs" \
  -v "$(pwd)/cache:/app/cache" \
  collegebuddy:production
```

## Using the Management Scripts

### Linux/macOS (Bash)

```bash
# Make the script executable
chmod +x docker.sh

# Build development image and run
./docker.sh build-dev
./docker.sh run

# Or use docker-compose (recommended)
./docker.sh compose-up

# View logs
./docker.sh logs

# Stop the application
./docker.sh stop
# or
./docker.sh compose-down

# Cleanup everything
./docker.sh cleanup
```

### Windows (PowerShell)

```powershell
# Build development image and run
.\docker.ps1 build-dev
.\docker.ps1 run

# Or use docker-compose (recommended)
.\docker.ps1 compose-up

# View logs
.\docker.ps1 logs

# Stop the application
.\docker.ps1 stop
# or
.\docker.ps1 compose-down

# Cleanup everything
.\docker.ps1 cleanup
```

## Docker Configuration Details

### Environment Variables

The following environment variables are supported:

- `GROQ_API_KEY` (required): Your Groq API key
- `GROQ_MODEL` (optional): Groq model to use (default: llama-3.1-8b-instant)

### Volume Mounts

The Docker setup uses the following volume mounts for data persistence:

- `./data:/app/data` - Document storage and search index
- `./logs:/app/logs` - Application logs
- `./cache:/app/cache` - Model cache (embeddings)

### Ports

- `8000` - Main application port (HTTP)

### Health Checks

The container includes a health check endpoint at `/health` that:
- Checks if the application is responding
- Verifies that the search index is loaded
- Confirms that the query engine is ready
- Validates Groq LLM configuration

## Package Management with uv

The Dockerfile uses `uv` as the package manager, which provides:

- **Fast dependency resolution** - Much faster than pip
- **Reproducible builds** - Uses `uv.lock` for exact dependency versions
- **Virtual environment management** - Automatic virtual environment handling
- **Python version management** - Ensures correct Python version

### uv Commands in Docker Context

The container uses these key uv commands:

```bash
# Sync dependencies (equivalent to pip install)
uv sync

# Run the application
uv run server.py

# Add a new dependency (if developing)
uv add package-name

# Update dependencies
uv sync --upgrade
```

## Development vs Production Images

### Development Image (`Dockerfile`)
- Single-stage build
- Includes development tools
- Suitable for development and testing
- Smaller build complexity

### Production Image (`Dockerfile.production`)
- Multi-stage build
- Optimized for production use
- Smaller final image size
- No unnecessary build tools in final image
- Better security (non-root user)

## Troubleshooting

### Common Issues

1. **Permission denied errors:**
   ```bash
   # On Linux/macOS, ensure proper ownership
   sudo chown -R $USER:$USER data logs cache
   ```

2. **Port already in use:**
   ```bash
   # Change the port mapping in docker-compose.yml or docker run command
   -p 8001:8000  # Use port 8001 instead
   ```

3. **Environment file not found:**
   ```bash
   # Create .env from example
   cp .env.example .env
   # Add your GROQ_API_KEY to the .env file
   ```

4. **Container won't start:**
   ```bash
   # Check container logs
   docker logs collegebuddy-app
   ```

5. **Health check failing:**
   - Ensure GROQ_API_KEY is set correctly
   - Check if documents are uploaded to `data/docs/`
   - Verify the index is built (use `/rebuild-index` endpoint)

### Logs and Monitoring

```bash
# View real-time logs
docker logs -f collegebuddy-app

# View last 100 lines
docker logs --tail 100 collegebuddy-app

# View logs from specific time
docker logs --since="2h" collegebuddy-app
```

### Performance Tuning

For better performance in production:

1. **Resource limits:**
   ```yaml
   # Add to docker-compose.yml
   deploy:
     resources:
       limits:
         memory: 2G
         cpus: '1.0'
   ```

2. **Volume optimization:**
   - Use named volumes for better performance
   - Consider using tmpfs for cache directories

3. **Network optimization:**
   - Use Docker networks for multi-container setups
   - Consider using a reverse proxy (nginx) for production

## Security Considerations

1. **API Key Security:**
   - Never commit `.env` files to version control
   - Use Docker secrets in production environments
   - Consider using environment-specific configuration files

2. **Container Security:**
   - The production image runs as a non-root user
   - Minimal system packages installed
   - Regular security updates recommended

3. **Network Security:**
   - Consider using HTTPS in production
   - Implement proper firewall rules
   - Use private networks for multi-container deployments

## Updates and Maintenance

```bash
# Update the application
git pull
docker-compose build --no-cache
docker-compose up -d

# Update just the application container
docker-compose up -d --force-recreate collegebuddy
```
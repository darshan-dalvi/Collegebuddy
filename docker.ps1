# CollegeBuddy Docker Build and Run Script for PowerShell

param(
    [string]$Command = "help"
)

# Default values
$DOCKER_TAG = "collegebuddy:latest"
$PRODUCTION_TAG = "collegebuddy:production"
$CONTAINER_NAME = "collegebuddy-app"

# Function to print colored output
function Write-Status {
    param([string]$Message)
    Write-Host "[INFO] $Message" -ForegroundColor Blue
}

function Write-Success {
    param([string]$Message)
    Write-Host "[SUCCESS] $Message" -ForegroundColor Green
}

function Write-Error {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

function Write-Warning {
    param([string]$Message)
    Write-Host "[WARNING] $Message" -ForegroundColor Yellow
}

# Function to check if .env file exists
function Test-EnvFile {
    if (-not (Test-Path ".env")) {
        Write-Warning ".env file not found. Creating from .env.example..."
        if (Test-Path ".env.example") {
            Copy-Item ".env.example" ".env"
            Write-Warning "Please edit .env file and add your GROQ_API_KEY"
            return $false
        } else {
            Write-Error "Neither .env nor .env.example found!"
            return $false
        }
    }
    return $true
}

# Function to build the development image
function Build-Dev {
    Write-Status "Building development Docker image..."
    docker build -t $DOCKER_TAG .
    if ($LASTEXITCODE -eq 0) {
        Write-Success "Development image built successfully: $DOCKER_TAG"
    } else {
        Write-Error "Failed to build development image"
        exit 1
    }
}

# Function to build the production image
function Build-Prod {
    Write-Status "Building production Docker image..."
    docker build -f Dockerfile.production -t $PRODUCTION_TAG .
    if ($LASTEXITCODE -eq 0) {
        Write-Success "Production image built successfully: $PRODUCTION_TAG"
    } else {
        Write-Error "Failed to build production image"
        exit 1
    }
}

# Function to run the container
function Start-Container {
    param([string]$ImageTag)
    
    # Check if container is already running
    $runningContainer = docker ps -q -f name=$CONTAINER_NAME
    if ($runningContainer) {
        Write-Warning "Container $CONTAINER_NAME is already running. Stopping it first..."
        docker stop $CONTAINER_NAME
        docker rm $CONTAINER_NAME
    }
    
    # Check if stopped container exists
    $existingContainer = docker ps -aq -f name=$CONTAINER_NAME
    if ($existingContainer) {
        Write-Status "Removing existing container $CONTAINER_NAME..."
        docker rm $CONTAINER_NAME
    }
    
    Write-Status "Starting container with image: $ImageTag"
    
    $currentPath = (Get-Location).Path
    
    docker run -d `
        --name $CONTAINER_NAME `
        -p 8000:8000 `
        --env-file .env `
        -v "${currentPath}/data:/app/data" `
        -v "${currentPath}/logs:/app/logs" `
        -v "${currentPath}/cache:/app/cache" `
        $ImageTag
    
    if ($LASTEXITCODE -eq 0) {
        Write-Success "Container $CONTAINER_NAME started successfully!"
        Write-Status "Application is available at: http://localhost:8000"
        Write-Status "API documentation: http://localhost:8000/docs"
    } else {
        Write-Error "Failed to start container"
        exit 1
    }
}

# Function to show logs
function Show-Logs {
    Write-Status "Showing logs for container $CONTAINER_NAME..."
    docker logs -f $CONTAINER_NAME
}

# Function to stop container
function Stop-Container {
    $runningContainer = docker ps -q -f name=$CONTAINER_NAME
    if ($runningContainer) {
        Write-Status "Stopping container $CONTAINER_NAME..."
        docker stop $CONTAINER_NAME
        Write-Success "Container stopped successfully!"
    } else {
        Write-Warning "Container $CONTAINER_NAME is not running."
    }
}

# Function to clean up
function Remove-Everything {
    Write-Status "Cleaning up Docker containers and images..."
    
    # Stop and remove container
    $existingContainer = docker ps -aq -f name=$CONTAINER_NAME
    if ($existingContainer) {
        docker stop $CONTAINER_NAME 2>$null
        docker rm $CONTAINER_NAME
        Write-Success "Container $CONTAINER_NAME removed"
    }
    
    # Remove images
    docker rmi $DOCKER_TAG 2>$null
    docker rmi $PRODUCTION_TAG 2>$null
    
    # Prune dangling images
    docker image prune -f
    
    Write-Success "Cleanup completed!"
}

# Function to run with docker-compose
function Start-Compose {
    if (-not (Test-EnvFile)) {
        return
    }
    
    Write-Status "Starting services with docker-compose..."
    docker-compose up -d
    if ($LASTEXITCODE -eq 0) {
        Write-Success "Services started successfully!"
        Write-Status "Application is available at: http://localhost:8000"
    } else {
        Write-Error "Failed to start services with docker-compose"
        exit 1
    }
}

# Function to stop docker-compose services
function Stop-Compose {
    Write-Status "Stopping docker-compose services..."
    docker-compose down
    Write-Success "Services stopped successfully!"
}

# Function to show help
function Show-Help {
    Write-Host ""
    Write-Host "CollegeBuddy Docker Management Script for PowerShell" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Usage: .\docker.ps1 [COMMAND]" -ForegroundColor White
    Write-Host ""
    Write-Host "Commands:" -ForegroundColor Yellow
    Write-Host "  build-dev     Build development Docker image"
    Write-Host "  build-prod    Build production Docker image"
    Write-Host "  run           Run development container"
    Write-Host "  run-prod      Run production container"
    Write-Host "  logs          Show container logs"
    Write-Host "  stop          Stop running container"
    Write-Host "  cleanup       Clean up containers and images"
    Write-Host "  compose-up    Start services with docker-compose"
    Write-Host "  compose-down  Stop docker-compose services"
    Write-Host "  help          Show this help message"
    Write-Host ""
    Write-Host "Examples:" -ForegroundColor Green
    Write-Host "  .\docker.ps1 build-dev; .\docker.ps1 run    # Build and run development version"
    Write-Host "  .\docker.ps1 compose-up                     # Use docker-compose for easier management"
    Write-Host ""
}

# Main script logic
switch ($Command.ToLower()) {
    "build-dev" {
        Build-Dev
    }
    "build-prod" {
        Build-Prod
    }
    "run" {
        if (Test-EnvFile) {
            Start-Container $DOCKER_TAG
        }
    }
    "run-prod" {
        if (Test-EnvFile) {
            Start-Container $PRODUCTION_TAG
        }
    }
    "logs" {
        Show-Logs
    }
    "stop" {
        Stop-Container
    }
    "cleanup" {
        Remove-Everything
    }
    "compose-up" {
        Start-Compose
    }
    "compose-down" {
        Stop-Compose
    }
    default {
        Show-Help
    }
}
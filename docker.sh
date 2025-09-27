#!/bin/bash

# CollegeBuddy Docker Build and Run Script

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Default values
DOCKER_TAG="collegebuddy:latest"
PRODUCTION_TAG="collegebuddy:production"
CONTAINER_NAME="collegebuddy-app"

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# Function to check if .env file exists
check_env_file() {
    if [ ! -f ".env" ]; then
        print_warning ".env file not found. Creating from .env.example..."
        if [ -f ".env.example" ]; then
            cp .env.example .env
            print_warning "Please edit .env file and add your GROQ_API_KEY"
            return 1
        else
            print_error "Neither .env nor .env.example found!"
            return 1
        fi
    fi
    return 0
}

# Function to build the development image
build_dev() {
    print_status "Building development Docker image..."
    docker build -t $DOCKER_TAG .
    print_success "Development image built successfully: $DOCKER_TAG"
}

# Function to build the production image
build_prod() {
    print_status "Building production Docker image..."
    docker build -f Dockerfile.production -t $PRODUCTION_TAG .
    print_success "Production image built successfully: $PRODUCTION_TAG"
}

# Function to run the container
run_container() {
    local image_tag=$1
    
    # Check if container is already running
    if docker ps -q -f name=$CONTAINER_NAME | grep -q .; then
        print_warning "Container $CONTAINER_NAME is already running. Stopping it first..."
        docker stop $CONTAINER_NAME
        docker rm $CONTAINER_NAME
    fi
    
    # Check if stopped container exists
    if docker ps -aq -f name=$CONTAINER_NAME | grep -q .; then
        print_status "Removing existing container $CONTAINER_NAME..."
        docker rm $CONTAINER_NAME
    fi
    
    print_status "Starting container with image: $image_tag"
    
    docker run -d \
        --name $CONTAINER_NAME \
        -p 8000:8000 \
        --env-file .env \
        -v "$(pwd)/data:/app/data" \
        -v "$(pwd)/logs:/app/logs" \
        -v "$(pwd)/cache:/app/cache" \
        $image_tag
    
    print_success "Container $CONTAINER_NAME started successfully!"
    print_status "Application is available at: http://localhost:8000"
    print_status "API documentation: http://localhost:8000/docs"
}

# Function to show logs
show_logs() {
    print_status "Showing logs for container $CONTAINER_NAME..."
    docker logs -f $CONTAINER_NAME
}

# Function to stop container
stop_container() {
    if docker ps -q -f name=$CONTAINER_NAME | grep -q .; then
        print_status "Stopping container $CONTAINER_NAME..."
        docker stop $CONTAINER_NAME
        print_success "Container stopped successfully!"
    else
        print_warning "Container $CONTAINER_NAME is not running."
    fi
}

# Function to clean up
cleanup() {
    print_status "Cleaning up Docker containers and images..."
    
    # Stop and remove container
    if docker ps -aq -f name=$CONTAINER_NAME | grep -q .; then
        docker stop $CONTAINER_NAME 2>/dev/null || true
        docker rm $CONTAINER_NAME
        print_success "Container $CONTAINER_NAME removed"
    fi
    
    # Remove images
    docker rmi $DOCKER_TAG 2>/dev/null || true
    docker rmi $PRODUCTION_TAG 2>/dev/null || true
    
    # Prune dangling images
    docker image prune -f
    
    print_success "Cleanup completed!"
}

# Function to run with docker-compose
run_compose() {
    check_env_file || return 1
    
    print_status "Starting services with docker-compose..."
    docker-compose up -d
    print_success "Services started successfully!"
    print_status "Application is available at: http://localhost:8000"
}

# Function to stop docker-compose services
stop_compose() {
    print_status "Stopping docker-compose services..."
    docker-compose down
    print_success "Services stopped successfully!"
}

# Function to show help
show_help() {
    echo "CollegeBuddy Docker Management Script"
    echo ""
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  build-dev     Build development Docker image"
    echo "  build-prod    Build production Docker image"
    echo "  run           Run development container"
    echo "  run-prod      Run production container"
    echo "  logs          Show container logs"
    echo "  stop          Stop running container"
    echo "  cleanup       Clean up containers and images"
    echo "  compose-up    Start services with docker-compose"
    echo "  compose-down  Stop docker-compose services"
    echo "  help          Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 build-dev && $0 run    # Build and run development version"
    echo "  $0 compose-up             # Use docker-compose for easier management"
}

# Main script logic
case "${1:-help}" in
    "build-dev")
        build_dev
        ;;
    "build-prod")
        build_prod
        ;;
    "run")
        check_env_file || exit 1
        run_container $DOCKER_TAG
        ;;
    "run-prod")
        check_env_file || exit 1
        run_container $PRODUCTION_TAG
        ;;
    "logs")
        show_logs
        ;;
    "stop")
        stop_container
        ;;
    "cleanup")
        cleanup
        ;;
    "compose-up")
        run_compose
        ;;
    "compose-down")
        stop_compose
        ;;
    "help"|*)
        show_help
        ;;
esac
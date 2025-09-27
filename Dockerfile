# Use Python 3.12 slim image as base
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:$PATH"

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash app && \
    chown -R app:app /app
USER app

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV UV_CACHE_DIR=/app/.uv-cache

# Copy dependency files first (for better Docker layer caching)
COPY --chown=app:app pyproject.toml uv.lock* ./

# Install uv for the app user and sync dependencies
RUN curl -LsSf https://astral.sh/uv/install.sh | sh && \
    /home/app/.local/bin/uv sync --frozen

# Copy the entire project
COPY --chown=app:app . .

# Create necessary directories with proper permissions
RUN mkdir -p logs data/docs data/index cache .uv-cache && \
    chmod 755 logs data data/docs data/index cache .uv-cache

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Default command using uv run
CMD ["/home/app/.local/bin/uv", "run", "server.py"]
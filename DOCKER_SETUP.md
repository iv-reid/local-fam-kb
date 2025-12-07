# Desert Reids Knowledge Base - Docker Setup

## Overview
This document explains how to run the Desert Reids Knowledge Base using Docker containers.

## Services
The application consists of four services with proper dependencies:

### 1. Ollama Service
- **Container**: `desert-reids-ollama`
- **Port**: `11434` (host) → `11434` (container)
- **Purpose**: Local LLM service for embeddings and text generation
- **Model**: llama3 (automatically downloaded on first run)
- **Health Check**: Monitors API availability

### 2. Ollama Initialization
- **Container**: `desert-reids-ollama-init`
- **Purpose**: Ensures llama3 model is downloaded and ready
- **Dependencies**: Waits for Ollama service to be healthy
- **Restart Policy**: No (runs once)

### 3. Documentation Service (MkDocs)
- **Container**: `desert-reids-docs`
- **Port**: `3003` (host) → `8000` (container)
- **URL**: http://localhost:3003
- **LAN URL**: http://192.168.1.122:3003
- **Purpose**: Serves the family knowledge base documentation with desert theme
- **Dependencies**: Waits for Ollama service to be healthy
- **Health Check**: Monitors web server availability

### 4. RAG Application (Streamlit)
- **Container**: `desert-reids-rag`
- **Port**: `3004` (host) → `8501` (container)
- **URL**: http://localhost:3004
- **LAN URL**: http://192.168.1.122:3004
- **Purpose**: Interactive chat interface for querying the knowledge base
- **Dependencies**: Waits for Ollama service to be healthy
- **Environment**: `OLLAMA_BASE_URL=http://ollama:11434`
- **Health Check**: Monitors Streamlit server availability

## Prerequisites
- Docker Desktop installed and running
- Git repository cloned to local machine

## Quick Start

### 1. Start Services
```bash
docker-compose up -d --build
```

**Note**: On first run, this will:
1. Start Ollama service and wait for it to be healthy
2. Download the llama3 model (this may take several minutes)
3. Start the documentation and RAG services
4. All services will restart automatically if they fail

### 2. Monitor Startup
```bash
# Watch all services
docker-compose logs -f

# Watch specific service
docker-compose logs -f ollama
docker-compose logs -f rag
```

### 3. Access Services
- **Documentation**: Open http://localhost:3003 in your browser
- **RAG Chat**: Open http://localhost:3004 in your browser
- **Ollama API**: Available at http://localhost:11434

### 4. Stop Services
```bash
docker-compose down
```

### 5. Clean Restart (if needed)
```bash
docker-compose down -v  # Removes volumes (will re-download models)
docker-compose up -d --build
```

## Port Configuration
The services use the following ports to avoid conflicts with other Docker applications:

- **Port 3003**: Documentation service (MkDocs)
- **Port 3004**: RAG application (Streamlit)

**Note**: Ports 3000, 3001, and 3002 are used by other Docker applications on this system.

## Features

### Documentation Service
- Desert-themed styling with "Desert Reids" branding
- Organized navigation structure:
  - Emergency Information
  - General Knowledge
  - Learning Resources (including Boom's Money Adventure curriculum)
  - Things to Remember
- Custom CSS styling for desert theme
- Material Design theme with desert color palette

### RAG Application
- Interactive chat interface
- Desert-themed UI with custom styling
- Integration with Ollama for local LLM processing
- Knowledge base querying capabilities

## Troubleshooting

### Port Conflicts
If you encounter port conflicts:
1. Check what's using the ports: `netstat -ano | findstr ":3003\|:3004"`
2. Stop conflicting services or change ports in `docker-compose.yml`

### Services Not Accessible
If services aren't accessible:
1. Check container status: `docker-compose ps`
2. Check container logs: `docker logs desert-reids-docs` or `docker logs desert-reids-rag`
3. Verify Docker Desktop is running
4. Check Windows Firewall settings

### Container Issues
If containers fail to start:
1. Rebuild containers: `docker-compose up -d --build`
2. Check for port conflicts with other Docker applications
3. Ensure Docker Desktop has sufficient resources allocated

## Development

### Making Changes
- Documentation changes in `docs/` folder are automatically reflected
- Styling changes in `stylesheets/desert-theme.css` require container restart
- Configuration changes in `mkdocs.yml` require container restart

### Restarting Services
```bash
docker-compose restart
```

### Viewing Logs
```bash
# All services
docker-compose logs

# Specific service
docker logs desert-reids-docs
docker logs desert-reids-rag
```

## Network Access
The services are configured to be accessible from:
- **Localhost**: http://localhost:3003 and http://localhost:3004
- **LAN**: http://192.168.1.122:3003 and http://192.168.1.122:3004

## File Structure
```
fam-kb/
├── docker-compose.yml          # Docker services configuration
├── Dockerfile                  # Container build instructions
├── .dockerignore              # Files to exclude from Docker build
├── docs/                      # Documentation source files
│   ├── emergency/             # Emergency information
│   ├── general/               # General knowledge
│   ├── learn/                 # Learning resources
│   └── remember/              # Things to remember
├── stylesheets/               # Custom CSS styling
│   └── desert-theme.css       # Desert theme styles
├── rag_app.py                 # Streamlit RAG application
├── mkdocs.yml                 # MkDocs configuration
└── requirements.txt           # Python dependencies
```

## Support
For issues or questions about the Docker setup, check the container logs and ensure all prerequisites are met.

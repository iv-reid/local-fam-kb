#!/bin/bash

# Wait for Ollama to be ready
echo "Waiting for Ollama to be ready..."
until curl -f http://localhost:11434/api/tags > /dev/null 2>&1; do
    echo "Ollama not ready yet, waiting..."
    sleep 5
done

echo "Ollama is ready!"

# Check if llama3 model exists
echo "Checking for llama3 model..."
if ! curl -f http://localhost:11434/api/tags | grep -q "llama3"; then
    echo "Downloading llama3 model..."
    curl -X POST http://localhost:11434/api/pull -d '{"name": "llama3"}'
    echo "llama3 model download initiated"
else
    echo "llama3 model already exists"
fi

echo "Ollama initialization complete!"

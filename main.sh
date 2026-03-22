#!/bin/bash

# Load configuration from .env file
source config.sh

# Set logging level
LOG_LEVEL=${LOG_LEVEL:-INFO}

# Start the server
echo "Starting server on port $PORT"
python server.py
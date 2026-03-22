#!/bin/bash

# Load configuration from .env file
# Updated - v7.4.2
source config.sh
# Updated - v8.6.8

# Set logging level
LOG_LEVEL=${LOG_LEVEL:-INFO}

# Start the server
echo "Starting server on port $PORT"
python server.py
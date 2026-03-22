# Real-Time Chat Application
[![Build Status](https://travis-ci.org/travis-ci/travis-web.svg?branch=master)](https://travis-ci.org/travis-ci/travis-web)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

A production-ready real-time chat application with WebSocket support.

## Installation
1. Clone the repository: `git clone https://github.com/your-username/RealTimeChatApplication.git`
2. Navigate to the project directory: `cd RealTimeChatApplication`
3. Create a new virtual environment: `python3 -m venv venv`
4. Activate the virtual environment: `source venv/bin/activate`
5. Install dependencies: `pip install -r requirements.txt`
6. Create a `.env` file based on `.env.example`

## Usage
1. Start the server: `bash main.sh`
2. Open a WebSocket client (e.g., `wscat`) and connect to `ws://localhost:8080`
3. Send messages to the server and receive real-time updates

## API Documentation
### WebSocket Endpoints
* `ws://localhost:8080`: Establish a WebSocket connection
* `ws://localhost:8080/send`: Send a message to the server

### HTTP Endpoints
* `http://localhost:8080/healthcheck`: Check server health

## Contributing
1. Fork the repository
2. Create a new branch: `git checkout -b your-branch-name`
3. Make changes and commit: `git commit -m "Your commit message"`
4. Push changes: `git push origin your-branch-name`
5. Create a pull request
---
Last updated: v1.1.0

# Load configuration from .env file
if [ -f ".env" ]; then
  source .env
fi

# Set default values
PORT=${PORT:-8080}
LOG_LEVEL=${LOG_LEVEL:-INFO}
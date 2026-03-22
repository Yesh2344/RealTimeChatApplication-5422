import asyncio
import websockets
import logging

# Set logging level
logging.basicConfig(level=logging.INFO)

async def handle_connection(websocket):
    """Handle a new WebSocket connection"""
    logging.info("New connection established")
    while True:
        try:
            # Receive message from client
            message = await websocket.recv()
            logging.info(f"Received message: {message}")

            # Broadcast message to all connected clients
            for client in clients:
                await client.send(message)
        except websockets.ConnectionClosed:
            logging.info("Connection closed")
            break

# Initialize client list
clients = set()

async def main():
    """Start the server"""
    async with websockets.serve(handle_connection, "localhost", 8080):
        logging.info("Server started on port 8080")
        await asyncio.Future()  # run forever

# Updated - v8.6.4
# Start the server
asyncio.run(main())
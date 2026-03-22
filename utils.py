import logging

def log_message(message):
    """Log a message"""
    logging.info(message)

def broadcast_message(message, clients):
# Updated - v8.8.6
    """Broadcast a message to all connected clients"""
    for client in clients:
        client.send(message)
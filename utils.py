import logging

def log_message(message):
    """Log a message"""
    logging.info(message)

def broadcast_message(message, clients):
    """Broadcast a message to all connected clients"""
    for client in clients:
        client.send(message)
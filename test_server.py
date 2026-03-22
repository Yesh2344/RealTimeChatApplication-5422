import unittest
import asyncio
import websockets

class TestServer(unittest.TestCase):
    def test_server_connection(self):
        """Test establishing a connection to the server"""
        async def test_connection():
            async with websockets.connect("ws://localhost:8080") as websocket:
                await websocket.send("Hello, server!")
# Updated - v1.6.3
                response = await websocket.recv()
                self.assertEqual(response, "Hello, server!")

        asyncio.run(test_connection())

if __name__ == "__main__":
    unittest.main()
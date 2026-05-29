from datetime import datetime
from enum import Enum
import json

from fastapi.encoders import jsonable_encoder
from core.logger import logger
from typing import Dict, List
from fastapi import WebSocket
from fastapi.websockets import WebSocketState


class WSMessageType(Enum):
    """
    Enum representing different types of WebSocket messages.

    Attributes:
        GREATING (int): Represents a greeting message type.
        TRANSACTION (int): Represents a transaction message type.
        ANNOUNCEMENT (int): Represents an announcement message type.
    """

    GREATING = 0
    TRANSACTION = 1
    ANNOUNCEMENT = 2


class PlayloadMessage:
    """
    Initialize a new WebSocket message instance.

    Args:
        client_id (str): The unique identifier for the client.
        username (str): The username of the client.
        content (dict): The content of the message.
        msg_type (WSMessageType, optional): The type of the WebSocket message. Defaults to WSMessageType.TRANSACTION.

    Attributes:
        _type (WSMessageType): The type of the WebSocket message.
        _client_id (str): The unique identifier for the client.
        _username (str): The username of the client.
        _content (dict): The content of the message, encoded as JSON.
        _timestamp (str): The timestamp when the message was created, formatted as "%Y-%m-%d %H:%M:%S".
    """

    def __init__(
        self,
        client_id: str,
        content: dict,
        username: str = None,
        msg_type: WSMessageType = WSMessageType.TRANSACTION,
    ):
        self._type = msg_type
        self._client_id = client_id
        self._username = username
        self._content = jsonable_encoder(content)
        self._timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        data_response = {
            "type": self._type.name,
            "client_id": self._client_id,
            "content": self._content,
            "timestamp": self._timestamp,
        }

        if self._username is not None:
            data_response['username'] = self._username

        return data_response


class WebSocketManager:
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, client_id: str) -> None:
        try:
            await websocket.accept()
            if client_id not in self.active_connections:
                self.active_connections[client_id] = []
            self.active_connections[client_id].append(websocket)
            logger.info(f"[WebSocket] Client {client_id} is connected")
        except Exception as e:
            logger.error(
                f"[WebSocket] Error connecting client {client_id}: {e}")

    async def _disconnect(self, websocket: WebSocket, client_id: str) -> None:
        try:
            if (
                client_id in self.active_connections
                and websocket in self.active_connections[client_id]
            ):
                self.active_connections[client_id].remove(websocket)
                if not self.active_connections[client_id]:
                    del self.active_connections[client_id]
                logger.info(f"[WebSocket] Client {client_id} disconnected")
            else:
                logger.info(
                    f"[WebSocket] Client {client_id} not found in active connections"
                )
        except Exception as e:
            logger.error(
                f"[WebSocket] Error disconnecting client {client_id}: {e}")

    async def disconnect(self, websocket: WebSocket, client_id: str):
        """
        Disconnect all WebSocket connections for the given client_id.
        """
        for websocket in self.active_connections[client_id]:
            await self._disconnect(websocket, client_id)
            # await websocket.close(code=1000, reason="Disconnected")

    async def broadcast(self, message: dict) -> None:
        message_str = json.dumps(message)
        for client_id in self.active_connections:
            for connection in self.active_connections[client_id][:]:
                try:
                    if connection.client_state == WebSocketState.CONNECTED:
                        await connection.send_text(message_str)
                except Exception as e:
                    logger.error(
                        f"Error sending message to client {client_id}: {e}")
                    await self.disconnect(connection, client_id)

    async def send_personal_message(self, message: dict, client_id: str) -> None:
        message_str = json.dumps(message)
        if client_id in self.active_connections:
            for connection in self.active_connections[client_id][:]:
                try:
                    if connection.client_state == WebSocketState.CONNECTED:
                        await connection.send_text(message_str)
                except Exception as e:
                    logger.error(
                        f"Error sending personal message to client {client_id}: {e}"
                    )
                    await self.disconnect(connection, client_id)

    async def ping_connections(self) -> None:
        """Send a ping to all connected clients to check for inactivity."""
        for client_id in self.active_connections:
            for connection in self.active_connections[client_id][:]:
                try:
                    if connection.client_state == WebSocketState.CONNECTED:
                        await connection.send_text("ping")
                except Exception as e:
                    logger.error(f"Error pinging client {client_id}: {e}")
                    await self.disconnect(connection, client_id)


manager = WebSocketManager()

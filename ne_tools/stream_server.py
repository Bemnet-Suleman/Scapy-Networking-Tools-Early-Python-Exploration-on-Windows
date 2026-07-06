"""Simple TCP stream server for command and file transfer demos."""

import os
import socket
import struct
import threading
from typing import Optional


class StreamServer:
    def __init__(self, host: str = "0.0.0.0", port: int = 5050, backlog: int = 1):
        self.host = host
        self.port = port
        self.backlog = backlog
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server.bind((self.host, self.port))
        self.server.listen(self.backlog)

    def start(self) -> None:
        print(f"Stream server listening on {self.host}:{self.port}")
        try:
            while True:
                client, address = self.server.accept()
                thread = threading.Thread(target=self.handle_client, args=(client, address), daemon=True)
                thread.start()
        except KeyboardInterrupt:
            print("Server stopped by user")
        finally:
            self.server.close()

    def handle_client(self, client: socket.socket, address: tuple) -> None:
        print(f"[connected] {address}")
        try:
            while True:
                data = client.recv(1024)
                if not data:
                    break
                text = data.decode(errors="ignore").strip()
                if text.lower() == "close":
                    client.sendall(b"Closing connection\n")
                    break
                if text.startswith("get "):
                    path = text[4:].strip()
                    self.send_file(client, path)
                else:
                    response = f"Received: {text}\n"
                    client.sendall(response.encode())
        except ConnectionResetError:
            print(f"[disconnected] {address} closed the connection")
        finally:
            client.close()
            print(f"[closed] {address}")

    def send_file(self, client: socket.socket, path: str) -> None:
        if not os.path.isfile(path):
            client.sendall(f"File not found: {path}\n".encode())
            return
        with open(path, "rb") as source:
            payload = source.read()
        packet = struct.pack("Q", len(payload)) + payload
        client.sendall(packet)
        print(f"Sent file {path} ({len(payload)} bytes)")

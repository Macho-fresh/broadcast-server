import socket
import threading

HOST, PORT = '127.0.0.1', 3000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))


def receive_messages():
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break
            print("\n" + data.decode('utf-8'))
        except:
            break


# Start receiver thread
threading.Thread(target=receive_messages, daemon=True).start()


# Main thread handles sending
while True:
    message = input('Enter message to send: ')
    client_socket.sendall(message.encode('utf-8'))

import socket
import threading

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST, PORT = '127.0.0.1', 3000

server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f'Listening on port {PORT}...')

client_sockets = []

def threadfunction(client_socket, client_address):

    while True:
   
        

        if client_socket:
            client_sockets.append(client_socket)
        
        print(f'{client_address} connected')
        # threadfunction()

        client_data = client_socket.recv(1024)

        decoded_data = client_data.decode('utf-8')
        print(decoded_data)
        

        # body = f'{decoded_data}'
        http_response = f"""\
        HTTP/1.1 200 OK

        broadcast: {decoded_data}

        """.encode()


        # client_socket.sendall(http_response)

        
        for client in client_sockets:
            client.sendall(http_response)

while True:       
    client_socket, client_address = server_socket.accept()     
    t1 = threading.Thread(target=threadfunction, args=[client_socket, client_address])
    t1.start()


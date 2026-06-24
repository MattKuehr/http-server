import socket

hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)
# print(hostname)
# print(ip)

server_socket = socket.socket(
    family=socket.AF_INET,
    type=socket.SOCK_STREAM
)

server_socket.bind(("0.0.0.0", 8080))
server_socket.listen(5)

while True:
    client_socket, client_address = server_socket.accept()
    data = client_socket.recv(1024)
    print(data)
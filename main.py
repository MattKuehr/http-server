import socket
from pprint import pprint
from http_utils import HTTP_Request_Line, HTTP_Headers, split_on_crlf

hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)

server_socket = socket.socket(
    family=socket.AF_INET,
    type=socket.SOCK_STREAM
)

server_socket.bind(("0.0.0.0", 8080))
server_socket.listen(5)

while True:
    client_socket, client_address = server_socket.accept()
    data = client_socket.recv(1024)
    request_and_headers, body = split_on_crlf(data, double=True)
    request_and_headers = split_on_crlf(request_and_headers)

    request_line = HTTP_Request_Line(request_and_headers[0])
    headers = HTTP_Headers(request_and_headers[1:])
    print(request_line.method)
    print(request_line.line_bytes)
    pprint(headers.http_headers, sort_dicts=False)

    client_socket.send(b"Hello back from the server!")

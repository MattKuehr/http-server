from typing import List
from enum import Enum
import re

class HTTP_Requests(Enum):
    GET = "GET"
    HEAD = "HEAD"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"
    CONNECT = "CONNECT"
    OPTIONS = "OPTIONS"
    TRACE = "TRACE"
    PATCH = "PATCH"

class HTTP_Request_Line():
    def __init__(self, line_bytes: bytes) -> None:
        self.method = _identify_request_type(line_bytes)
        self.line_bytes = line_bytes

class HTTP_Headers():
    def __init__(self, header_bytes: List[bytes]):
        self.http_headers = {}
        for line_bytes in header_bytes:
            line_str = line_bytes.decode("utf-8")
            key, value = line_str.split(":", maxsplit=1)
            self.http_headers.update({key: value})

def _identify_request_type(request_bytes: bytes) -> HTTP_Requests:
    method_str = request_bytes[:request_bytes.find(b" ")].decode("utf-8")
    try:
        method = HTTP_Requests(method_str)
        return method
    except ValueError as e: 
        print(e)

def split_on_crlf(http_bytes: bytes, double: bool = False) -> List[bytes]:
    if double:
        return re.split(b"\r\n\r\n", http_bytes)
    else:
        return re.split(b"\r\n", http_bytes)

import socket
s = socket.socket()
s.connect(("localhost", 2222))
print(s.recv(1024))
s.close()
import socket
s = socket.socket()
try:
    s.bind(('', 3000))
    print('port 3000 free')
except:
    print('port 3000 in use')
s.close()
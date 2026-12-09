import socket
serverName="127.0.0.1"
serverPort=12530
serverSocket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
serverSocket.bind((serverName,serverPort))
print("The Server is ready to receive")
while True:
    filename,ClientAddress=serverSocket.recvfrom(2048) 
    filename=filename.decode()
    try:
        with open(filename,"r") as file:
            filecontents=file.read(2048)
        serverSocket.sendto(filecontents.encode(),ClientAddress) 
        print("Sent contents of: ",filename)
    except FileNotFoundError:
        serverSocket.sendto("File not Found".encode(),ClientAddress)

serverSocket.close()
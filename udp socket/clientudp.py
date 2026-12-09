import socket
serverName="127.0.0.1"
serverPort=12530
clientsocket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
filename=input("Enter file name:") 

clientsocket.sendto(filename.encode(),(serverName,serverPort))

filecontents,ServerAddress=clientsocket.recvfrom(2048) 
print("From Server:",filecontents.decode()) 
clientsocket.close()
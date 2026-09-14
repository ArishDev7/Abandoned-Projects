import socket
import threading
import os
from colorama import Fore,Style
print(Fore.RED+"""               ▄   ▄
               █▀█▀█       
               █▄█▄█
                ███  ▄▄
                ████▐█ █
Simple tcp chat ████   █   
                ▀▀▀▀▀▀▀  
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
"""+Style.RESET_ALL)
host = input(Fore.GREEN+"Insert server host ip (ur machine ip) > "+Style.RESET_ALL)
port = input(Fore.GREEN+"Insert the server Port(9099/5555 etc) > "+Style.RESET_ALL)
port = int(port)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host,port))
server.listen()

clients = []
nicknames = []

def broadcast(message):
    for client in clients:
        client.send(message)

def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)

            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast(f'{nickname} left the chat!'.encode('ascii'))
            nicknames.remove(nickname)  
            break

def receive():
    while True:
        client, address = server.accept()
        print('Connected to ' + str(address))

        client.send('nick'.encode('ascii'))
        nickname = client.recv(1024).decode('ascii')
        nicknames.append(nickname)  
        clients.append(client) 

        print('user nick name : ' + nickname)
        broadcast('{nickname} Joined the chat!'.encode("ascii"))
        client.send('connected!'.encode('ascii'))

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()
print('Server is listening...')
receive()



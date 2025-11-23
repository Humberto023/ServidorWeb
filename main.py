from socket import *
import sys

# Cria um socket TCP (orientado à conexão)
serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(('', 3000))
serverSocket.listen(1)

while True:  # Loop para aguardar e processar as requisições 
    print("Aguardando a conexão...")
    connectionSocket, addr = serverSocket.accept()

    try:
        # Recebe a mensagem do cliente
        message = connectionSocket.recv(1024).decode()

        filename = message.split()[1]
        
        # Abre e lê o arquivo (with fecha automaticamente)
        with open(filename[1:]) as f:
            outputdata = f.read()
        
        # Cabeçalho HTTP: Indica o sucesso e tipo do conteúdo
        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n".encode())
        connectionSocket.send("\r\n".encode())
        
        # Envia o conteúdo do arquivo de uma vez (mais eficiente)
        connectionSocket.send(outputdata.encode())
        connectionSocket.send("\r\n".encode())

        connectionSocket.close()

    except IOError:
        # Se o arquivo não existir, envia erro 404
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n".encode())
        connectionSocket.send("\r\n".encode())
        connectionSocket.send("<html><head></head><body><h1>404 Not Found</h1></body></html>\r\n".encode())

        connectionSocket.close()

# Código nunca executado devido ao loop infinito
serverSocket.close()
sys.exit()
# webserver.py
from socket import *
import sys  # Necessário para encerrar o programa

# Cria o socket TCP (orientado à conexão)
serverSocket = socket(AF_INET, SOCK_STREAM)

# Prepara o socket do servidor
serverPort = 6789                 # porta que vamos usar (pode alterar se necessário)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)            # backlog 1 é suficiente para este exercício

print(f"Server listening on port {serverPort}...")

while True:
    # Estabelece a conexão
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()

    try:
        # Recebe a mensagem do cliente (requisição HTTP)
        message = connectionSocket.recv(1024).decode()
        print("Request received:")
        print(message)

        filename = message.split()[1]
        f = open(filename[1:], 'r')          # abre o arquivo pedido (remove a barra inicial)
        outputdata = f.read()
        f.close()

        # Envia a linha de status do cabeçalho HTTP
        header = "HTTP/1.1 200 OK\r\n"
        header += "Content-Type: text/html; charset=UTF-8\r\n"
        header += f"Content-Length: {len(outputdata.encode())}\r\n"
        header += "\r\n"
        connectionSocket.send(header.encode())

        # Envia o conteúdo do arquivo ao cliente
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())

        # Fecha a conexão com o cliente
        connectionSocket.close()

    except IOError:
        # Envia mensagem de erro 404 se o arquivo não for encontrado
        error_header = "HTTP/1.1 404 Not Found\r\n"
        error_header += "Content-Type: text/html; charset=UTF-8\r\n"
        body = "<html><body><h1>404 Not Found</h1></body></html>\r\n"
        error_header += f"Content-Length: {len(body.encode())}\r\n"
        error_header += "\r\n"
        connectionSocket.send(error_header.encode())
        connectionSocket.send(body.encode())

        # Fecha o socket do cliente
        connectionSocket.close()

serverSocket.close()
sys.exit()  # Encerra o programa
 
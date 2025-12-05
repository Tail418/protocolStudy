import socket
import sys
import threading

HOST = '127.0.0.1'
PORT = 5001
BUFF_SIZE = 1024
ADDR = (HOST, PORT)
SEP =':' #구분자

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    serverSocket.connect(ADDR)
    print('연결 완료')
except Exception as e:
    print('%s:%s' %ADDR)
    sys.exit()

serverSocket.sendall(bytes('안녕하세요, 서버','utf-8'))
print('전송 완료')

data = serverSocket.recv(BUFF_SIZE)
print('받은 데이터:', data.decode('utf-8'))

#only recieve
def listen_from_server():
    while True:
        msg = serverSocket.recv(BUFF_SIZE).decode()
        print("msg from server: ", msg)

t = threading.Thread(target=listen_from_server)
t.demon = True
t.start()

#send
#ID등록

myID = input("아이디를 입력하세요: ")
to_MSG = "ID"+SEP+myID+SEP #서버로 보내는 메세지
serverSocket.send(to_MSG.encode())


while True:

    msg = input()
    tokens = msg.split(SEP)
    code = tokens[0]
    if code.upper() == 'Q':
        to_Msg = "Quit"+SEP+myID+SEP
        serverSocket.send(to_Msg.encode())
    elif code.upper() == 'BR':
        to_MSG = "BR"+SEP+myID+SEP+tokens[1]+SEP #BR:myID:msg
        serverSocket.send(to_MSG.encode())
    elif code.upper() == 'TO':
        to_MSG = "TO"+SEP+myID+SEP+tokens[1]+SEP+tokens[2]+SEP #TO:myID:toID:msg
        serverSocket.send(to_MSG.encode())

    

    # sendData = input('입력 데이터: ')
    # to_MSG = f'GET /products/123?my_TD={myID}&&msg={sendData} HTTP/1.1'
    # serverSocket.send(to_MSG.encode())

    # serverSocket.sendall(bytes(sendData,'utf-8'))
    # print('전송 완료')
    # if sendData == 'exit':break
    #입력 끝 exit로

    # data = serverSocket.recv(BUFF_SIZE)
    # print('받은 데이터:', data.decode('utf-8'))

serverSocket.close()
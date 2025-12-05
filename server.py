import socket
from threading import Thread

HOST = '' # '127.0.0.1'
PORT = 5001 # 사용중이 아닌 포트
BUFF_SIZE = 1024
SEP = ':'
clientSockets = {} #ID,socket 값

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # IPv4, TCP socket
s.bind((HOST, PORT))
s.listen(5)
print('대기')

#메세지 처리 함수
def msg_proc(cs, data):
    global clientSockets
    m = data.decode()
    tokens = m.split(SEP)
    code = tokens[0]

    try:
        if (code.upper() == "ID"):
            print("reg_id:", m)
            clientSockets[tokens[1]] = cs
            cs.send("Success:Reg_ID".encode())
            return True
        elif code.upper() == "BR" :
            from_id = tokens[1]
            toMsg = tokens[2]
            print("broadcast data:", m)
            for socket in clientSockets.values():
                if from_id == socket:
                    cs.send('success:BR'.encode())
                else:
                    socket.send(m.encode())
        elif code.upper() == "TO":
            # 1 to 1
            from_id = tokens[1]
            toId = tokens[2]
            toMsg = tokens[3]
            print('1 to 1 msg:', m)
            toSocket = clientSockets.get(toId)
            toSocket.send(m.encode())
            cs.send('success:1to1'.encode())

        elif code.upper('QUIT'):
            from_id = tokens[1]
            clientSockets.pop(from_id)
            cs.close()
            print('disconnected', from_id)
            return False
        return True


    except Exception as e:
        print(f"error:{e}")


# clientSockets = set() # 연결한 클라이언트들의 소켓값

def client_comm(cs):
    while True: #데이터 송수신
        try:
            data = cs.recv(BUFF_SIZE)
            #상대방으로부터 데이터 받기
            #data: byte[BUFF_SIZE] 배열

        except Exception as e:
            #1.상대방이 일반적으로 프로그램 종료 / 비정상종료
            print("클라이언트와 연결종료")
            if cs in clientSockets: clientSockets.remove(cs)
            break
        else: #에러없으면 실행
            if (msg_proc(cs,data) == False):
                break

            # if not data:
            #     cs.close()
            #     if cs in clientSockets: clientSockets.remove(cs)
            #     break
            # msg = data.decode()
            # if msg == 'exit': # 상대방의 종료 요청
            #     cs.close()
            #     if cs in clientSockets: clientSockets.remove(cs)
            #     break

            # cs.sendall(data)
            # print('받은 데이터:', msg)
            # #broadcast
            # for Socket in clientSockets:
            #     Socket.send(msg.encode())

            

        data = clientSocket.recv(BUFF_SIZE)
        if not data:break
        clientSocket.sendall(data)
        print('받은 데이터:', data.decode('utf-8'))

while True:
    clientSocket, addr_info = s.accept()
    # client_Socket: 클라이언트와 통신할 소켓,
    # addr_info: 클라이언트 IP, port
    print('연결:', addr_info)
    # clientSockets.add(clientSocket) # 대신에 id 등록으로 바꿈
    
    t = Thread(target=client_comm, args=(clientSocket,))
    t.daemon = True
    t.start()


print('연결종료')
clientSocket.close()
s.close()
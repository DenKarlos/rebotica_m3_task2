import socket
import time
from datetime import datetime

def get_answer(question):
    now = datetime.now()
    if question == '1':
        return now.strftime('Время: %H:%M:%S')
    if question == '2':
        return now.strftime('Сегодня %d %B')
    if question == '3':
        return now.strftime('День недели: %A')
    if question == '4':
        dif_new_year = (datetime(year=now.year+1, month=1, day=1) - now).days
        correct_form = num_noun(dif_new_year, ('день', 'дня', 'дней'))
        return f'Новый год через {correct_form}'
    else:
        return 'Не могу ответить на этот вопрос'
    
def num_noun(num: int, nouns: tuple):
    if num % 10 > 4 or num % 10 == 0 or num // 10 % 10 == 1:
        return f'{num} {nouns[2]}'
    elif num % 10 > 1:
        return f'{num} {nouns[1]}'
    else:
        return f'{num} {nouns[0]}'
        
main_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
main_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
main_socket.bind(('localhost', 10000))
main_socket.setblocking(False)
main_socket.listen(5)

print('Сокет создался!')

answer_storage = {}
users = []
while True:
    try:
        new_socket, addr = main_socket.accept()
        print(f'Подключился: {addr}')
        new_socket.setblocking(False)
        users.append(new_socket)
    except BlockingIOError:
        pass
    
    for sock in users:
        try:
            data = sock.recv(1024).decode()
            print(f'Получил: {data}')
            answer_storage[sock] = get_answer(data)
        except Exception as ex:
            # print(ex)
            pass
       
    for sock in users:
        try:
            if answer_storage.get(sock):
                sock.send(answer_storage.get(sock).encode())
                del answer_storage[sock]
        except Exception as ex:
            users.remove(sock)
            sock.close()
            # print(ex)
            print('Сокет закрыт')
    time.sleep(1)
    
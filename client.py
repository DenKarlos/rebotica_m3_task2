import socket
from time import sleep

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
sock.connect(('localhost', 10000))

question_list = ['Сколько времени?',
                'Какое сегодня число?',
                'Какой сегодня день недели?',
                'Сколько дней осталось до Нового года?']

while True:
    print('Выбери номер вопроса, который хочешь задать?')
    for i, question in enumerate(question_list, 1):
        print(f'{i}. {question}')
    question = ''
    while question not in list('1234'):
        question = input('-> ')
    
    sock.send(question.encode())
    
    while True:
        data = sock.recv(1024).decode()
        if data:
            break
    print(f'\nЗаданный вопрос:\n{question_list[int(question)-1]}')    
    print(f"Ответ от сервера:\n{data}\n")
    sleep(1)

            

    

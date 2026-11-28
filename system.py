from lib.interface import *
from time import sleep

arquivo = 'tasks.json'

contId = 1

while True:
    resposta = menu()

    tasks = list()
    add = dict()

    if resposta == 1:

        add['id'] = f'{max}'
        add['description'] = str(input('tarefa: '))
        add['status'] = 'todo'

        tasks.append(add.copy())

        contId += 1

    elif resposta == 2:

    elif resposta == 3:

    elif resposta == 4:

    elif resposta == 5:
        break
    else:
        print('⚠️ \033[1;31mERRO: Digite uma opção válida.\033[m')
    sleep(2)
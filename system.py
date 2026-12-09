from lib.interface import menu, erro, linha
from lib.arquivos import carregar_tarefas, salvar_tarefas

tasks = carregar_tarefas()

next_id = 0

while True:

    escolha = menu()

    if escolha == 1:
        dados = dict()
        if len(tasks) == 0:
            next_id = 0
        else:
            for tarefa in tasks:            # O for percorre o arquivo JSON.
                if tarefa['id'] > next_id:
                    next_id = tarefa['id']  # Ao encontrar o maior ID registrado ele o guarda na variável next_id.
        dados["id"] = next_id + 1           # Com o maior ID registrado na variável next_id, aqui soma-se 1 a esse valor para registrá-lo como o próximo ID da nova tarefa.
        dados["description"] = str(input("Descrição da tarefa: "))
        dados["status"] = 'todo'
        tasks.append(dados) # Adiciona o dicionário dados na lista tasks.
        salvar_tarefas(tasks) # Salva a lista tasks no arquivo JSON.
        linha()
        print(f'Nova tarefa "{dados["description"]}" adicionada com sucesso!')

    if escolha == 2:
        if len(tasks) == 0: # Verifica se há tarefas no arquivo JSON.
            print()
            print('Ainda não há tarefas!')
        else:
            linha()
            print()
            for tarefa in tasks:
                print(f'Tarefa {tarefa["id"]}: {tarefa["description"]} - Status: {tarefa["status"]}.')
                print()

    if escolha == 3:

        max_id = 0

        if len(tasks) == 0: # Verifica se há tarefas no arquivo JSON, se não houver, interrompe e volta ao menu.
            print()
            print('Ainda não há tarefas!')


        else:
            linha()
            print()
            for tarefa in tasks: # O for percorre a lista tasks e mostra as tarefas.
                print(f'Tarefa {tarefa["id"]}: {tarefa["description"]} - Status: {tarefa["status"]}.')
                print()
                if tarefa['id'] > max_id: # Essa verificação é somente para tratamento de erros.
                    max_id = tarefa['id']  # Ao encontrar o maior ID registrado, ele é guardado na variável max_id.
            while True:
                try:
                    choice = int(input("ID da tarefa que deseja marcar como concluída: "))
                    if choice < 1 or choice > max_id:
                        erro()
                        continue
                    else:
                        for tarefa in tasks:
                            if tarefa['id'] == choice:

                                if tarefa['status'] == 'done':
                                    print('Essa tarefa já foi marcada como concluída!')
                                    print()
                                else:
                                    tarefa['status'] = 'done'
                                    salvar_tarefas(tasks)
                                    print('Status alterado com sucesso!')
                                    print()
                    break
                except ValueError:
                    erro()
                except KeyboardInterrupt:
                    print('Usuário preferiu não inserir os dados. Voltando ao menu.')
                    print()
                    break


    if escolha == 4:

        id_list = []

        if len(tasks) == 0:  # Verifica se há tarefas no arquivo JSON, se não houver, interrompe e volta ao menu.
            print()
            print('Ainda não há tarefas!')


        else:
            linha()
            print()

            for tarefa in tasks:  # O for percorre a lista tasks e mostra as tarefas.

                id_list.append(tarefa["id"])

                print(f'Tarefa {tarefa["id"]}: {tarefa["description"]} - Status: {tarefa["status"]}.')
                print()

            while True:
                try:
                    choice = int(input("ID da tarefa que deseja remover (após deletada, não é possível recuperar): "))

                    if choice not in id_list:
                        print('⚠️ \033[1;31mTarefa não encontrada.\033[m')
                        continue

                    else:
                        for tarefa in tasks:
                            if tarefa['id'] == choice:
                                tasks.remove(tarefa) # O remove() aqui funciona bem porque ele deleta o item completo comparado no for acima
                                salvar_tarefas(tasks)
                                print(f'A tarefa "{tarefa["description"]}" foi removida com sucesso!')
                                print()
                                break

                    break
                except ValueError:
                    erro()
                except KeyboardInterrupt:
                    print('Usuário preferiu não inserir os dados. Voltando ao menu.')
                    print()
                    break


    if escolha == 5:
        print('Programa finalizado com sucesso!')
        break


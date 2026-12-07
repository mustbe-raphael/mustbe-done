def linha():
    print('><><'*8)


def cabecalho(txt):
    linha()
    print(txt.center(32))
    linha()


def erro():
    print('⚠️ \033[1;31mERRO: Digite uma opção válida.\033[m')


def menu():
    cabecalho('Must be done')
    opt = ['Adicionar', 'Listar', 'Marcar como feita', 'Remover', 'Sair']
    for pos, v in enumerate(opt, start=1):
        print(f'{pos}. {v}')
    linha()
    while True:
        try:
            escolha = int(input("Opção: "))
            if escolha < 1 or escolha > len(opt):
                erro()
                continue
            return escolha
        except ValueError:
            erro()
        except KeyboardInterrupt:
            print('Usuário preferiu não inserir os dados. Programa encerrado.')
            break
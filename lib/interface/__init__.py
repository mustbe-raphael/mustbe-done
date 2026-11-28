def linha():
    print('><><'*8)


def cabecalho(txt):
    linha()
    print(txt.center(32))
    linha()


def status_options():
    linha()


def menu():
    cabecalho('Must be done')
    opt = ['Adicionar', 'Listar', 'Marcar como feita', 'Remover', 'Sair']
    c = 1
    for op in opt:
        print(f'{c}. {op}')
        c += 1
    linha()
    escolha = int(input("Opção: "))
    return escolha
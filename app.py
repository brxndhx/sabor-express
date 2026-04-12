import subprocess
import os


restaurantes = [{'nome':'Pizza do Rão', 'categoria':'Pizzaria', 'status':False},
                {'nome':'Sushi da praça', 'categoria':'Japonesa', 'status':True},
                {'nome':'Taurus', 'categoria':'Hamburgueria', 'status':False}]


def exibir_nome_programa():
    exibir_subtitulo('''𝕾𝖆𝖇𝖔𝖗 𝕰𝖝𝖕𝖗𝖊𝖘𝖘
    ''')


def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listrar restaurante')
    print('3. Alterar status do restaurante')
    print('4. Sair\n')


def exibir_subtitulo(texto):
    comando = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(comando, shell=True)
    print(texto)


def voltar_ao_menu():
    input('\nPressione a tecla Enter para voltar ao menu principal.\n')
    main()


def finalizar_app():
    exibir_subtitulo('Finalizando...\n')


def opcao_invalida():
    print('Opção inválida!\n')
    voltar_ao_menu()


def cadastrar_restaurante():
    exibir_subtitulo('Cadastrando novo restaurante\n')
    nome_do_restaurante = input('Insira o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Insira o categoria do restaurante {nome_do_restaurante}: ')
    dados_restaurante = {'nome':nome_do_restaurante, 'categoria':categoria, 'status':False}
    restaurantes.append(dados_restaurante)
    print(f'Restaurante {nome_do_restaurante} cadastrado com sucesso!')
    voltar_ao_menu()


def listrar_restaurantes():
    exibir_subtitulo('Listrando os restaurantes já cadastrados.\n')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria_restaurante = restaurante['categoria']
        if restaurante['status'] == True:
            status_restaurante = 'Sim'
        else:
            status_restaurante = 'Não'
        print(f'Nome: {nome_restaurante} | Categoria: {categoria_restaurante} | Ativo? {status_restaurante}\n')
    voltar_ao_menu()


def alterar_estado_restaurante():
    exibir_subtitulo('Alterando status do restaurante\n')
    nome_restaurante = input('Insira o nome do restaurante que deseja alterar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['status'] = not restaurante['status']
            if restaurante['status'] == True:
                status_atual = 'ativado'
            else:
                status_atual = 'desativado'
            print(f'Restaurante {nome_restaurante} foi encontrado e {status_atual} com sucesso!')

            break
    if restaurante_encontrado == False:
        print(f'Restaurante {nome_restaurante} não existe em nossa base de dados!')
    voltar_ao_menu()


def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        if opcao_escolhida == 1:
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listrar_restaurantes()
        elif opcao_escolhida == 3:
            alterar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
    except:
        opcao_invalida()


def main():
    exibir_nome_programa()
    exibir_opcoes()
    escolher_opcao()


if __name__ == '__main__':
    main()

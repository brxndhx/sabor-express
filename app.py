import subprocess
import os


restaurantes = ['Pizza', 'Sushi']


def exibir_nome_programa():
    print('''𝕾𝖆𝖇𝖔𝖗 𝕰𝖝𝖕𝖗𝖊𝖘𝖘
    ''')


def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listrar restaurante')
    print('3. Ativar restaurante')
    print('4. Sair\n')


def limpar_tela():
    comando = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(comando, shell=True)


def finalizar_app():
    limpar_tela()
    print('Finalizando...\n')


def opcao_invalida():
    print('Opção inválida!\n')
    input('Pressione a tecla Enter para voltar ao menu principal.')
    main()


def cadastrar_restaurante():
    limpar_tela()
    print('Cadastrando novo restaurante\n')
    nome_do_restaurante = input('Insira o nome do restaurante que deseja cadastrar: ')
    restaurantes.append(nome_do_restaurante)
    print(f'Restaurante {nome_do_restaurante} cadastrado com sucesso!')
    input('\nPressione a tecla Enter para voltar ao menu principal.')
    main()


def listrar_restaurantes():
    limpar_tela()
    print('Listrando os restaurantes já cadastrados.\n')
    for restaurante in restaurantes:
        print(f'Nome: {restaurante}\n')
    input('\nPressione a tecla Enter para voltar ao menu principal.')
    main()


def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        if opcao_escolhida == 1:
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listrar_restaurantes()
        elif opcao_escolhida == 3:
            print('Ativar restaurante')
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    limpar_tela()
    exibir_nome_programa()
    exibir_opcoes()
    escolher_opcao()


if __name__ == '__main__':
    main()

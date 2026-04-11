import subprocess
import os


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


def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        if opcao_escolhida == 1:
            print('Cadastrar restaurante')
        elif opcao_escolhida == 2:
            print('Listrar restaurantes')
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

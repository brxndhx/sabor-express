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


def finalizar_app():
    comando = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(comando, shell=True)
    print('Finalizando...\n')


def escolher_opcao():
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
        print('Opção invalida!')


def main():
    exibir_nome_programa()
    exibir_opcoes()
    escolher_opcao()


if __name__ == '__main__':
    main()

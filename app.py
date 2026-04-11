import subprocess
import os

print('''𝕾𝖆𝖇𝖔𝖗 𝕰𝖝𝖕𝖗𝖊𝖘𝖘
''')

print('1. Cadastrar restaurante')
print('2. Listrar restaurante')
print('3. Ativar restaurante')
print('4. Sair\n')

opcao_escolhida = int(input('Escolha uma opção: '))


def finalizar_app():
    comando = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(comando, shell=True)
    print('Finalizando...\n')


if opcao_escolhida == 1:
    print('Cadastrar restaurante')
elif opcao_escolhida == 2:
    print('Listrar restaurantes')
elif opcao_escolhida == 3:
    print('Ativar restaurante')
else:
    finalizar_app()
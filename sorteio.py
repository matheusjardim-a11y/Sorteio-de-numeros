import random
import math
import datetime
import time
lista_num = [0.0]

def header():
    mensagem = "Bem vindo ao jogo!"
    tam = len(mensagem)

    print("="*(tam*2))
    print(mensagem.center(tam*2))
    print("="*(tam*2))

header()

while True:
    
    qtd_num = int(input('Quantos números deseja sortear:'))
    conf = int(input('Tem certeza da quantidade de numeros? (1-Sim/2-Não) '))
    
    if conf == 1:
        lista_num.append(qtd_num)
        break
    
    else:
        print('Reiniciando ...')
        time.sleep(2.5)
        print('Pronto')
        time.sleep(1.5)

sorte = int(random.randint(0,lista_num))
print(sorte)
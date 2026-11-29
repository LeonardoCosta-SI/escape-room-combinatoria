import random
from questions import banco_de_questoes, provas 


def introducao_jogo():

  print('BEM-VINDO À SALA DE AULA')
  print('\n Você está trancado na sala de aula do professor.')
  print('Para conseguir a chave e ser livre, precisa passar pelas 5 PROVAS!!!')

def jogo(): 

    for prova in provas:
        print(f'{prova['nome']}')
        
        while True:
            resposta = input(f"{prova['pergunta']}\nResposta: ").strip()
            
            if resposta == prova['resposta']:
                print('Correto!')
                print('Próxima prova.\n"')
                break
            else:
                print('Errado! Tenta outra vez.')
                
    print('Parabéns! Passou todas as provas e está livre!')

if __name__ == "__main__":
    jogo()


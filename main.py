import random
from questions import banco_de_questoes, provas 

def introducao_jogo():
    print("BEM-VINDO A SALA DE AULA")
    print("Você está trancado na sala de aula do professor.")
    print("Para conseguir a chave e ser livre, precisa passar pelas 5 PROVAS!\n")

def jogo(): 
    introducao_jogo()

    for prova in provas:
        nivel = prova['nivel']
        meta = prova['acertos_necessarios']
        
        print(f"\n")
        print(f" {nivel} (Meta: {meta} acerto(s))")
        
        questoes_disponiveis = banco_de_questoes[nivel].copy()
        acertos_fase = 0
        
        while acertos_fase < meta:
            if not questoes_disponiveis:
                print("As perguntas deste nivel acabaram!")
                break
                
            q = random.choice(questoes_disponiveis)
            questoes_disponiveis.remove(q) 
            
            resposta = input(f"\nQuestao: {q['pergunta']}\nResposta: ").strip()
            
            if resposta == q['resposta']:
                print("Correto!")
                acertos_fase += 1
            else:
                print("Errado! Tenta outra vez.\n")
                
        print(f"Parabens! Passaste na {nivel}!\n")
            
    print("Parabéns! Passou todas as provas e está livre!")

if __name__ == "__main__":
    jogo()

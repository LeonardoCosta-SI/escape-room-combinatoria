import random
import time
from questions import banco_de_questoes, provas

MAX_ERROS = 5
TEMPO_LIMITE = 20 * 60  # segundos


def normalizar(texto):
    """Aceita 6760, 6.760, 6 760 ou 6,760 como a mesma resposta."""
    return "".join(c for c in texto if c.isdigit())


def introducao_jogo():
    print("=" * 50)
    print("BEM-VINDO À SALA DE AULA")
    print("Você está trancado na sala do professor.")
    print("Para conseguir a chave, passe pelas 5 PROVAS!")
    print(f"Limite: {MAX_ERROS} erros ou {TEMPO_LIMITE // 60} minutos.")
    print("=" * 50)


def jogar():
    erros = 0
    acertos_total = 0
    inicio = time.time()

    for prova in provas:
        nivel = prova["nivel"]
        meta = prova["acertos_necessarios"]
        banco = banco_de_questoes[prova["banco"]]

        print(f"\n--- FASE {prova['fase']}: {nivel} (meta: {meta} acerto(s)) ---")

        disponiveis = banco.copy()
        acertos_fase = 0

        while acertos_fase < meta:
            restante = TEMPO_LIMITE - (time.time() - inicio)
            if restante <= 0:
                print("\nO tempo acabou! Você não conseguiu escapar.")
                return False
            if erros >= MAX_ERROS:
                print("\nVocê atingiu o limite de erros! Fim de jogo.")
                return False

            # só repete questões depois de esgotar as inéditas
            if not disponiveis:
                disponiveis = banco.copy()
            q = random.choice(disponiveis)
            disponiveis.remove(q)

            print(f"\n[Acertos: {acertos_total}/12 | Erros: {erros}/{MAX_ERROS} "
                  f"| Tempo: {int(restante // 60)}min{int(restante % 60):02d}s]")
            resposta = input(f"Questão: {q['pergunta']}\nResposta: ")

            if normalizar(resposta) == normalizar(q["resposta"]):
                print("Correto!")
                acertos_fase += 1
                acertos_total += 1
            else:
                erros += 1
                print(f"Errado! A resposta era {q['resposta']}.")
                if q.get("resolucao"):
                    print(f"Resolução: {q['resolucao']}")
                print("Uma nova questão do mesmo nível virá a seguir.")

        print(f"\nFase {prova['fase']} ({nivel}) concluída!")

    print("\nParabéns! Você passou por todas as provas e está livre!")
    return True


def main():
    while True:
        introducao_jogo()
        jogar()
        if input("\nJogar novamente? (s/n): ").strip().lower() != "s":
            print("Até a próxima!")
            break


if __name__ == "__main__":
    main()

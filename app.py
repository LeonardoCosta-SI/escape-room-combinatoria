
import random
import time
import streamlit as st
from questions import banco_de_questoes, provas

MAX_ERROS = 5
TEMPO_LIMITE = 20 * 60
TOTAL_ACERTOS = sum(p["acertos_necessarios"] for p in provas)

st.set_page_config(page_title="Escape Room da Combinatória", layout="centered")


def normalizar(texto):
    return "".join(c for c in texto if c.isdigit())


def sortear():
    s = st.session_state
    banco = banco_de_questoes[provas[s.fase]["banco"]]
    usadas = s.usadas.setdefault(s.fase, set())
    livres = [i for i in range(len(banco)) if i not in usadas]
    if not livres:
        usadas.clear()
        livres = list(range(len(banco)))
    i = random.choice(livres)
    usadas.add(i)
    s.questao = (s.fase, i)


def novo_jogo():
    s = st.session_state
    s.estado = "jogando"
    s.fase = 0
    s.acertos_fase = 0
    s.acertos_total = 0
    s.erros = 0
    s.inicio = time.time()
    s.usadas = {}
    s.feedback = None
    sortear()


def responder(resposta):
    s = st.session_state
    f, i = s.questao
    q = banco_de_questoes[provas[f]["banco"]][i]

    if normalizar(resposta) == normalizar(q["resposta"]):
        s.acertos_fase += 1
        s.acertos_total += 1
        s.feedback = ("ok", "Correto!")
        if s.acertos_fase >= provas[f]["acertos_necessarios"]:
            s.fase += 1
            s.acertos_fase = 0
            if s.fase >= len(provas):
                s.estado = "vitoria"
                return
            s.feedback = ("ok", f"Correto! Fase concluída. Você avançou para a fase {s.fase + 1}.")
    else:
        s.erros += 1
        msg = f"Errado. A resposta correta era {q['resposta']}."
        if q.get("resolucao"):
            msg += f"\n\nResolução: {q['resolucao']}"
        s.feedback = ("erro", msg)
        if s.erros >= MAX_ERROS:
            s.estado = "derrota"
            return
    sortear()


if "estado" not in st.session_state:
    st.session_state.estado = "inicio"

s = st.session_state

if s.estado == "inicio":
    st.title("Escape Room - A Prova Final")
    st.subheader("Ultimo dia antes da prova")
    st.image("entradaescola.png", use_container_width=True)
    st.write(
        "Você tem o tempo do intervalo para ver as questões e alterar a prova. "
        "Não seja pego, sem uma nota 10 suas ferias já eram!"
    )
    st.write(
        f"Acumule {TOTAL_ACERTOS} acertos no total. "
        f"Você perde se cometer {MAX_ERROS} erros ou se passar de {TEMPO_LIMITE // 60} minutos."
    )
    if st.button("Começar o jogo", type="primary"):
        novo_jogo()
        st.rerun()

elif s.estado == "jogando":
    restante = TEMPO_LIMITE - (time.time() - s.inicio)
    if restante <= 0:
        s.estado = "derrota"
        s.motivo = "tempo"
        st.rerun()

    prova = provas[s.fase]
    st.title(f"Fase {prova['fase']}: {prova['nivel']}")
    st.audio("trilha_exame.mp3", loop=True, autoplay=False)
    st.progress(s.acertos_total / TOTAL_ACERTOS, text=f"Progresso: {s.acertos_total}/{TOTAL_ACERTOS} acertos")

    c1, c2, c3 = st.columns(3)
    c1.metric("Acertos na fase", f"{s.acertos_fase}/{prova['acertos_necessarios']}")
    c2.metric("Erros", f"{s.erros}/{MAX_ERROS}")
    c3.metric("Tempo restante", f"{int(restante // 60)}min {int(restante % 60):02d}s")

    if s.feedback:
        tipo, msg = s.feedback
        (st.success if tipo == "ok" else st.error)(msg)

    f, i = s.questao
    q = banco_de_questoes[provas[f]["banco"]][i]
    st.markdown(f"### {q['pergunta']}")

    with st.form("form_resposta", clear_on_submit=True):
        resposta = st.text_input("Sua resposta (apenas o número)")
        enviar = st.form_submit_button("Responder")
    if enviar and resposta.strip():
        responder(resposta)
        st.rerun()

elif s.estado == "vitoria":
    st.title("Aproveite as férias, você escapou com as respostas da prova!")
    st.image("vitoria.jpg", use_container_width=True)
    st.success("Você escolheu as questões que julgou mais fáceis, ajustou a prova e no dia do exame gabaritou!")
    st.write(f"Acertos: {s.acertos_total} | Erros: {s.erros}")
    if st.button("Jogar novamente", type="primary"):
        novo_jogo()
        st.rerun()

elif s.estado == "derrota":
    st.title("Nada de férias para você, você ficou de exame!")
    st.image("derrota.jpeg", use_container_width=True)
    if s.get("motivo") == "tempo":
        st.error("O tempo do intervalo acabou e você só percebeu quando o professor te chamou pelo nome.")
    else:
        st.error("Você percebeu que não possui conhecimento necessário para responder a quantidade de questões necessárias.")
    st.write(f"Acertos: {s.acertos_total}/{TOTAL_ACERTOS}")
    if st.button("Tentar novamente", type="primary"):
        s.motivo = None
        novo_jogo()
        st.rerun()

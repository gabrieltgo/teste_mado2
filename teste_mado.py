import streamlit as st

# uv run streamlit run teste_mado.py

# cria a variável etapa
if "etapa" not in st.session_state:
    st.session_state.etapa = 1

# ETAPA 1
if st.session_state.etapa == 1:

    nome = st.text_input("Digite seu nome")

    if st.button("Entrar"):
        st.session_state.nome = nome
        st.session_state.etapa = 2
        st.rerun()

# ETAPA 2
elif st.session_state.etapa == 2:

    st.write(f"# Bem-vinda, {st.session_state.nome}! ❤️")

    if st.button("Clique aqui"):
        st.session_state.etapa = 3
        st.rerun()

# ETAPA 3
elif st.session_state.etapa == 3:

    resposta = st.radio(
        "QUER IR NO MADO BEBÊ?",
        ["Sim", "Não"],
        index=None
    )

    # Ainda não escolheu
    if resposta is None:
        st.info("👆 ESCOLHA COM CUIDADO")

    # Escolheu SIM
    elif resposta == "Sim":

        st.success("O QUANTO VOCÊ QUER IR? 😏")
        st.balloons()

        vontade = st.slider(
            "O quanto você quer ir?",
            0, 100, 50
        )

        if vontade >= 80:
            st.success("UIPI!!!! 😀")
            st.video("https://www.youtube.com/watch?v=qgLvWM6urNE")

        elif vontade >= 50:
            st.write("DE 0 A 100")

        else:
            st.write("Vou ter que insistir mais um pouquinho 😂")

    # Escolheu NÃO
    elif resposta == "Não":

        st.error("ME ODEIA!!!! 😢")
        st.snow()
        st.video("https://www.youtube.com/watch?v=LdIvsZYrgqA&list=RDLdIvsZYrgqA&start_radio=1")
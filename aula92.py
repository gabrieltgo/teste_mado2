import streamlit as st

# streamlit run "C:\Users\gonti\OneDrive\Área de Trabalho\Arquivos Phyton\aula92.py"
# streamlit run aula92.py
# uv run streamlit run aula92.py --> ESSE É O CORRETO, NÃO SEI PORQUE

entrada_texto = st.text_input('Digite seu nome:')
st.write(f'Bem vindo(a), {entrada_texto}')

if st.button('Clique AQUI'):
    st.write('Quer iro no MADO amanhã bebe?')




number = st.slider('Escolha um número', 0, 100, 50)
st.write(f'Valor definido: {number}')

if st.checkbox('Mostrar mensagens'):
    st.write('Checkbox Selecionado!')

opcao = st.selectbox('Escolha uma opção: ', ['Opção 1', 'Opção 2', 'Opção 3', 'Opção 4'])
st.write(f'Opção selecionada: {opcao}')


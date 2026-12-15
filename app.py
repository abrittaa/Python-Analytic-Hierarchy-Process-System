import streamlit as st
import numpy as np
from src.ahp import calcular_pesos, verificar_consistencia, pontuacao_final

st.title("Tomada de Decisão - AHP")

st.subheader(f'Escolha seus fatores de decisão e suas opções disponíveis na aba lateral (Já tem alguns exemplos)')

st.sidebar.header("Cadastro")
texto_criterios = st.sidebar.text_area(
    "Fatores de decisão (um por linha)", 
    value="Preço\nCâmera\nBateria"
)
aba1, aba2, aba3 = st.tabs(["1. Fatores", "2. Opções", "3. Resultado"])

with aba1:
    lista_criterios = [item.strip() for item in texto_criterios.split('\n') if item.strip() != ""]

    texto_alternativas = st.sidebar.text_area(
        "Opções disponíveis (uma por linha)", 
        value="iPhone\nSamsung\nXiaomi"
    )
    lista_alternativas = [item.strip() for item in texto_alternativas.split('\n') if item.strip() != ""]

    if len(lista_criterios) < 2 or len(lista_alternativas) < 2:
        st.warning("Cadastre pelo menos 2 critérios e 2 alternativas na barra lateral.")
        st.stop()

    n = len(lista_criterios)
    matriz_criterios = np.ones((n,n))

    escala = {
        "1/9": 1/9, "1/8": 1/8, "1/7": 1/7, "1/6": 1/6, "1/5": 1/5, "1/4": 1/4, "1/3": 1/3, "1/2": 1/2,
        "1": 1,
        "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9
    }
        
    st.subheader('Qual fator pesa mais para você?')
    for i in range(n):
        for j in range(i + 1, n):
            valor = st.select_slider(
                    f'O quao {lista_criterios[i]} é mais importante que {lista_criterios[j]}? \n\n Obs: Se for menos importante, arraste a escala para os valores menores que 1.',
                options=list(escala.keys()),
                value= '1',
                key=f'{i, j}'
            )
            valor = escala[valor]
            matriz_criterios[i, j] = valor
            matriz_criterios[j, i] = 1 / valor
            
    pesos_criterios = calcular_pesos(matriz_criterios)
    consistente, rc = verificar_consistencia(matriz_criterios, pesos_criterios)
        
    if not consistente:
        st.error(f'Suas respostas ficaram um pouco contraditórias. Tente ajustar os valores para ficarem mais coerentes!')

with aba2:
    m = len(lista_alternativas)
    
    todos_pesos_alt = []
    
    for criterio in lista_criterios:    
        matriz_alternativas = np.ones((m,m))  
        st.subheader(f'Opcoes de {criterio}')
        for i in range(m):
            for j in range(i + 1, m):
                valor = st.select_slider(
                        f'No critério {criterio}, o quão preferível {lista_alternativas[i]} é em relação a {lista_alternativas[j]} em uma escala de 1 a 9? \n\n Obs: Se for menos importante, arraste a escala para os valores menores que 1.',
                    options=list(escala.keys()),
                    value= '1',
                    key=f'{criterio}{i, j}'
                )
                valor = escala[valor]
                matriz_alternativas[i, j] = valor
                matriz_alternativas[j, i] = 1 / valor
                
        pesos_alternativas = calcular_pesos(matriz_alternativas)    
        todos_pesos_alt.append(pesos_alternativas)
        consistente_alt, rc_alt = verificar_consistencia(matriz_alternativas, pesos_alternativas)
        
        if not consistente_alt:
            st.error(f'Suas respostas ficaram um pouco contraditórias. Tente ajustar os valores para ficarem mais coerentes!')    
with aba3:
    matriz_final_alt = np.column_stack(todos_pesos_alt)
    resultado = pontuacao_final(matriz_final_alt, pesos_criterios)
    st.subheader(f'Aqui está o ranking final com suas devidas pontuacoes em porcentagem!')
    ranking = sorted(zip(lista_alternativas, resultado), key=lambda x: x[1], reverse=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🥇 1º Lugar", ranking[0][0], f"{ranking[0][1]:.2%}")
    with col2:
        st.metric("🥈 2º Lugar", ranking[1][0], f"{ranking[1][1]:.2%}")
    if len(ranking) >= 3:
        with col3:
            st.metric("🥉 3º Lugar", ranking[2][0], f"{ranking[2][1]:.2%}")
    if len(ranking) > 3:
        st.subheader("Demais posições")
        for pos, (nome, nota) in enumerate(ranking[3:], start=4):
            st.write(f"**{pos}º Lugar:** {nome} — {nota:.2%}")

  
   
    melhor = np.argmax(resultado)
    st.success(f"Melhor escolha final: {lista_alternativas[melhor]} ({resultado[melhor]:.2%})")
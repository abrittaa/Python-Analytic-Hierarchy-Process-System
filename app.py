import streamlit as st
import numpy as np
from src.ahp import calcular_pesos, verificar_consistencia, pontuacao_final

st.title("Tomada de Decisão - AHP")

st.sidebar.header("1. Cadastro")
texto_criterios = st.sidebar.text_area(
    "Critérios (um por linha)", 
    value="Preço\nCâmera\nBateria"
)

lista_criterios = [item.strip() for item in texto_criterios.split('\n') if item.strip() != ""]

texto_alternativas = st.sidebar.text_area(
    "Alternativas (uma por linha)", 
    value="iPhone\nSamsung\nXiaomi"
)
lista_alternativas = [item.strip() for item in texto_alternativas.split('\n') if item.strip() != ""]

if len(lista_criterios) < 2 or len(lista_alternativas) < 2:
    st.warning("Cadastre pelo menos 2 critérios e 2 alternativas na barra lateral.")
    st.stop()
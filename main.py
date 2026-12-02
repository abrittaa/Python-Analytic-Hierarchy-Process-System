import numpy as np
from src.ahp import gerar_matriz, calcular_pesos, verificar_consistencia, pontuacao_final

while True:
    
    matriz_criterial, lista_criterios = gerar_matriz()

    vetor_pesos = calcular_pesos(matriz_criterial)

    consistente, razao = verificar_consistencia(matriz_criterial, vetor_pesos)
    if not consistente:
        print(f'O valor não é consistente, ja que a {razao:.2f} é maior que 0.10 ')
    else:
        break

lista_pesos_alternativas = []

listas_alternativas = None

for criterio in lista_criterios:
    print(f'Criterio: {criterio} ')
    while True:
    
        matriz_alt, listas_alternativas = gerar_matriz(tipo = 'alternativas', nomes = listas_alternativas, criterio = criterio)

        vetor_pesos_alt = calcular_pesos(matriz_alt)

        consistente_alt, razao_alt = verificar_consistencia(matriz_alt, vetor_pesos_alt)
        if not consistente_alt:
            print(f'O valor não é consistente, ja que a {razao_alt:.2f} é maior que 0.10 ')
        else:
            break
    lista_pesos_alternativas.append(vetor_pesos_alt)

matriz_alternativas = np.column_stack(lista_pesos_alternativas)

pontuacoes = pontuacao_final(matriz_alternativas, vetor_pesos)

for posicao, (alternativa, nota) in enumerate(sorted(zip(listas_alternativas, pontuacoes), key = lambda item: item[1], reverse = True), start = 1):
    print(f'{posicao} ---- {alternativa} ----- {nota:.2f} ')

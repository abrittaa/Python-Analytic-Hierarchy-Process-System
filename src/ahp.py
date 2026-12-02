import numpy as np
import pandas as pd

def gerar_matriz():
    n = []
    while True:
        crietrios = input('Digite seus critérios e digite 0 para continuar: ')
        if crietrios == '0':
            break
        n.append(crietrios)
    matriz = np.eye(len(n), len(n))
    for i in range(len(n)):
        for j in range(i + 1, len(n)):
            valor_c = input(f'O quao importante {n[i]} é mais importante que {n[j]} em uma escala de 1 a 9? ')
            if '/' in valor_c:
                valor_c = valor_c.split('/')
                valor_c = float(valor_c[0]) / float(valor_c[1])            
            else:
                valor_c = float(valor_c)    
            matriz[i, j] = valor_c
            matriz[j, i] = 1/valor_c
    return matriz, n

def calcular_pesos(matriz):
    soma_coluna = np.sum(matriz, axis=0)
    matriz_normalizada = matriz / soma_coluna
    pesos = np.mean(matriz_normalizada, axis = 1)
    return pesos

matriz, criterios = gerar_matriz()
print(pd.DataFrame(matriz, index= criterios, columns= criterios))

pesos = calcular_pesos(matriz)
print(pesos)
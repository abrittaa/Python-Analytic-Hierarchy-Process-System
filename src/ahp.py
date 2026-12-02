import numpy as np

def gerar_matriz(tipo = 'criterios', nomes = None, criterio = None):
    n = []
    if nomes == None:
        while True:
            criterios = input(f'Digite seus {tipo} e digite 0 para continuar: ')
            if criterios.strip() == '':
                print(f'Você digitou varios espaços vazios. ')
                continue
            if criterios == '0':
                if len(n) < 2:
                    print(f'Cadastre mais itens primeiro para que haja comparação. ')
                    continue
                else:
                    break
            n.append(criterios)
    else:
        n = list(nomes)
    
    matriz = np.eye(len(n), len(n))
    
    for i in range(len(n)):
        for j in range(i + 1, len(n)):
            while True:
                try: 
                    if tipo == 'criterios':                   
                        valor_c = input(f'O quao {n[i]} é mais importante que {n[j]} em uma escala de 1 a 9? ')
                    else:
                        valor_c = input(f'No critério {criterio}, o quão preferível {n[i]} é em relação a {n[j]} em uma escala de 1 a 9? ')
                    if '/' in valor_c:
                        valor_c = valor_c.split('/')
                        valor_c = float(valor_c[0]) / float(valor_c[1])            
                    else:
                        valor_c = float(valor_c)
                    if not (1/9 <= valor_c <= 9):
                        raise ValueError
                    matriz[i, j] = valor_c
                    matriz[j, i] = 1/valor_c
                    break
                except (ValueError, ZeroDivisionError):
                    print(f'Voce tentou uma divisão por zero, não inseriu um valor, ou não utilizou uma escala de 1 a 9, tente novamente' )
    return matriz, n

def calcular_pesos(matriz):
    soma_coluna = np.sum(matriz, axis=0)
    matriz_normalizada = matriz / soma_coluna
    pesos = np.mean(matriz_normalizada, axis = 1)
    return pesos

def verificar_consistencia(matriz, pesos):
    n = len(matriz)
    if n > 10:
        raise ValueError(f'O metodo suporta até 10 criterios')
    RI = {
        1: 0,
        2: 0,
        3: 0.58,
        4: 0.90,
        5: 1.12,
        6: 1.24,
        7: 1.32,
        8: 1.41,
        9: 1.45,
        10: 1.49,
    }
    soma_ponderada = matriz @ pesos
    lambda_maximo = np.mean(soma_ponderada / pesos)
    if n > 2:
        indice_consistencia = (lambda_maximo - n) / (n - 1)    
        razao_consistencia = indice_consistencia / RI[n]
        return razao_consistencia < 0.1, razao_consistencia
    else:
        return True, 0.0
    

def pontuacao_final(matriz_alternativas, pesos_criterios):
    pontuacao = matriz_alternativas @ pesos_criterios
    return pontuacao
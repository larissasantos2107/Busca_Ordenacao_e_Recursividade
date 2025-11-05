import random
import time

# FUNÇÕES DE BUSCA 

def pesquisa_sequencial(lista, valor):
    comparacoes = 0
    for i, elemento in enumerate(lista):
        comparacoes += 1
        if elemento == valor:
            return i, comparacoes
    return -1, comparacoes

def pesquisa_binaria(lista, valor):
    inicio = 0
    fim = len(lista) - 1
    comparacoes = 0

    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1
        if lista[meio] == valor:
            return meio, comparacoes
        elif lista[meio] < valor:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, comparacoes


# TESTE DAS BUSCAS 

lista = sorted(random.sample(range(1, 1001), 100))
valor_procurado = random.choice(lista)

print("🔍 TESTE DE BUSCAS\n")
print(f"Valor a ser procurado: {valor_procurado}\n")

# Pesquisa Sequencial
inicio = time.perf_counter()
indice_seq, comp_seq = pesquisa_sequencial(lista, valor_procurado)
tempo_seq = time.perf_counter() - inicio

# Pesquisa Binária
inicio = time.perf_counter()
indice_bin, comp_bin = pesquisa_binaria(lista, valor_procurado)
tempo_bin = time.perf_counter() - inicio

print(f"Pesquisa Sequencial -> Índice: {indice_seq}, Comparações: {comp_seq}, Tempo: {tempo_seq:.8f}s")
print(f"Pesquisa Binária     -> Índice: {indice_bin}, Comparações: {comp_bin}, Tempo: {tempo_bin:.8f}s")

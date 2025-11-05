import random
import time

# FUNÇÕES DE ORDENAÇÃO 
def ordenacao_selecao(lista):
    arr = lista[:]
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

def quicksort(lista):
    if len(lista) <= 1:
        return lista
    else:
        pivo = lista[len(lista) // 2]
        menores = [x for x in lista if x < pivo]
        iguais = [x for x in lista if x == pivo]
        maiores = [x for x in lista if x > pivo]
        return quicksort(menores) + iguais + quicksort(maiores)


# TESTE DE ORDENAÇÃO 
lista = random.sample(range(1, 10000), 1000)

print("🔄 TESTE DE ORDENAÇÃO\n")

# Ordenação por Seleção
inicio = time.perf_counter()
ordenacao_selecao(lista)
tempo_selecao = time.perf_counter() - inicio

# Quicksort
inicio = time.perf_counter()
quicksort(lista)
tempo_quick = time.perf_counter() - inicio

# Função sorted()
inicio = time.perf_counter()
sorted(lista)
tempo_sorted = time.perf_counter() - inicio

print(f"Ordenação por Seleção -> Tempo: {tempo_selecao:.5f}s")
print(f"Quicksort (recursivo) -> Tempo: {tempo_quick:.5f}s")
print(f"Função sorted()       -> Tempo: {tempo_sorted:.5f}s")

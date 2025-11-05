# FUNÇÕES RECURSIVAS 
def fatorial(n):
    if n == 0 or n == 1:
        return 1
    return n * fatorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def soma_lista(lista):
    if not lista:
        return 0
    return lista[0] + soma_lista(lista[1:])


# TESTES 
print("🧮 TESTE DE RECURSIVIDADE\n")

# Fatorial
for i in range(6):
    print(f"Fatorial({i}) = {fatorial(i)}")

# Fibonacci
print()
for i in range(6):
    print(f"Fibonacci({i}) = {fibonacci(i)}")

# Soma recursiva
lista = [1, 2, 3, 4, 5, 6, 7]
print(f"\nSoma recursiva de {lista} = {soma_lista(lista)}")

def calcular_raiz(n, x):
    raiz = n ** (1 / x)
    return raiz

n = float(input("Digite o radicando: "))
x = float(input("Digite a ordem da raiz: "))

print("Resultado da raiz:", calcular_raiz(n, x))
# Importar bibliotecas necessárias
import math
import matplotlib.pyplot as plt

# Definir a função


def f(x):
    return x**3 - 3*x


# --- Python (Math) ---
# Calcular alguns valores da função
print("Valores da função f(x) = x^3 - 3x")
for x in [-1, 0, 1]:
    print(f"f({x}) = {f(x)}")

# --- Python (Matplotlib) ---
# Preparar dados para o gráfico
x = [i*0.1 for i in range(-20, 21)]  # de -2 a 2
y = [f(i) for i in x]

# Desenhar gráfico
plt.plot(x, y)
plt.axhline(0, color='black')  # eixo X
plt.axvline(0, color='black')  # eixo Y
plt.title("Gráfico de f(x) = x^3 - 3x")
plt.show()

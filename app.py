import matplotlib.pyplot as plt

# Entrada do usuário
base = int(input("Digite a base: "))
expoente = int(input("Digite o expoente: "))

# Gerando valores até o expoente escolhido
x = list(range(1, expoente + 1))
y = [base ** i for i in x]

# Estilo bonito
plt.style.use('seaborn-v0_8-darkgrid')

plt.figure(figsize=(8, 5))

# Linha + pontos
plt.plot(x, y, marker='o', linewidth=2)

# Destacando o resultado final
plt.scatter(expoente, base**expoente, s=120)

# Texto do resultado
plt.text(expoente, base**expoente,
         f'{base}^{expoente} = {base**expoente}',
         ha='left')

# Títulos
plt.title('Crescimento da Potência', fontsize=14)
plt.xlabel('Expoente', fontsize=12)
plt.ylabel('Resultado', fontsize=12)

# Mostrar gráfico
plt.tight_layout()
plt.show()

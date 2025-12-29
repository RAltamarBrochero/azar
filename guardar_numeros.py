# guardar_numeros.py

numeros_validos = []

for num in range(10000):
    num_str = f"{num:04d}"
    if len(set(num_str)) == 4:
        numeros_validos.append(num_str)

# Guardar en archivo de texto
with open("numeros_unicos.txt", "w") as archivo:
    for numero in numeros_validos:
        archivo.write(numero + "\n")

print(f"Se guardaron {len(numeros_validos)} números en 'numeros_unicos.txt'")

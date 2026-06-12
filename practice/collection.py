list = [1,2,3,4,5]
matrix = [[1,2], [3,4], [5,6]]
frutas = ["manzanas", "peras","platanos"]

print("Longitud de la lista es ", len(frutas))

frutas.append( "Uvas")
frutas.extend(["one","two"])
print(frutas)

number = [10, 3, 5, 2 , 1]
number.sort()
print(number)

number = [10, 3, 5, 2 , 1]
number_sorted = sorted(number)
print(number_sorted)
print(number)

lista = [10, 20, 30, 40, 50]
centro = len(lista) // 2
print(lista[centro])

print("\nEjercicio 5:")
original = [1, 2, 3]
copia_1 = original[:]
copia_2 = original.copy()
referencia = original
referencia[0] = 10
print(f"Original: {original}")       # Output: Original: [10, 2, 3]
print(f"Copia 1 (slicing): {copia_1}") # Output: Copia 1 (slicing): [1, 2, 3]
print(f"Copia 2 (copy()): {copia_2}") # Output: Copia 2 (copy()): [1, 2, 3]
print(f"Referencia: {referencia}")     # Output: Referencia: [10, 2, 3]
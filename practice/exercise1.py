def encontrar_indices(numeros, target):
    for i in range(len(numeros) -1):
        for j in range(i + 1, len(numeros)):
            if numeros[i] + numeros[j] == target:
                return [i, j]
    return None



target = 8
numeros = [4,5,6,2]
print(encontrar_indices(numeros, target))
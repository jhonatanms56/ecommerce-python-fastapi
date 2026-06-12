import os

edad:int = 18
tiene_licencia = True
if edad >= 18 and tiene_licencia:
    print("Eres mayor de edad y puedes conducir")
else:
    print("Eres menor de edad")

os.system("cls" if os.name == "nt" else "clear")

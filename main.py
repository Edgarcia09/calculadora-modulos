import Operaciones

print("=== Calculadora con Módulos ===")

# Solicitar números al usuario
a = float(input("Ingrese el primer número: "))
b = float(input("Ingrese el segundo número: "))

# Solicitar operación
print("\nOperaciones disponibles:")
print("1. sumar")
print("2. restar")
print("3. multiplicar")
print("4. dividir")

op = input("\nElija la operación: ").lower()

# Procesar operación
if op == "sumar" or op == "1":
    resultado = Operaciones.sumar(a, b)
elif op == "restar" or op == "2":
    resultado = Operaciones.restar(a, b)
elif op == "multiplicar" or op == "3":
    resultado = Operaciones.multiplicar(a, b)
elif op == "dividir" or op == "4":
    resultado = Operaciones.dividir(a, b)
else:
    resultado = "Operación no válida."

# Mostrar resultado
print("\nResultado:", resultado)

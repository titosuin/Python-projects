#calculadora basica 
import os
def suma(a, b):
    return a + b
def resta(a, b):
    return a - b
def multiplicacion(a, b):
    return a * b
def division(a, b):
    if b == 0:
        return "Error: Division por cero"
    return a / b
def calculadora(a, b, resultado):
    if resultado == "suma":
        return suma
salir = True
def menu():
    global salir
    while salir == True:
        print("\n========= CALCULADORA =========")
        print("➕ sumar")
        print("➖ restar")
        print("✖️ multiplicar")
        print("➗ dividir")
        print("🚪salir")
        print("====================================")
        opcion = input(f"eliga que quiere hacer: ")

        if opcion == "sumar":
            a = int(input("dame el primer numero: "))
            b = int(input("dame el segundo numero: "))
            resultado =  suma(a, b)
            print(resultado)
            limpiar()
        elif opcion == "restar":
            a = int(input("dame el primer numero: "))
            b = int(input("dame el segundo numero: "))
            resultado =  resta(a, b)
            print(resultado)
            limpiar()
        elif opcion == "multiplicar":
            a = int(input("dame el primer numero: "))
            b = int(input("dame el segundo numero: "))
            resultado =  multiplicacion(a, b)
            print(resultado)
            limpiar()
        elif opcion == "dividir":
            a = int(input("dame el primer numero: "))
            b = int(input("dame el segundo numero: "))
            resultado =  division(a, b)
            print(resultado)
            limpiar()
        elif opcion == "salir":
            salir = False
def limpiar():
    input("presione enter para volver al menu")
    os.system("clear")
menu()
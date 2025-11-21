"""" 2. Ejercicios para el tipo de dato float (decimal)
Empresa: "AquaPure" — Purificadora de agua
Situación:
El laboratorio debe registrar la cantidad de litros purificados en distintos tanques.
Ejercicio:
Pide al usuario:
Litros purificados en el tanque A
 
 
Litros purificados en el tanque B
 
 
Objetivo:
Calcular la producción total con decimales. """

tanque_A = input("Ingrese los litros purificados en el tanque A: ")
tanque_A = float(tanque_A)

tanque_B = input("Ingrese los litros purificados en el tanque B: ")
tanque_B = float(tanque_B)

produccion_total = tanque_A + tanque_B
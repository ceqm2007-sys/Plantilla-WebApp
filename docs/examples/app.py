
"""# Este es un comentario simple que saluda al usuario pr su nombre.
# Paso 1: solicitar el nombre al usuario.
nombre = input("¿Cual es tu nombre? ")
#Imprimir un saludo personalizado
print("Hola, " + nombre + "!")"""


"""# Ejercicio 2: Calcular el área de un circulo
# Este es un programa simple que calcula el area de un círculo.
# Paso 1:  Solicitar el radio al usuario.
radio = float(input("ingrese el radio del circulo: "))
# Paso 2: solicitar el área
area = 3.14159 * radio **2
# Pao 3: Imprimir el resultado
print("El área del circulo es ", area)"""


"""# Ejercicio 3: Calcular el promedio de tres números
# Este es un programa simple que calcula el promedio de tres números.
# Paso 1: Solicitar los tres numeros al usuario
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))
num3 = float(input("Ingrese el tercer numero: "))
# Paso 2: Imprimir el resultado
promedio = (num1 + num2 + num3)/ 3
# Paso 3: Imprimir el resultado
print("El promedio de los tres numeros es: ", promedio)"""

# Respuesta del ejercicio 3:
# Primer número: 25.5
# Segundo número: 12.3
# Tercer numero: 18


"""HorasTrabajadas = 104
CostoPorHora = 15.90
# Programacion secuencial #
Este programa calcula el sueldo mensual de un trabajador, en base a las horas trabajadas y el costo por hora.

horas_trabajadas = int(input("Ingrese el número de horas trabajadas: "))
costo_Por_hora = float(input("Ingrese el costo por hora: "))
sueldo_mensual = horas_trabajadas * costo_Por_hora
print("El sueldo mensual es:", sueldo_mensual)"""

"""from modulo_clear import limpiar_pantalla
# Ejercicio 4: Calcular el sueldo mensual de un trabajador

sueldo = float(input("Ingrese el sueldo de la persona: "))
if sueldo > 3000:
    print("La persona debe abonar impuestos sobre la renta. ")
else:
    print("La persona no debe abonar impuestos sobre la renta. ")
    
input("Presione Enter para continuar...")
limpiar_pantalla()"""


#Ejercicio 5: 


nota1 = float(input("Ingresa la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))
promedio = (nota1 + nota2 + nota3) / 3

if promedio >=7:
    print("Promocionado")
else:
    if promedio >= 4 and promedio < 7:
        print("Regular")
    else:
        print("Reprobado")clear()
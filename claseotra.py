"""a = 10
b = 10
if (a == b):
    print("correcto amigo")

else:
    print("error amigo")"""

#pedir la edad de una persona he imprimir si es mayor o menor de edad 

"""edad = int(input("ingrese su edad: "))
if (edad >= 18):
    print("es mayor de edad")
else:
    print("es menor de edad")"""

#con 3 variables y tres condicionales

"""a = 10
b = 10
c = 10

if (a == b):
    if (b == c):
        print("los 3 numeros son iguales")
    else:
        print("a y b son iguales pero c es distinta")
else:
    print("a y b no son iguales")"""

#ingrese el usuario y la contraseña: si el usuario es admin y si la contraseña es 1234... consedido y si no contraseña incorrecta y si el susuario no es.. usuario incorrecto

"""user = str(input("ingrese el usuario: "))
pasword = str(input("ingrese la contraseña: "))

if (user == "cerafino"):
    if (pasword == "shupemos"):
        print("acceso correcto")
    else:
        print("contraseña incorrecta")
else:
    print("usuario incorrecto")"""

# ingresar una nota por teclado , preguntras si la nota es mayor igual 18 es excelete, mayor o igual a 14 aprovado, mayor igual a 10 necesitas mejorar y si no ... reprobado  

alumno = float(input("ingrese la nota del estudiante: "))

if (alumno >= 90):
    print("excelente aprobado")
elif (alumno >= 80):
    print("aprobado")
elif (alumno >= 70):
    print("necesitas mejorar")
else:
    print("reprobado")

# Bacterias resistentes a antibióticos, son resistentes cuando el crecimiento es mayor o igual a 50u, es posible que desarollen resistencia cuando el crecimiento es mayor o igual a 30u y no tienen resistencia cuando el crecimiento es menor o igual a 10u.

"""bacteria = int(input("ingrese el valor: "))

if (bacteria >= 50):
    print("la bacteria es resistente")
elif (bacteria >= 30):
    print("es posible que genere resistemcia")
elif (bacteria <= 10):
    print("no tiene resistemcia")
else:
    print("salud")"""

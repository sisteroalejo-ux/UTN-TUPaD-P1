print("Hola mundo")
#numero 2
nombre= "ALEJO"
print(f"tu nombre es{nombre} HOLA {nombre}!")
#numero 3
nombre= "Alejo"
apellido= "Sisteró"
edad= "23 años"
lugarderesidencia="Mendoza"
print(f"Soy {nombre} {apellido},tengo{edad} y vivo en {lugarderesidencia}")
#numero 4
radio=float(input("ingresa el radio del circulo:"))
area=math.pi * radio ** 2
perimetro= 2*math.pi*radio
print (f"Area:{area}")
print(f"perimetro:{perimetro}")
#numero 5
segundos= int(input("ingresa la cantidad de segundos"))
horas= segundos/3600
print(f"Equivale a{horas}horas")
#numero 6
numero=int(input("Ingrese el número"))
for i in range(1,10):
    print(f"{numero}por{i} es igual a {numero*i}")
#numero 7
numero1=int(input("ingrese el primer número(distinto de 0)"))
numero2=int(input("ingrese el segundo número(distinto de 0)"))
print(f"La suma es:{numero1+numero2}")
print(f"La resta es:{numero1-numero2}")
print(f"La multiplicación:{numero1*numero2}")
print(f"La división es:{numero1/numero2}")
#numero 8
altura=float(input("altura"))
peso=float(input("peso"))
imc= peso/altura**2
print(f"su masa corporal es de:{imc}")
#numero 9
temperatura=float(input("ingrese su temperatura en celsius"))
fahrenheit = (temperatura * 9/5) + 32
print(f"La temperatura en fahrenheit es :{fahrenheit}")
#numero 10 
num1=float(input("ingrese el primer número"))
num2=float(input("ingrese el segundo número"))
num3=float(input("ingrese el tercer número"))
promedio = (num1 + num2 + num3) / 3
print(f"el promedio de los numeros es de:{promedio}")
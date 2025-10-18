numero = float(input("Digite un número: "))
if numero > 0:
        print("El numero es positivo")
elif numero < 0:
        print("El numero es negativo")
else: print("El numero es cero")

if numero !=0:
        if numero % 2 == 0:
                print("El numero es par")
        else: print("El numero es impar") 

a = float(input("Digite el primer número: "))
b = float(input("Digite el segundo número: "))
c = float(input("Digite el tercer número: "))
if a > b and a > c:
    print("El mayor es:", a)
elif b > c:
    print("El mayor es:", b)
else:
    print("El mayor es:", c)
    
    año = int(input("Digite un año: "))
if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
    print("El año es bisiesto")
else:
    print("El año no es bisiesto")
    
    letra = input("Digite una letra: ").lower()
if letra in ['a', 'e', 'i', 'o', 'u']:
    print("Es una vocal")
else:
    print("Es una consonante")


num = int(input("Digite un número: "))
if num > 1:
    es_primo = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            es_primo = False
            break
    if es_primo:
        print("El número es primo")
    else:
        print("El número no es primo")
else:
    print("El número no es primo")


import datetime
año = int(input("Digite su año de nacimiento: "))
año_actual = datetime.datetime.now().year
if año > 1900 and año < año_actual:
    print("Año de nacimiento válido")
else:
    print("Año de nacimiento no válido")


n = int(input("Digite un número: "))
if n % 5 == 0 and n % 7 == 0:
    print("El número es múltiplo de 5 y de 7")
else:
    print("El número no es múltiplo de 5 y 7")

nota = int(input("Digite la calificación (0-100): "))
if nota >= 90:
    print("Calificación: A")
elif nota >= 80:
    print("Calificación: B")
elif nota >= 70:
    print("Calificación: C")
elif nota >= 60:
    print("Calificación: D")
else:
    print("Calificación: F")

precio = float(input("Digite el precio del artículo: "))
descuento = float(input("Digite el porcentaje de descuento: "))
precio_final = precio - (precio * descuento / 100)
print("El precio después del descuento es:", precio_final)

i = 1
while i <= 20:
    print(i)
    i += 1

n = int(input("Digite un número: "))
i = 1
while i <= n:
    print(i)
    i += 1

suma = 0
num = float(input("Digite un número positivo (o negativo para detener): "))
while num >= 0:
    suma += num
    num = float(input("Digite otro número positivo (o negativo para detener): "))
print("La suma total es:", suma)

n = int(input("Digite hasta qué número desea la serie Fibonacci: "))
a, b = 0, 1
while a <= n:
    print(a)
    a, b = b, a + b

suma = 0
while suma <= 100:
    num = float(input("Digite un número: "))
    suma += num
print("La suma total es:", suma)

n = int(input("Digite un número: "))
i = 2
while i <= n:
    print(i)
    i += 2

contador = 0
suma = 0
num = float(input("Digite un número (0 para terminar): "))
while num != 0:
    suma += num
    contador += 1
    num = float(input("Digite un número (0 para terminar): "))
if contador > 0:
    print("La media es:", suma / contador)
else:
    print("No se ingresaron números.")

num = float(input("Digite un número (0 para salir): "))
while num != 0:
    print("Ingresó:", num)
    num = float(input("Digite otro número (0 para salir): "))
print("Fin del programa.")

i = 1
while i <= 10:
    print(i, "->", i**2)
    i += 1

i = 1
producto = 1
while i <= 10:
    producto *= i
    i += 1
print("El producto de los primeros 10 números naturales es:", producto)


for i in range(2, 21, 2):
    print(i)

n = int(input("Digite un número: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

n = int(input("Digite un número entero positivo: "))
suma = 0
for i in range(2, n + 1, 2):
    suma += i
print("La suma de los números pares es:", suma)

n = int(input("Digite un número: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print("El factorial es:", fact)

for num in range(2, 51):
    primo = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            primo = False
            break
    if primo:
        print(num)

n = int(input("Digite cuántos términos desea: "))
suma = 0
for i in range(1, n + 1):
    suma += i
    print(suma)

a, b = 0, 1
for _ in range(10):
    print(a)
    a, b = b, a + b

suma = 0
for i in range(1, 101):
    suma += i
print("La suma de los primeros 100 números naturales es:", suma)

n = int(input("Digite un número: "))
for i in range(1, n + 1):
    if n % i == 0:
        print(i)

contador = 0
num = 2
while contador < 10:
    primo = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            primo = False
            break
    if primo:
        print(num)
        contador += 1
    num += 1
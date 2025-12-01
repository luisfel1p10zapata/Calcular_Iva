# 0. Función que recibe tres números y devuelve su suma.
def sumar_tres(a, b, c):
    return a + b + c
print("Suma de tres números:", sumar_tres(1, 2, 3))


# 1. Función que pide tres números al usuario y devuelve su suma.
def sumar_tres_usuario():
    a = float(input("Ingrese primer número: "))
    b = float(input("Ingrese segundo número: "))
    c = float(input("Ingrese tercer número: "))
    return a + b + c
print("Suma ingresada por el usuario:", sumar_tres_usuario())


# 2. Función que recibe los gastos de pasajes de 6 días y calcula el total.
def total_pasajes(gastos1, gastos2, gastos3, gastos4, gastos5, gastos6):
    return gastos1 + gastos2 + gastos3 + gastos4 + gastos5 + gastos6
print("Total de pasajes:", total_pasajes(2500, 2500, 5000, 5000, 3000, 2000))


# 3. Función que calcula el total de una venta según precio y cantidad.
def total_venta(precio, cantidad):
    return precio * cantidad
print("Total de la venta:", total_venta(1500, 4))


# 4. Función que calcula la ganancia entre costo y precio de venta.
def ganancia(costo, precio_venta):
    return precio_venta - costo
print("Ganancia obtenida:", ganancia(800, 1200))


# 5. Función que calcula el total a pagar en una nómina si el empleado está activo.
def total_nomina(valor_hora,Cantidad_horas, Deduccion_fondo, Deduccion_otras, activo):
    if activo:
        return (valor_hora * Cantidad_horas) - (Deduccion_fondo + Deduccion_otras)
    else:
        return 0
print("Total a pagar nómina:", total_nomina(20000, 8, 3000, 1000, True))


# 6. Función que calcula el precio con descuento aplicado.
def precio_descuento(precio, porcentaje):
    return precio - (precio * porcentaje / 100)
print("Precio con descuento:", precio_descuento(1000, 10))


# 7. Función que calcula el saldo final del inventario.
def saldo_inventario(saldo_inicial,Cantidades_compradas, Cantidades_vendidas,Cantidades_bajas):
    return saldo_inicial + Cantidades_compradas - Cantidades_vendidas - Cantidades_bajas
print("Saldo final del inventario:", saldo_inventario(100, 50, 30, 20))

## 8>Llamar un mensaje cada que se requiera

def llamada(mensaje):
    print("Cordial saludo")
    print("Bienvenido")
    print(mensaje)

opcion:int = int(input("Ingrese una opción...Entre 1 y 3: "))

if opcion == 1:
    llamada('Elegiste la opción 1')
elif opcion == 2:
    llamada('Elegiste la opción 2')
elif opcion == 3:
    llamada('Elegiste la opción 3')
else:
    print('La Opción no es correcta')

#9 Decir si alguien es alto, dependiendo de la altura

def calcularAltura():
    altura = int(input("Ingresa tu altura en metros: "))

    if altura >= 190:
        print("Eres alto")
    else:
        print("Eres bajito")

calcularAltura()


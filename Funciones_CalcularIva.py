#Crea una función sin parámetros ni retorno.
def saludar_usuario():
    print("Hola, usuario bienvenido a mi aplicación.")
saludar_usuario()

#Crea una función con parámetros pero sin retorno:
def saludar_usuario(nombre):
    print(f"¡Hola, {nombre}! Bienvenido a la aplicación.")
saludar_usuario("Luis")

#Crea una función en Python llamada calcular_iva:
def calcular_iva(precio):
    return precio * 0.19
print("IVA es:", calcular_iva(1000))

# Crea un programa en Python que calcule el valor del IVA (Impuesto al Valor Agregado) de una compra.
subtotal= float(input("Ingrese el subtotal de la compra: "))

def calcular_iva(subtotal):
    iva = subtotal * 0.19
    return iva
print("El valor del IVA es:", calcular_iva(subtotal))

#Calcular ventas con varios parámetros y retorno
subtotal = float(input("Ingrese el subtotal de la compra: "))
iva = subtotal * 0.19

def calcular_total(subtotal, iva):
    return subtotal + iva
1
print(f"El total a pagar es: {calcular_total(subtotal, iva)}")

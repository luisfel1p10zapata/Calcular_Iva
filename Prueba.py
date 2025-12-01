from datetime import date, datetime
import time

#Definir Variables
Ventas_Medellin: float = (input("Ingrese las ventas de Medellin: "))
Ventas_Bogota: float = (input("Ingrese las ventas de Bogota: "))
Ventas_Cali: float = (input("Ingrese las ventas de Cali: "))

#Mostrar la fecha actual en diferentes formatos

#Forma 1
fecha_Actual1= date.today()
print("Fecha Actual:", fecha_Actual1.strftime("%Y/%m/%d"))

#Forma 2
fecha_Actual2= date.today()
print("Fecha Actual:", fecha_Actual2.strftime("%d/%m/%Y"))

#Forma 3
fecha_Actual3= datetime.now()
print("Fecha Actual:", fecha_Actual3.strftime("%Y/%m/%d %H:%M"))

#Sumar (Ventas)
total_Ventas = int(Ventas_Medellin) + int(Ventas_Bogota) + int(Ventas_Cali)
promedio = total_Ventas / 3

a=Ventas_Medellin
b=Ventas_Bogota
c=Ventas_Cali

#Imprimir los resultados
time.sleep(2)  # Pausa de 2 segundos antes de mostrar los resultados

print("")
print("----------------------Resumen de Ventas--------------------")
print(f"Ventas en Medellin: {Ventas_Medellin}") #f para formatear cadenas
print(f"Ventas en Bogota: {Ventas_Bogota}")
print(f"Ventas en Cali: {Ventas_Cali}")
print(("Su total de Ventas es:"),total_Ventas)
print(f"El Promedio de Ventas es: {promedio:.1f}") #:.1f para redondear a 1 decimal
print(("Venta Mayor:"), max(Ventas_Medellin, Ventas_Bogota, Ventas_Cali))
print(("Venta Menor:"), min(Ventas_Medellin, Ventas_Bogota, Ventas_Cali))

#Encontrar la venta mayor
if a > b and a > c:
    mayor = a
    print("La ciudad con mayor venta es Medellin con:",mayor)
elif b > a and b > c:
    mayor = b
    print("La ciudad con mayor venta es Bogota con:",mayor)
else:
    mayor = c
    print("La ciudad con mayor venta es Cali con:",mayor)

#Encontrar la venta menor
if a < b and a < c:
    menor = a
    print("La ciudad con menor venta es Medellin con:",menor)
elif b < a and b < c:
    menor = b
    print("La ciudad con menor venta es Bogota con:",menor)
else:
    menor = c
    print("La ciudad con menor venta es Cali con:",menor)
    
print("-----------------------------------------------------------")

#imprimir un mensaje de despedida
print("Gracias por usar nuestro sistema de ventas. Vuelva pronto!!")
print("")


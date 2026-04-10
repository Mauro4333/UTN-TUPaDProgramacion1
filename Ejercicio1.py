#Requisitos:
#1. Pedir nombre del cliente (solo letras, validar con .isalpha() en while).
#2. Pedir cantidad de productos a comprar (número entero positivo, validar con .isdigit() en while).
#3. Por cada producto (usar for):
#Pedir precio (entero, validar .isdigit()).
#Pedir si tiene descuento S/N (validar con while, aceptar s o n en cualquier mayuscula/minuscula).
#Si tiene descuento: aplicar 10% al precio de ese producto.
#4. Al final mostrar:
# Total sin descuentos
# Total con descuentos
# Ahorro total
# Promedio por producto (usar float y formatear con :.2f, ejem:
#x = 3.14159
#print(f"{x:.2f}"))
#Validaciones obligatorias
#• Sin try/except.
#• No aceptar vacío en nombre (si queda vacío, es error).
#• Cantidad > 0 (si ingresa 0, volver a pedir).
cliente = input("Ingrese su nombre").strip()
while cliente == "" or cliente.replace(" ", "").isalpha() == False:
    print("solo se permiten letras y no puede estar vacio")
    cliente = input("Ingrese su nombre").strip()

cantidad = input("Ingrese la cantidad de productos que desea comprar").strip()
while cantidad.isdigit() == False or int(cantidad) == 0:
    print("solo numeros enteros positivos mayores a 0")
    cantidad = input("Ingrese la cantidad de productos que desea comprar").strip()
cantidad = int(cantidad)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(cantidad):
    print(f"Producto {i+1}")
    
    precio = input("Ingrese el precio del producto ").strip()
    while precio == "" or not precio.isdigit() or int(precio) <= 0:
        print("ingrese un numero mayor a 0")
        precio = input("Ingrese el precio del producto: ").strip()
    precio = int(precio)

    total_sin_descuento += precio

    descuento = input("¿Tiene descuento? (S/N) ").strip().lower()
    while descuento != "s" and descuento != "n":
        print("Ingrese solo S o N")
        descuento = input("¿Tiene descuento? (S/N) ").strip().lower()

    if descuento == "s":
        precio_con_descuento = precio * 0.9
    else:
        precio_con_descuento = precio

    total_con_descuento += precio_con_descuento

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print (f"cliente: {cliente}")
print(f"Total sin descuentos {total_sin_descuento}")
print(f"Total con descuentos {total_con_descuento:.2f}")
print(f"Ahorro total {ahorro:.2f}")
print(f"Promedio por producto {promedio:.2f}")
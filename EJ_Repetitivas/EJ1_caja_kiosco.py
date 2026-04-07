total_sin_descuento = 0
total_descuento = 0
promedio_prod = 0
ahorro = 0


while True: 
    nombre_cliente = input("Ingrese su nombre: ").capitalize()

    if nombre_cliente.isalpha() and nombre_cliente != "":
        break
    else:
        print("ERROR (Solo debe contener letras y/o no puede estar vacío)")
    print()

while True:
    cant_productos = input("Ingrese la cantidad de productos que va a llevar: ")

    if cant_productos.isdigit() and int(cant_productos) > 0 and cant_productos != "": 
        break
    else:
        print("ERROR (Solo debe ingresar números enteros mayores a 0 y/o no puede estar vacío)")
    print()

print(f"Cliente: {nombre_cliente}")
print(f"Cantidad de productos: {cant_productos}")

for i in range(int(cant_productos)):
    while True:
        precio_producto = input(f"Ingrese el precio del producto {i+1}: ")
        
        if precio_producto.isdigit() and precio_producto != "":
            break
        else:
            print("ERROR (Solo debe ingresar números enteros positivos y/o no puede estar vacío)")

    precio_producto_num= int(precio_producto)
    total_sin_descuento += precio_producto_num 

    while True:
        opcion = input(f"El producto {i+1} tiene descuento? S/N: ").lower()

        if opcion == "s" or opcion == "n":
            break
        else:
            print("ERROR (Debe ingresar S o N)")

    if opcion == "s": 
        precio_final = precio_producto_num*0.9
    else:
        precio_final = precio_producto_num

    total_descuento+= precio_final
    
    print(f"Producto {i+1} - Precio: {precio_final}  Descuento (S/N) : {opcion}")
    print()

cant_productos_num = int(cant_productos)
promedio_prod = (total_descuento/cant_productos_num)


print()
print("-"*50)
print("TICKET FINAL")
print("-"*50)
print()
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_descuento:.2f}")
print(f"Ahorro: ${total_sin_descuento-total_descuento}")
print(f"Promedio por producto: ${promedio_prod:.2f}")
# Nomrbre del estudiante: LibnY Andres Turmeque Umaña
# Grupo:213022_1127
# Programa: Ingenieria en sistema
# Codigo Fuente: Autorìa Propia 
# PROBLEMA 2: PROMOCIONES DE UN RESTAURANTE

# Matriz con la informacion de los productos
menu = [
    ["Hamburguesa", "Comidas rapidas", 25000],
    ["Pizza familiar", "Pizzas", 45000],
    ["Perro caliente", "Comidas rapidas", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Salchipapa especial", "Comidas rapidas", 30000],
    ["Malteada", "Bebidas", 15000]
]

# Condiciones de la promocion
categoria_objetivo = "Comidas rapidas"
umbral = 20000
descuento = 0.15


# Funcion para validar los datos de cada producto
def validar_producto(producto):

    if len(producto) != 3:
        raise ValueError("El producto debe tener nombre, categoria y precio.")

    nombre, categoria, precio = producto

    if not isinstance(nombre, str) or not nombre.strip():
        raise ValueError("El nombre del producto no es valido.")

    if not isinstance(categoria, str) or not categoria.strip():
        raise ValueError("La categoria del producto no es valida.")

    if isinstance(precio, bool) or not isinstance(precio, (int, float)):
        raise ValueError("El precio debe ser numerico.")

    if precio <= 0:
        raise ValueError("El precio debe ser mayor que cero.")


# Funcion para calcular el precio final
def calcular_precio_final(producto):

    validar_producto(producto)

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    if (categoria.strip().casefold() == categoria_objetivo.casefold()
            and precio_base > umbral):

        precio_final = round(precio_base * (1 - descuento))
        promocion = "15% de descuento aplicado"

    else:
        precio_final = precio_base
        promocion = "Sin descuento"

    return precio_final, promocion


# Mostrar los resultados
print("============================================")
print("       PROMOCIONES DEL RESTAURANTE")
print("============================================")

productos_con_descuento = 0

for producto in menu:

    try:
        nombre = producto[0]
        precio_base = producto[2]

        precio_final, promocion = calcular_precio_final(producto)

        print("\nProducto:", nombre)
        print("Precio base: $", format(precio_base, ","))
        print("Precio final: $", format(precio_final, ","))
        print("Promocion:", promocion)

        if precio_final < precio_base:
            productos_con_descuento += 1

        print("--------------------------------------------")

    except (ValueError, TypeError) as error:
        print("Error en el producto:", error)

print("\n============================================")
print("RESUMEN DE LA PROMOCION")
print("Productos con descuento:", productos_con_descuento)
print("============================================")

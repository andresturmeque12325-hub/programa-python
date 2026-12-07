
# PROBLEMA 2: PROMOCIONES DE UN RESTAURANTE

# Matriz con la informacion de los productos
menu = [
    ["Hamburguesa", "Comidas rapidas", 25000],
    ["Pizza familiar", "Pizzas", 45000],
    ["Perro caliente", "Comidas rapidas", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Lasagna", "Pastas", 32000],
    ["Malteada", "Bebidas", 15000]
]

# Condiciones de la promocion
categoria_objetivo = "Comidas rapidas"
umbral = 20000
descuento = 0.15


# Funcion para calcular el precio final
def calcular_precio_final(producto):
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados
print("========================================")
print("       PROMOCIONES DEL RESTAURANTE")
print("========================================")

for producto in menu:
    nombre = producto[0]
    precio_base = producto[2]

    precio_final = calcular_precio_final(producto)

    print("\nProducto:", nombre)
    print("Precio base: $", format(precio_base, ","))
    print("Precio final: $", format(precio_final, ","))
    
    if precio_final < precio_base:
        print("Promocion aplicada: 15% de descuento")
    else:
        print("Promocion aplicada: No")
        
    print("----------------------------------------")


print("\n============================================")
print("RESUMEN DE LA PROMOCION")
print("Productos con descuento:", productos_con_descuento)
print("============================================")

productos = [
    ["Hamburguesa", "Comidas", 20000],
    ["Pizza", "Comidas", 25000],
    ["Jugo natural", "Bebidas", 12000],
    ["Limonada", "Bebidas", 8000],
    ["Postre", "Postres", 15000],
    ["Helado", "Postres", 7000]
]

categoria_objetivo = int(input("Ingrese la categoría objetivo (1: Comidas, 2: Bebidas, 3: Postres): "))
if categoria_objetivo == 1:
    categoria_objetivo = "Comidas"
elif categoria_objetivo == 2:
    categoria_objetivo = "Bebidas"
elif categoria_objetivo == 3:
    categoria_objetivo = "Postres"

umbral = int(input("Ingrese el umbral de precio: "))
umbral = umbral if umbral > 0 else 10000

def calcular_precio(precio, categoria, categoria_objetivo, umbral):

    if categoria == categoria_objetivo and precio > umbral:
        precio_final = precio - (precio * 0.15)
    else:
        precio_final = precio

    return precio_final


def mostrar_productos(productos):

    for producto in productos:

        precio_final = calcular_precio(
            producto[2],
            producto[1],
            categoria_objetivo,
            umbral
        )

        print("Producto:", producto[0])
        print("Precio base:", producto[2])
        print("Precio final:", int(precio_final))
        print("-------------------")


mostrar_productos(productos)

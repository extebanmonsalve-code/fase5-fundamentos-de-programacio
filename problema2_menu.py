def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto del menú.
    Aplica un 15 % de descuento si pertenece a la categoría objetivo
    y su precio base es estrictamente mayor al umbral establecido.
    """
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        return precio_base - descuento
    else:
        return precio_base


def generar_reporte_menu(matriz_menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú, calcula el precio final de cada producto
    y muestra un informe detallado en consola.
    """
    print("=" * 72)
    print("               REPORTE DE PROMOCIONES DEL MENÚ")
    print(f"   Promoción: 15% DCTO en '{categoria_objetivo}' mayores a ${umbral_precio:,.0f}")
    print("=" * 72)
    print(f"{'PRODUCTO':<28} | {'CATEGORÍA':<14} | {'BASE':>10} | {'FINAL':>10}")
    print("-" * 72)

    for producto in matriz_menu:
        # Desempaquetamos los datos según el formato: [Nombre, Categoría, Precio base]
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # Llamamos a la función modular
        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral_precio
        )

        print(f"{nombre:<28} | {categoria:<14} | ${precio_base:>9,.0f} | ${precio_final:>9,.0f}")

    print("=" * 72)


# --- BLOQUE PRINCIPAL ---
if __name__ == "__main__":
    # Matriz con 7 productos (supera el mínimo de 6 exigido) de diferentes categorías
    # Formato: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja Paisa", "Plato Fuerte", 38000],
        ["Limonada de Coco", "Bebida", 12000],
        ["Churrasco Argentino", "Plato Fuerte", 45000],
        ["Pasta Carbonara", "Plato Fuerte", 28000],
        ["Cheesecake de Maracuyá", "Postre", 15000],
        ["Empanadas de Carne x4", "Entrada", 14000],
        ["Salmón a la Plancha", "Plato Fuerte", 42000],
    ]

    # Parámetros de la promoción (puedes ajustarlos si deseas)
    CATEGORIA_PROMO = "Plato Fuerte"
    UMBRAL_MINIMO = 30000

    # Ejecución del programa
    generar_reporte_menu(menu_restaurante, CATEGORIA_PROMO, UMBRAL_MINIMO)

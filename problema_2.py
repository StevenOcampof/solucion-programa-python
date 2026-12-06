# 1. Matriz del menú: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Hamburguesa Clásica", "Platos Fuertes", 25000],
    ["Ensalada César", "Entradas", 18000],
    ["Salmón a la Parrilla", "Platos Fuertes", 45000],
    ["Limonada Natural", "Bebidas", 7000],
    ["Lomo de Res", "Platos Fuertes", 38000],
    ["Tiramisú", "Postres", 15000],
    ["Pasta Alfredo", "Platos Fuertes", 30000]
]

# Parámetros de la promoción
CATEGORIA_OBJETIVO = "Platos Fuertes"
UMBRAL_PRECIO = 30000
PORCENTAJE_DESCUENTO = 0.15


# 2. Módulo (función) para calcular el precio final
def calcular_precio_final(producto, categoria_objetivo, umbral):
    nombre, categoria, precio_base = producto

    # 3. Lógica de negocio: categoría objetivo Y precio estrictamente mayor al umbral
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        return precio_base - descuento
    
    return float(precio_base)


# 4. Ejecución y Salida
print(f"Promoción: 15% de descuento en '{CATEGORIA_OBJETIVO}' mayores a ${UMBRAL_PRECIO:,.0f}\n")
print(f"{'PRODUCTO':<25} | {'PRECIO BASE':<14} | {'PRECIO FINAL':<14}")
print("-" * 59)

for item in menu:
    nombre = item[0]
    precio_base = item[2]
    precio_final = calcular_precio_final(item, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)
    
    print(f"{nombre:<25} | ${precio_base:>11,.2f} | ${precio_final:>11,.2f}")
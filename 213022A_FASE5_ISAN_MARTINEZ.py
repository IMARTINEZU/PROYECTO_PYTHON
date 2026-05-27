
menu = [
    ["Bandeja Paisa",     "Plato Fuerte",  28000],
    ["Ajiaco",            "Plato Fuerte",  22000],
    ["Limonada de Coco",  "Bebida",        8000 ],
    ["Jugo de Mango",     "Bebida",        6000 ],
    ["Torta de Chocolate","Postre",        12000],
    ["Arroz con Leche",   "Postre",        9000 ],
    ["Churrasco",         "Plato Fuerte",  35000],
    ["Agua Mineral",      "Bebida",        4000 ],
]
 
CATEGORIA_OBJETIVO = "Plato Fuerte"
UMBRAL_PRECIO      = 20000
DESCUENTO          = 0.15
 
def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return precio_base * (1 - DESCUENTO)
    else:
        return precio_base
 

def generar_informe(menu):
    print("=" * 62)
    print("        MENÚ DEL RESTAURANTE – PROMOCIÓN APLICADA")
    print(f"   Descuento: 15% en '{CATEGORIA_OBJETIVO}' con precio > ${UMBRAL_PRECIO:,}")
    print("=" * 62)
    print(f"{'Producto':<22} {'Categoría':<15} {'Precio Base':>11} {'Precio Final':>12}")
    print("-" * 62)
 
    for producto in menu:
        nombre      = producto[0]
        categoria   = producto[1]
        precio_base = producto[2]
        precio_final = calcular_precio_final(categoria, precio_base)
        descuento_aplicado = "✔ -15%" if precio_final < precio_base else ""
        print(f"{nombre:<22} {categoria:<15} ${precio_base:>9,} ${precio_final:>10,.0f}  {descuento_aplicado}")
 
    print("=" * 62)

generar_informe(menu)
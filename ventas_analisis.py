ventas = [
    {"fecha": "2024-01-01", "producto": "Laptop", "cantidad": 3, "precio": 999.99},
    {"fecha": "2024-01-01", "producto": "Mouse", "cantidad": 10, "precio": 29.99},
    {"fecha": "2024-01-02", "producto": "Laptop", "cantidad": 2, "precio": 999.99},
    {"fecha": "2024-01-02", "producto": "Teclado", "cantidad": 5, "precio": 59.99},
    {"fecha": "2024-01-03", "producto": "Mouse", "cantidad": 8, "precio": 29.99},
    {"fecha": "2024-01-03", "producto": "Teclado", "cantidad": 3, "precio": 59.99},
    {"fecha": "2024-01-04", "producto": "Laptop", "cantidad": 1, "precio": 999.99},
    {"fecha": "2024-01-04", "producto": "Mouse", "cantidad": 15, "precio": 29.99},
]

print("=== LISTA DE VENTAS ORIGINAL ===")
for venta in ventas:
    print(venta)
ingresos_totales = 0
for venta in ventas:
    ingresos_totales += venta["cantidad"] * venta["precio"]

print("\n=== INGRESOS TOTALES ===")
print("$", round(ingresos_totales, 2))
ventas_por_producto = {}
for venta in ventas:
    producto = venta["producto"]
    if producto in ventas_por_producto:
        ventas_por_producto[producto] += venta["cantidad"]
    else:
        ventas_por_producto[producto] = venta["cantidad"]

producto_mas_vendido = max(ventas_por_producto, key=ventas_por_producto.get)

print("\n=== VENTAS POR PRODUCTO ===")
for producto, cantidad in ventas_por_producto.items():
    print(producto + ": " + str(cantidad) + " unidades")

print("\n=== PRODUCTO MÁS VENDIDO ===")
print(producto_mas_vendido + ": " + str(ventas_por_producto[producto_mas_vendido]) + " unidades")

precios_por_producto = {}
for venta in ventas:
    producto = venta["producto"]
    ingreso_venta = venta["cantidad"] * venta["precio"]
    if producto in precios_por_producto:
        precios_por_producto[producto] = (
            precios_por_producto[producto][0] + ingreso_venta,
            precios_por_producto[producto][1] + venta["cantidad"]
        )
    else:
        precios_por_producto[producto] = (ingreso_venta, venta["cantidad"])

print("\n=== PRECIO PROMEDIO POR PRODUCTO ===")
for producto, tupla in precios_por_producto.items():
    promedio = tupla[0] / tupla[1]
    print(producto + ": $" + str(round(promedio, 2)))
ingresos_por_dia = {}
for venta in ventas:
    fecha = venta["fecha"]
    ingreso_venta = venta["cantidad"] * venta["precio"]
    if fecha in ingresos_por_dia:
        ingresos_por_dia[fecha] += ingreso_venta
    else:
        ingresos_por_dia[fecha] = ingreso_venta

print("\n=== INGRESOS TOTALES POR DÍA ===")
for fecha, ingreso in ingresos_por_dia.items():
    print(fecha + ": $" + str(round(ingreso, 2)))
resumen_ventas = {}
for producto in ventas_por_producto:
    cantidad_total = ventas_por_producto[producto]
    ingresos_producto = precios_por_producto[producto][0]
    precio_promedio = ingresos_producto / cantidad_total
    resumen_ventas[producto] = {
        "cantidad_total": cantidad_total,
        "ingresos_totales": round(ingresos_producto, 2),
        "precio_promedio": round(precio_promedio, 2)
    }

print("\n=== RESUMEN DE VENTAS POR PRODUCTO ===")
for producto, resumen in resumen_ventas.items():
    print("\n" + producto + ":")
    print("  Cantidad total vendida: " + str(resumen["cantidad_total"]))
    print("  Ingresos totales: $" + str(resumen["ingresos_totales"]))
    print("  Precio promedio: $" + str(resumen["precio_promedio"]))
    
# Módulo de Gestión de Inventario - EcoStock v1.0

inventario = [
    {"nombre": "Yogurt de Frutilla", "precio": 500, "cantidad": 10, "descuento": 5, "vencimiento": "2026-12-31"},
    {"nombre": "Leche Entera", "precio": 1000, "cantidad": 5, "descuento": 10, "vencimiento": "2026-08-15"}
]

def registrar_producto():
    print("\n--- Formulario de Ingreso de Producto ---")
    nombre = input("Nombre: ")
    precio = int(input("Precio unitario: "))
    cantidad = int(input("Cantidad: "))
    descuento = int(input("Descuento: "))
    fecha_vencimiento = input("Fecha de vencimiento (AAAA-MM-DD): ")
    
    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad,
        "descuento": descuento,
        "vencimiento": fecha_vencimiento
    }
    inventario.append(producto)
    print("Producto registrado exitosamente en el inventario.")

def calcular_valor_stock():
    print("\n--- Cálculo de Valor General de Stock ---")
    precio = float(input("Ingrese precio del artículo: "))
    cantidad = float(input("Ingrese cantidad disponible: "))
    descuento = float(input("Ingrese descuento aplicable: "))
    
    # Aplicación directa de la fórmula del requerimiento
    total = (precio * cantidad) - descuento
    
    print(f"El valor total calculado es: ${total}")

def eliminar_registro(rol_usuario):
    print("\n--- Eliminar Registro del Sistema ---")
    nombre_producto = input("Ingrese el nombre del producto a eliminar: ")
    
    encontrado = False
    for item in inventario:
        if item["nombre"].lower() == nombre_producto.lower():
            inventario.remove(item)
            encontrado = True
            print(f"Operación exitosa: El usuario con rol '{rol_usuario}' eliminó el registro de '{nombre_producto}'.")
            break
            
    if not encontrado:
        print("El producto especificado no existe en el inventario.")

def mostrar_inventario():
    print("\n--- Registros Actuales en Sistema ---")
    if not inventario:
        print("No hay productos en el inventario.")
    for i, item in enumerate(inventario, start=1):
        print(f"[{i}] {item['nombre']} | Precio: ${item['precio']} | Stock: {item['cantidad']} | Desc: {item['descuento']} | Vence: {item['vencimiento']}")

def iniciar_sistema():
    print("==========================================")
    print("       SISTEMA DE CONTROL ECOSTOCK        ")
    print("==========================================")
    
    # Control de acceso inicial por rol
    rol = input("Ingrese su rol de usuario (Administrador / Bodeguero): ").strip()
    
    while True:
        print("\n--- MENÚ DE OPERACIONES ---")
        print("1. Registrar nuevo producto")
        print("2. Calcular valor de stock")
        print("3. Eliminar registro de producto")
        print("4. Ver inventario disponible")
        print("5. Cerrar sesión")
        
        opcion = input("Seleccione una opción (1-5): ")
        
        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            calcular_valor_stock()
        elif opcion == "3":
            eliminar_registro(rol)
        elif opcion == "4":
            mostrar_inventario()
        elif opcion == "5":
            print("Sesión cerrada correctamente.")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    iniciar_sistema()
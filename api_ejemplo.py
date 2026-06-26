from flask import Flask, request, jsonify

app = Flask(__name__)

inventario = [
    {"nombre": "Yogurt de Frutilla", "precio": 500, "cantidad": 10, "descuento": 5, "vencimiento": "2026-12-31"}
]


@app.route('/registrar', methods=['POST'])
def registrar():
    data = request.json
    nombre = data.get("nombre")
    precio = float(data.get("precio"))
    cantidad = int(data.get("cantidad"))
    descuento = float(data.get("descuento"))
    vencimiento = data.get("vencimiento")
    
    nuevo = {"nombre": nombre, "precio": precio, "cantidad": cantidad, "descuento": descuento, "vencimiento": vencimiento}
    inventario.append(nuevo)
    return jsonify({"mensaje": "Producto registrado exitosamente."}), 200

@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.json
    precio = float(data.get("precio"))
    cantidad = float(data.get("cantidad"))
    descuento = float(data.get("descuento"))
    
    total = (precio * cantidad) - descuento
    return jsonify({"total_calculado": total}), 200

@app.route('/eliminar', methods=['POST'])
def eliminar():
    data = request.json
    rol = data.get("rol")
    producto = data.get("producto")
    
    for item in inventario:
        if item["nombre"].lower() == producto.lower():
            inventario.remove(item)
            return jsonify({"mensaje": f"Operación exitosa: El producto fue eliminado por el {rol}."}), 200
            
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
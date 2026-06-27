"""
Módulo de Servicios Web (API REST) para EcoDistribuidora.
Diseñado bajo estándares de Aseguramiento de Calidad (QA) para el control
de inventario, cálculos financieros y seguridad perimetral basada en roles.
"""

from datetime import datetime
from flask import Flask, request, jsonify

app = Flask(__name__)

inventario = [
    {
        "nombre": "Yogurt de Frutilla",
        "precio": 500.0,
        "cantidad": 10,
        "descuento": 5.0,
        "vencimiento": "2026-12-31"
    }
]


@app.route('/registrar', methods=['POST'])
def registrar():
    """
    Endpoint perimetral para el registro de productos.
    Implementa controles defensivos de tipo, consistencia numérica
    y validación cronológica estricta (Controles CC-01, CC-03 y CC-04).
    """
    data = request.json
    if not data:
        return jsonify({"error": "Petición malformada, falta el body JSON"}), 400

    try:
        nombre = data.get("nombre")
        vencimiento_str = data.get("vencimiento")

        precio = float(data.get("precio", 0))
        cantidad = int(data.get("cantidad", 0))
        descuento = float(data.get("descuento", 0))
    except (ValueError, TypeError):
        return jsonify({
            "error": "ValueError / TypeError detectado",
            "detalle":  "Entrada alfanumérica inválida en campos numéricos. "
                        "Por favor, reingrese un número válido."
        }), 400

    if precio < 0 or cantidad < 0 or descuento < 0:
        return jsonify({
            "error": "Excepción de rango numérico",
            "detalle":  f"Consistencia rechazada: No se admiten signos negativos. "
                        f"Precio enviado: {precio}, Cantidad enviada: {cantidad}."
        }), 400
    try:
        fecha_vencimiento = datetime.strptime(vencimiento_str, "%Y-%m-%d").date()
        fecha_actual = datetime.today().date()

        if fecha_vencimiento < fecha_actual:
            return jsonify({
                "error": "Alerta cronológica de vencimiento",
                "detalle":  f"Riesgo sanitario: La fecha ingresada ({vencimiento_str}) "
                            f"ya se encuentra expirada."
            }), 400
    except (ValueError, TypeError):
        return jsonify({"error": "Formato de fecha inválido. Debe ser YYYY-MM-DD"}), 400

    nuevo_producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad,
        "descuento": descuento,
        "vencimiento": vencimiento_str
    }
    inventario.append(nuevo_producto)
    return jsonify({"mensaje": "Producto registrado exitosamente."}), 200


@app.route('/calcular', methods=['POST'])
def calcular():
    """
    Endpoint para la valorización monetaria de existencias en inventario.
    Ejecuta el control algebraico exacto del descuento porcentual (Control CC-02).
    """
    data = request.json
    if not data:
        return jsonify({"error": "Falta el body JSON"}), 400

    try:
        precio = float(data.get("precio", 0))
        cantidad = float(data.get("cantidad", 0))
        descuento = float(data.get("descuento", 0))
    except (ValueError, TypeError):
        return jsonify({"error": "Entrada numérica no válida"}), 400

    if precio < 0 or cantidad < 0 or descuento < 0:
        return jsonify({"error": "Valores negativos no permitidos"}), 400

    total = (precio * cantidad) * (1.0 - (descuento / 100.0))

    return jsonify({"total_calculado": total}), 200


@app.route('/eliminar', methods=['POST'])
def eliminar():
    """
    Endpoint restrictivo para la remoción física de artículos.
    Aplica seguridad activa basada en roles jerárquicos (Control CC-05).
    """
    data = request.json
    if not data:
        return jsonify({"error": "Falta el body JSON"}), 400

    rol_input = data.get("rol_usuario") or data.get("rol") or ""
    producto = str(data.get("producto", ""))
    rol_sanitizado = str(rol_input).strip().lower()

    if rol_sanitizado != "administrador":
        return jsonify({
            "error": "ACCESO DENEGADO",
            "detalle":  f"El rol '{rol_input}' no posee privilegios suficientes "
                        f"para ejecutar remociones lógicas en el sistema."
        }), 403
    # =========================================================================

    for item in list(inventario):
        if item["nombre"].lower() == producto.strip().lower():
            inventario.remove(item)
            return jsonify({
                "mensaje": f"Operación exitosa: El producto fue eliminado por el {rol_input}."
            }), 200

    return jsonify({"error": "Producto no encontrado"}), 404


if __name__ == '__main__':
    app.run(debug=True, port=5000)

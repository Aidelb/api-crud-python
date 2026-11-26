from flask import Flask, jsonify, request

app = Flask(__name__)

registros = {}      # aquí se guardan los datos en memoria
siguiente_id = 1


# AGREGAR
@app.route("/registros", methods=["POST"])
def agregar():
    global siguiente_id
    datos = request.get_json(silent=True)
    if not datos or "nombre" not in datos or "descripcion" not in datos:
        return jsonify({"error": "Faltan campos: nombre y descripcion"}), 400
    for r in registros.values():
        if r["nombre"] == datos["nombre"]:
            return jsonify({"error": "El registro ya existe"}), 409
    nuevo = {"id": siguiente_id,
             "nombre": datos["nombre"],
             "descripcion": datos["descripcion"]}
    registros[siguiente_id] = nuevo
    siguiente_id += 1
    return jsonify(nuevo), 201


# BUSCAR (todos)
@app.route("/registros", methods=["GET"])
def listar():
    return jsonify(list(registros.values())), 200


# BUSCAR (uno por id)
@app.route("/registros/<int:id>", methods=["GET"])
def buscar(id):
    if id not in registros:
        return jsonify({"error": "Registro no encontrado"}), 404
    return jsonify(registros[id]), 200


# ACTUALIZAR
@app.route("/registros/<int:id>", methods=["PUT"])
def actualizar(id):
    if id not in registros:
        return jsonify({"error": "Registro no encontrado"}), 404
    datos = request.get_json(silent=True)
    if not datos:
        return jsonify({"error": "Cuerpo JSON inválido o vacío"}), 400
    registros[id]["nombre"] = datos.get("nombre", registros[id]["nombre"])
    registros[id]["descripcion"] = datos.get("descripcion", registros[id]["descripcion"])
    return jsonify(registros[id]), 200


# ELIMINAR
@app.route("/registros/<int:id>", methods=["DELETE"])
def eliminar(id):
    if id not in registros:
        return jsonify({"error": "Registro no encontrado"}), 404
    del registros[id]
    return jsonify({"mensaje": "Registro eliminado"}), 200


if __name__ == "__main__":
    app.run(debug=True)
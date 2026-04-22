from flask import Flask, request, jsonify

app = Flask(__name__)

tareas = []
id_actual = 1

@app.route('/')
def inicio():
    return "API funcionando 🚀"

@app.route('/tareas', methods=['GET'])
def obtener_tareas():
    return jsonify(tareas)

@app.route('/tareas', methods=['POST'])
def crear_tarea():
    global id_actual
    data = request.get_json()

    nueva_tarea = {
        "id": id_actual,
        "titulo": data.get("titulo"),
        "completada": False
    }

    tareas.append(nueva_tarea)
    id_actual += 1

    return jsonify(nueva_tarea), 201

@app.route('/tareas/<int:id>', methods=['PUT'])
def actualizar_tarea(id):
    data = request.get_json()

    if not data or "titulo" not in data:
        return jsonify({"error": "Falta el titulo"}), 400

    for tarea in tareas:
        if tarea["id"] == id:
            tarea["titulo"] = data.get("titulo", tarea["titulo"])
            tarea["completada"] = data.get("completada", tarea["completada"])
            return jsonify(tarea)

    return jsonify({"error": "No encontrada"}), 404

@app.route('/tareas/<int:id>', methods=['DELETE'])
def eliminar_tarea(id):
    global tareas
    tareas = [t for t in tareas if t["id"] != id]
    return jsonify({"mensaje": f"Tarea {id} eliminada correctamente"})

if __name__ == '__main__':
    app.run(debug=True)
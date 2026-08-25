from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def inicio():
    return jsonify({
        "mensaje": "API funcionando correctamente",
        "estado": "OK"
    })


@app.route("/api")
def api():
    return jsonify({
        "nombre": "API de despliegue",
        "version": "1.0",
        "estado": "activa"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)
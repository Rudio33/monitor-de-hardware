from flask import Flask, jsonify, render_template
from monitor import hardware

app = Flask(__name__)

# Rota da página principal
@app.route("/")
def inicio():
    return render_template("index.html")

# Rota da API de hardware
@app.route("/hardware")
def dados():
    return jsonify(hardware())

# Inicialização do servidor
app.run()
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Hola desde Flask 👋 (app creada con ayuda de Cursor)"

if __name__ == "__main__":
    app.run(debug=True)

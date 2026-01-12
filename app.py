from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

DATA_FILE = Path("tareas.json")

tareas: List[Dict] = []
siguiente_id: int = 1


def cargar_datos() -> None:
    global tareas, siguiente_id
    if not DATA_FILE.exists():
        return
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        tareas = data.get("tareas", [])
        siguiente_id = int(data.get("siguiente_id", 1))
    except Exception:
        # Si el JSON se corrompe, no rompemos la app
        tareas = []
        siguiente_id = 1


def guardar_datos() -> None:
    DATA_FILE.write_text(
        json.dumps({"siguiente_id": siguiente_id, "tareas": tareas}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def agregar_tarea(texto: str) -> None:
    global siguiente_id
    tareas.append({"id": siguiente_id, "texto": texto, "hecho": False})
    siguiente_id += 1
    guardar_datos()


def completar_tarea(id_: int) -> None:
    for tarea in tareas:
        if tarea["id"] == id_:
            tarea["hecho"] = True
            break
    guardar_datos()


def eliminar_tarea(id_: int) -> None:
    global tareas
    tareas = [t for t in tareas if t["id"] != id_]
    guardar_datos()


# Cargar datos al iniciar
cargar_datos()


@app.route("/")
def index():
    tareas_ordenadas = sorted(tareas, key=lambda t: t["hecho"])  # incompletas primero
    return render_template("index.html", tareas=tareas_ordenadas)


@app.route("/agregar", methods=["POST"])
def agregar():
    texto_tarea = (request.form.get("texto_tarea") or "").strip()
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect(url_for("index"))


@app.route("/completar/<int:id_>")
def completar(id_: int):
    completar_tarea(id_)
    return redirect(url_for("index"))


@app.route("/eliminar/<int:id_>", methods=["POST"])
def eliminar(id_: int):
    eliminar_tarea(id_)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)

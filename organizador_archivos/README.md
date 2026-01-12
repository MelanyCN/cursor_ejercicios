## 🗂️ Ejercicio 3 – Organizador de Archivos (Automatización)

Script de automatización que organiza archivos de una carpeta en subdirectorios según su extensión:

* Imagenes
* Documentos
* Videos
* Musica
* Codigo
* Otros

### Características

* Uso de `pathlib` (estilo moderno)
* Modo **dry-run** (simulación sin mover archivos)
* Evita sobrescritura de archivos
* Permite elegir carpeta objetivo
* Seguro para pruebas (uso recomendado de carpeta `sandbox`)

### Ejecutar (modo seguro)

```bash
python organizar.py sandbox --dry-run
```

### Ejecutar (mover archivos)

```bash
python organizar.py sandbox
```

Este ejercicio demuestra:

* Automatización de tareas del sistema
* Buenas prácticas de seguridad
* Uso de IA para recordar métodos como `Path.suffix`, `Path.rename`
* Diseño de scripts reutilizables

---

## 🤖 Uso de Cursor (IA)

Durante el desarrollo se utilizó Cursor para:

* Generar esqueletos de código
* Explicar funciones y estructuras
* Proponer mejoras y refactorizaciones
* Depurar errores (tracebacks)
* Acelerar el aprendizaje de nuevas librerías

Ejemplos de prompts usados:

* *“Crea un esqueleto de aplicación Flask”*
* *“¿Cómo agrupar ventas por mes en pandas?”*
* *“¿Cómo mover archivos con pathlib en Python?”*
* *“Agrega modo dry-run al script”*

---

## 🧪 Entorno de desarrollo

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```


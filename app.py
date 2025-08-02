
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Inicializar la base de datos
def init_db():
    with sqlite3.connect("alumnos.db") as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS alumno (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                edad INTEGER NOT NULL
            );
        """)
init_db()

@app.route("/")
def index():
    with sqlite3.connect("alumnos.db") as conn:
        alumnos = conn.execute("SELECT * FROM alumno").fetchall()
    return render_template("index.html", alumnos=alumnos)

@app.route("/agregar", methods=["GET", "POST"])
def agregar():
    if request.method == "POST":
        nombre = request.form["nombre"]
        apellido = request.form["apellido"]
        edad = request.form["edad"]
        with sqlite3.connect("alumnos.db") as conn:
            conn.execute("INSERT INTO alumno (nombre, apellido, edad) VALUES (?, ?, ?)",
                         (nombre, apellido, edad))
        return redirect("/")
    return render_template("agregar.html")

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    with sqlite3.connect("alumnos.db") as conn:
        alumno = conn.execute("SELECT * FROM alumno WHERE id = ?", (id,)).fetchone()
    if request.method == "POST":
        nombre = request.form["nombre"]
        apellido = request.form["apellido"]
        edad = request.form["edad"]
        with sqlite3.connect("alumnos.db") as conn:
            conn.execute("UPDATE alumno SET nombre=?, apellido=?, edad=? WHERE id=?",
                         (nombre, apellido, edad, id))
        return redirect("/")
    return render_template("editar.html", alumno=alumno)

@app.route("/eliminar/<int:id>")
def eliminar(id):
    with sqlite3.connect("alumnos.db") as conn:
        conn.execute("DELETE FROM alumno WHERE id = ?", (id,))
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=4000)

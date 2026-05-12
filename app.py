from flask import Flask, request, redirect, render_template, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = 'Unaclavesecreta'

def get_db_connection():
    conn = sqlite3.connect("instituto.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return redirect(url_for('estudiantes'))

@app.route("/estudiantes")
def estudiantes():
    conn = get_db_connection()
    estudiantes = conn.execute("SELECT * FROM estudiantes").fetchall()
    conn.close()
    return render_template("estudiantes.html",estudiantes=estudiantes)

# NUEVO ESTUDIANTE
@app.route("/estudiantes/nuevo", methods=['GET', 'POST'])
def nuevo_estudiante():
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellidos']
        fecha_nacimiento = request.form['fecha_nacimiento']
        conn = get_db_connection()
        conn.execute(
            '''
            INSERT INTO estudiantes
            (nombre, apellidos, fecha_nacimiento)
            VALUES (?, ?, ?)
            ''',
            (nombre, apellido, fecha_nacimiento)
        )
        conn.commit()
        conn.close()
        flash('Estudiante agregado correctamente', 'success')
        return redirect(url_for('estudiantes'))
    return render_template('form_estudiante.html',estudiante=None)

# EDITAR ESTUDIANTE
@app.route("/estudiantes/editar/<int:id>", methods=['GET', 'POST'])
def editar_estudiante(id):
    conn = get_db_connection()
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellidos']
        fecha_nacimiento = request.form['fecha_nacimiento']
        conn.execute(
            '''
            UPDATE estudiantes
            SET nombre = ?, apellidos = ?, fecha_nacimiento = ?
            WHERE id = ?
            ''',
            (nombre, apellido, fecha_nacimiento, id))
        conn.commit()
        conn.close()
        flash('Estudiante actualizado correctamente', 'success')
        return redirect(url_for('estudiantes'))
    estudiante = conn.execute('SELECT * FROM estudiantes WHERE id = ?',(id,)).fetchone()
    conn.close()
    return render_template('form_estudiante.html',estudiante=estudiante)

# ELIMINAR ESTUDIANTE
@app.route("/estudiantes/eliminar/<int:id>")
def eliminar_estudiante(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM estudiantes WHERE id = ?',(id,))
    conn.commit()
    conn.close()
    flash('Estudiante eliminado correctamente', 'danger')
    return redirect(url_for('estudiantes'))

@app.route("/cursos")
def cursos():
    conn = get_db_connection()
    cursos = conn.execute('SELECT * FROM cursos').fetchall()
    conn.close()
    return render_template('cursos.html',cursos=cursos)

# NUEVO CURSO
@app.route("/cursos/nuevo", methods=['GET', 'POST'])
def nuevo_curso():
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        horas = request.form['horas']
        conn = get_db_connection()
        conn.execute(
            '''
            INSERT INTO cursos
            (descripcion, horas)
            VALUES (?, ?)
            ''',
            (descripcion, horas))
        conn.commit()
        conn.close()
        flash('Curso agregado correctamente', 'success')
        return redirect(url_for('cursos'))
    return render_template('form_curso.html',curso=None)

# EDITAR CURSO
@app.route("/cursos/editar/<int:id>", methods=['GET', 'POST'])
def editar_curso(id):
    conn = get_db_connection()
    if request.method == 'POST':
        descripcion = request.form['descripcion']
        horas = request.form['horas']
        conn.execute(
            '''
            UPDATE cursos
            SET descripcion = ?, horas = ?
            WHERE id = ?
            ''',
            (descripcion, horas, id))
        conn.commit()
        conn.close()
        flash('Curso actualizado correctamente', 'success')
        return redirect(url_for('cursos'))
    curso = conn.execute('SELECT * FROM cursos WHERE id = ?',(id,) ).fetchone()
    conn.close()
    return render_template('form_curso.html',curso=curso)

# ELIMINAR CURSO
@app.route("/cursos/eliminar/<int:id>")
def eliminar_curso(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM cursos WHERE id = ?',(id,))
    conn.commit()
    conn.close()
    flash('Curso eliminado correctamente', 'danger')
    return redirect(url_for('cursos'))

@app.route("/inscripciones")
def inscripciones():
    conn = get_db_connection()
    inscripciones = conn.execute(
        '''
        SELECT
            i.id,
            i.fecha,
            e.nombre || ' ' || e.apellidos AS estudiante,
            c.descripcion AS curso
        FROM inscripciones i
        JOIN estudiantes e
            ON i.estudiante_id = e.id
        JOIN cursos c
            ON i.curso_id = c.id
        ''').fetchall()
    conn.close()
    return render_template('inscripciones.html',inscripciones=inscripciones)

# NUEVA INSCRIPCION
@app.route("/inscripciones/nueva", methods=['GET', 'POST'])
def nueva_inscripcion():
    conn = get_db_connection()
    if request.method == 'POST':
        curso_id = request.form['curso_id']
        estudiante_id = request.form['estudiante_id']
        fecha = request.form['fecha']
        conn.execute(
            '''
            INSERT INTO inscripciones
            (curso_id, estudiante_id, fecha)
            VALUES (?, ?, ?)
            ''',
            (curso_id, estudiante_id, fecha))
        conn.commit()
        conn.close()
        flash('Inscripción agregada correctamente', 'success')
        return redirect(url_for('inscripciones'))
    cursos = conn.execute('SELECT * FROM cursos').fetchall()
    estudiantes = conn.execute('SELECT * FROM estudiantes').fetchall()
    conn.close()
    return render_template('form_inscripciones.html',cursos=cursos,estudiantes=estudiantes,inscripcion=None)

# EDITAR INSCRIPCION
@app.route('/inscripciones/editar/<int:id>', methods=['GET', 'POST'])
def editar_inscripcion(id):
    conn = get_db_connection()
    if request.method == 'POST':
        curso_id = request.form['curso_id']
        estudiante_id = request.form['estudiante_id']
        fecha = request.form['fecha']
        conn.execute(
            '''
            UPDATE inscripciones
            SET curso_id = ?, estudiante_id = ?, fecha = ?
            WHERE id = ?
            ''',
            (curso_id, estudiante_id, fecha, id))
        conn.commit()
        conn.close()
        flash('Inscripción actualizada correctamente', 'success')
        return redirect(url_for('inscripciones'))
    inscripcion = conn.execute('SELECT * FROM inscripciones WHERE id = ?',(id,)).fetchone()
    cursos = conn.execute('SELECT * FROM cursos').fetchall()
    estudiantes = conn.execute('SELECT * FROM estudiantes').fetchall()
    conn.close()
    return render_template('form_inscripciones.html',inscripcion=inscripcion,cursos=cursos,estudiantes=estudiantes)

# ELIMINAR INSCRIPCION
@app.route("/inscripciones/eliminar/<int:id>")
def eliminar_inscripcion(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM inscripciones WHERE id = ?',(id,))
    conn.commit()
    conn.close()
    flash('Inscripción eliminada correctamente', 'danger')
    return redirect(url_for('inscripciones'))

if __name__ == "__main__":
    app.run(debug=True)
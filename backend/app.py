from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os 

# 1. Configuración de la aplicación
# Indicamos a Flask que busque templates y static en el mismo nivel que app.py
app = Flask(__name__) 
app.config['SECRET_KEY'] = 'una_clave_secreta_fuerte' 
# Configuración inicial (SQLite temporal, se cambiará a PostgreSQL mañana)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tareas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app) 

# 2. Definición del Modelo de Datos (la tabla en la DB)
class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    completa = db.Column(db.Boolean, default=False)

# 3. Rutas (API) - La lógica de la aplicación
@app.route('/')
def index():
    # Obtener todas las tareas
    lista_tareas = Tarea.query.all()
    # Renderiza la plantilla HTML
    return render_template('index.html', lista_tareas=lista_tareas)

@app.route('/agregar', methods=['POST'])
def agregar():
    titulo = request.form.get('titulo')
    nueva_tarea = Tarea(titulo=titulo, completa=False)
    
    db.session.add(nueva_tarea)
    db.session.commit()
    
    return redirect(url_for('index'))

@app.route('/actualizar/<int:tarea_id>')
def actualizar(tarea_id):
    # Lógica de actualización (se completará mañana)
    return redirect(url_for('index'))

@app.route('/eliminar/<int:tarea_id>')
def eliminar(tarea_id):
    # Lógica de eliminación (se completará mañana)
    return redirect(url_for('index'))

# 4. Inicialización
if __name__ == '__main__':
    # Usamos app_context para crear las tablas
    with app.app_context():
        db.create_all()
    app.run(debug=True)
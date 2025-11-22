from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = 'biblioteca2025'
 
# Configuración de MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'           
app.config['MYSQL_PASSWORD'] = 'Anthony.04'  
app.config['MYSQL_DB'] = 'biblioteca'

mysql = MySQL(app)

# Página principal
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM libros")
    libros = cur.fetchall()
    return render_template('index.html', libros=libros)

# Agregar libro
@app.route('/add', methods=['POST'])
def add():
    codigo = request.form['codigo']
    titulo = request.form['titulo']
    autor = request.form['autor']
    año = request.form['año']
    categoria = request.form['categoria']

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM libros WHERE codigo = %s", (codigo,))
    if cur.fetchone():
        flash('Ya existe un libro con ese código.', 'error')
    else:
        cur.execute("INSERT INTO libros (codigo, titulo, autor, año, categoria) VALUES (%s, %s, %s, %s, %s)",
                    (codigo, titulo, autor, año, categoria))
        mysql.connection.commit()
        print(f"[INFO] Libro agregado: {codigo} - {titulo}")
        flash('Libro agregado exitosamente.', 'success')

    return redirect(url_for('index'))

# Eliminar libro
@app.route('/delete/<codigo>')
def delete(codigo):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM libros WHERE codigo = %s", (codigo,))
    mysql.connection.commit()
    flash('Libro eliminado.', 'success')
    print(f"[INFO] Libro Eliminado {codigo}")
    return redirect(url_for('index'))

# Mostrar formulario para editar
@app.route('/edit/<codigo>')
def edit(codigo):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM libros WHERE codigo = %s", (codigo,))
    libro = cur.fetchone()
    return render_template('editlibro.html', libro=libro)

# Guardar cambios del libro editado
@app.route('/update/<codigo>', methods=['POST'])
def update(codigo):
    titulo = request.form['titulo']
    autor = request.form['autor']
    año = request.form['año']
    categoria = request.form['categoria']

    cur = mysql.connection.cursor()
    cur.execute("UPDATE libros SET titulo=%s, autor=%s, año=%s, categoria=%s WHERE codigo=%s",
                (titulo, autor, año, categoria, codigo))
    mysql.connection.commit()
    flash('Libro actualizado correctamente.', 'success')
    print(f"[INFO] Libro Editado correctamente: {codigo} - {titulo}")
    return redirect(url_for('index'))
   

if __name__ == '__main__':
    app.run(debug=True)
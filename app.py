from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'pantitra-flower-secret'

DB_PATH = os.path.join(os.path.dirname(__file__), 'flowers_store.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    flowers = conn.execute('SELECT f.*, c.name as category_name FROM Flowers f JOIN Categories c ON f.category_id = c.id').fetchall()
    conn.close()
    return render_template('index.html', flowers=flowers)

@app.route('/categories')
def categories():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('categories.html', categories=categories)

@app.route('/add_flower', methods=['GET', 'POST'])
def add_flower():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        description = request.form['description']
        category_id = request.form['category_id']
        conn.execute(
            'INSERT INTO Flowers (name, price, description, category_id) VALUES (?, ?, ?, ?)',
            (name, price, description, category_id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    return render_template('flower_form.html', title='Add Flower', categories=categories, action=url_for('add_flower'))

@app.route('/edit_flower/<int:id>', methods=['GET', 'POST'])
def edit_flower(id):
    conn = get_db_connection()
    flower = conn.execute('SELECT * FROM Flowers WHERE id = ?', (id,)).fetchone()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        description = request.form['description']
        category_id = request.form['category_id']
        conn.execute(
            'UPDATE Flowers SET name = ?, price = ?, description = ?, category_id = ? WHERE id = ?',
            (name, price, description, category_id, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    return render_template('flower_form.html', title='Edit Flower', flower=flower, categories=categories, action=url_for('edit_flower', id=id))

@app.route('/delete_flower/<int:id>')
def delete_flower(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Flowers WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/add_category', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        name = request.form['name']
        conn = get_db_connection()
        conn.execute('INSERT INTO Categories (name) VALUES (?)', (name,))
        conn.commit()
        conn.close()
        return redirect(url_for('categories'))
    return render_template('category_form.html', title='Add Category', action=url_for('add_category'))

@app.route('/edit_category/<int:id>', methods=['GET', 'POST'])
def edit_category(id):
    conn = get_db_connection()
    category = conn.execute('SELECT * FROM Categories WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        conn.execute('UPDATE Categories SET name = ? WHERE id = ?', (name, id))
        conn.commit()
        conn.close()
        return redirect(url_for('categories'))
    conn.close()
    return render_template('category_form.html', title='Edit Category', category=category, action=url_for('edit_category', id=id))

@app.route('/delete_category/<int:id>')
def delete_category(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Categories WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('categories'))

if __name__ == '__main__':
    app.run(debug=True)

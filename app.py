from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="product_mgt"
)

cursor = conn.cursor()

# Home Page
@app.route('/')
def index():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    return render_template('index.html', products=products)

# Add Product
@app.route('/add', methods=['GET', 'POST'])
def add_product():

    if request.method == 'POST':

        product_name = request.form['product_name']
        category = request.form['category']
        price = request.form['price']
        quantity = request.form['quantity']

        sql = """
        INSERT INTO products
        (product_name, category, price, quantity)
        VALUES (%s,%s,%s,%s)
        """

        values = (
            product_name,
            category,
            price,
            quantity
        )

        cursor.execute(sql, values)
        conn.commit()

        return redirect('/')

    return render_template('add_product.html')

# Edit Product
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_product(id):

    if request.method == 'POST':

        product_name = request.form['product_name']
        category = request.form['category']
        price = request.form['price']
        quantity = request.form['quantity']

        sql = """
        UPDATE products
        SET product_name=%s,
            category=%s,
            price=%s,
            quantity=%s
        WHERE id=%s
        """

        values = (
            product_name,
            category,
            price,
            quantity,
            id
        )

        cursor.execute(sql, values)
        conn.commit()

        return redirect('/')

    cursor.execute(
        "SELECT * FROM products WHERE id=%s",
        (id,)
    )

    product = cursor.fetchone()

    return render_template(
        'edit_product.html',
        product=product
    )

# Delete Product
@app.route('/delete/<int:id>')
def delete_product(id):

    cursor.execute(
        "DELETE FROM products WHERE id=%s",
        (id,)
    )

    conn.commit()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)

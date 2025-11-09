from app import app
from flask import render_template
from products import products_item

@app.get('/products')
def product():  # put application's code here
    products = products_item
    return render_template('products.html',products=products_item, module = 'products')
@app.route('/products/<int:id>')
def product_detail(id):
    """Display detailed view of a specific product"""
    products = next((p for p in products_item if p['id'] == id), None)
    return render_template('product_detail.html', product=products)

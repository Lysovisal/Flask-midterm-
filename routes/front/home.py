from app import app
from flask import render_template
from products import products_item

@app.route('/')
def home():  # put application's code here
    products = products_item
    return render_template('home.html',products=products, module = 'home')

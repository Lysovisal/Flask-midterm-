from app import app
from flask import render_template
from products import products_item

@app.get('/contact')
def contact():  # put application's code here
    return render_template('contact.html', module = 'contact')

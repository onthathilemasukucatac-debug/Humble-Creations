from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/index.html')
def index_html():
    return render_template('index.html')

@app.route('/about')
@app.route('/about.html')
def about():
    return render_template('about.html')

@app.route('/gallery')
@app.route('/gallery.html')
def gallery():
    return render_template('gallery.html')

@app.route('/quotation')
@app.route('/quotation.html')
def quotation():
    return render_template('quotation.html')

@app.route('/services')
@app.route('/services.html')
def services():
    return render_template('services.html')

@app.route('/contact')
@app.route('/contact.html')
def contact():
    return render_template('contact.html')

@app.route('/kitchens')
@app.route('/kitchens.html')
def kitchens():
    return render_template('kitchens.html')

@app.route('/thankyou')
@app.route('/thankyou.html')
def thankyou():
    return render_template('thankyou.html')

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
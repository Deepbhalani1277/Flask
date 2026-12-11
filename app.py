from flask import Flask,render_template
app = Flask(__name__)

@app.route('/')
def hello_world():
    return render_template('index.html')

@app.route('/deep')
def deep():
    name  = "deep"
    return render_template('deep.html', namehtml=name)

@app.route('/bootstrap')
def bootstrap():
    return render_template('bootstrap.html')
app.run(debug=True)
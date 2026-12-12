from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@localhost/flasklearn"
db = SQLAlchemy(app)


class Contacts(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    phone_num = db.Column(db.String(50), nullable=False)
    mesg = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, nullable=True)
    email = db.Column(db.String(50), nullable=False)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/bootstrap')
def bootstrap():
    return render_template('bootstrap.html')


@app.route('/contact' , methods = ['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message')
        entry = Contacts(name=name, phone_num=phone, mesg=message,date = datetime.now(), email=email)
        db.session.add(entry)
        db.session.commit()

    return render_template('contact.html')


@app.route('/post')
def post():
    return render_template('post.html')


@app.route('/deep')
def deep():
    return render_template('deep.html', namehtml='Deep')


if __name__ == '__main__':
    app.run(debug=True)
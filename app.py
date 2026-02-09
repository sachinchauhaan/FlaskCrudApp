from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employee.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(500), nullable=False)  

# Create tables
with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        employee = Employee(name=name, email=email)
        db.session.add(employee)
        db.session.commit()
        return redirect(url_for('home'))
    
    all_employees = Employee.query.all()
    return render_template("index.html", allemployee=all_employees)

@app.route('/about')
def about():
    return render_template("about.html")



@app.route("/list")
def list():
    courses = ["python", "java", "php", "c++"]
    return render_template("list.html", all=courses)

@app.route("/delete/<int:id>")
def delete(id):
    employee = Employee.query.filter_by(id=id).first()
    db.session.delete(employee)
    db.session.commit()
    return redirect("/") 

@app.route("/update/<int:id>", methods=['GET', 'POST'])
def update(id):
    if request.method=='POST':
        name = request.form['name']
        email = request.form['email']
        employee = Employee.query.filter_by(id=id).first()
        employee.name = name
        employee.email = email
        db.session.add(employee)
        db.session.commit()
        return redirect("/")

    employee = Employee.query.filter_by(id=id).first()
    return render_template("update.html", employee=employee)

if __name__ == '__main__':
    app.run(debug=True)






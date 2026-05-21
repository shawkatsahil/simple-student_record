from flask import Flask, render_template,request,redirect,url_for,flash
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.secret_key ="scret123"


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Student(db.Model):
   id = db.Column(db.Integer, primary_key=True)
   name = db.Column(db.String(100))
   email = db.Column(db.String(100))

with app.app_context():
   db.create_all()


@app.route("/")
def Home():
   products = ["laptop","phone","Headphone","watches"]
   return render_template("index.html",products=products)

@app.route("/about")
def about():
   return render_template("about.html")



@app.route("/register", methods=["GET","POST"])
def register():

   if request.method == "POST":

       name = request.form["name"]
       email = request.form["email"]

       new_student = Student(name=name, email=email)

       db.session.add(new_student)
       db.session.commit()

       flash("Data saved successfully!", "success")

       return redirect(url_for("register"))

   return render_template("contact.html")


@app.route("/student")
def students():

   students = Student.query.all()

   return render_template("student.html", students=students)




@app.route("/update/<int:id>", methods=["GET","POST"])
def update(id):

   student = Student.query.get(id)

   if request.method == "POST":
       student.name = request.form["name"]

       db.session.commit()

       return redirect(url_for("students"))

   return render_template("update.html", student=student)




@app.route("/delete/<int:id>")
def delete(id):

   student = Student.query.get(id)

   db.session.delete(student)
   db.session.commit()

   return redirect(url_for("students"))






if __name__ == "__main__":
   app.run(debug=True)




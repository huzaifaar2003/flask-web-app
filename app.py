from flask import Flask, render_template, request, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from flask_mail import Mail, Message
app = Flask(__name__)

app.config["SECRET_KEY"] = "myapplication123"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
app.config["MAIL_USERNAME"] = "automated.huzaifaar2003@gmail.com"
app.config["MAIL_PASSWORD"] = os.getenv("PASSWORD")
app.config["MAIL_USE_SSL"] = True
app.config["MAIL_PORT"] = 465
app.config["MAIL_SERVER"] = "smtp.gmail.com"

db=SQLAlchemy(app)

mail = Mail(app)



class Form(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80))
    last_name = db.Column(db.String(80))
    email = db.Column(db.String(80))
    date = db.Column(db.Date)
    occupation = db.Column(db.String(80))






@app.route("/", methods=["GET","POST"])
def index():
    print(request.method)
    if request.method == "POST":
        first_name = request.form["first_name"] # "first_name" is the "name" argument in the HTML (not the "id")
        last_name = request.form["last_name"]
        email = request.form["email"]
        date = request.form["date"]
        date_obj = datetime.strptime(date, "%Y-%m-%d")
        occupation = request.form["occupation"]

        form=Form(first_name=first_name,last_name=last_name,
                  email=email, date=date_obj, occupation=occupation)
        db.session.add(form)
        db.session.commit()
        message_body = f"Thank you {first_name.capitalize()}. Your form was submitted successfully!\n" \
                       f"Here is your data:\n" \
                       f"{first_name}, {last_name}, {email}, {date}, {occupation}"



        message = Message(subject = "New Form Submission",
                          sender = app.config["MAIL_USERNAME"],
                          recipients=[app.config["MAIL_USERNAME"]],
                          body=message_body)
        mail.send(message)

        flash(f"{first_name.capitalize()}, your form was submitted successfully!","success")

        print(first_name,"\n", last_name, "\n", email,  "\n",date, "\n", occupation)
    return render_template("index.html")


if __name__=="__main__":
    with app.app_context():
        db.create_all()
        app.run(debug=True, port=5001)
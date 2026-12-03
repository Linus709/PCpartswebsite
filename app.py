from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['DEBUG'] = True
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://linuss:6548@10.200.3.16:3306/PCdatabaseflask'
app.secret_key = 'secretkey4321'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    #setter fast id på hver kolonne med username password osv.
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

class log(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    model_name = db.Column(db.String(100), nullable=True)
    history = db.Column(db.String(100), nullable=False)
    db_event_name = db.Column(db.String(50), nullable=False)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form.get("username") 
        password = request.form.get("password")
        action = request.form.get("action")

        print(f"DEBUG -> Username: {username}, Password: {password}, Action: {action}")
        

        if action  == "register":
            existing_user = User.query.filter_by(username=username).first()
            if existing_user:
                return redirect("/wrong")

            if not password.isdigit():
                return redirect("/wrong")
            #spesifisrer at password må være integer

            if not username.isalpha():
                return redirect("/wrong")
            #spesifisrer at username må være string
            new_user = User(username=username, password=password)
            print("REGISTER")
            db.session.add(new_user)
            db.session.commit()
            return redirect("/success")

        elif action == "login":
            user = User.query.filter_by(username=username).first()
            if user and user.password == password:
                print("LOGIN")
                return redirect ("/home")
            else:
                return redirect("/wrong")
    return render_template("page.html")

#def create_log(User, action, history=None):

    whathappend = log(
        db_event_name=action,
        model_name="User",
        history=("db_event_name", "model_name") 
    )
    db.session.add(log)
    db.session.commit()
    print(log)
        


@app.route("/home", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        action = request.form.get("action")

       
        if action == "motherboard":
            pass


    return render_template("home.html")
    


@app.route("/wrong")
def wrong ():
    return render_template("wrong.html")

@app.route("/success")
def Success ():
    return render_template("Success.html")



with app.app_context():
    db.create_all()
    print("du har tilkobling nå")


if __name__ == "__main__":
    app.run(debug=True)

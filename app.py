from flask import Flask ,render_template,request,redirect
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("for_app.html")

@app.route("/contacts")
def contacts():
    return "Created by Grace"

@app.route("/contacts",methods=["POST"])
def add_contact():
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    email = request.form["email"]
    phone = request.form["phone"]
    return f"Name: {first_name} {last_name},Email: {email},Phone: {phone}."
    
if __name__ == "__main__":
    app.run(debug=True)

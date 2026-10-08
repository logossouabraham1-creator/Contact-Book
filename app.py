from flask import Flask ,render_template,request,redirect
app = Flask(__name__)

contact_list = []

@app.route("/")
def home():
    return render_template("Home.html",contacts=contact_list)

@app.route("/contacts")
def contacts():
    return render_template("for_app_contact.html",contacts=contact_list)

@app.route("/delete/<int:index>")
def delete_contact(index):
    contact_list.pop(index)

    return redirect("/")

@app.route("/contacts",methods=["POST"])
def add_contact():
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    email = request.form["email"]
    phone = request.form["phone"]

    contact = {
        "first_name" : first_name,
        "last_name":last_name,
        "email":email,
        "phone":phone
    }
    contact_list.append(contact)

    return redirect("/")

@app.route("/About")
def about_us():
    return render_template("for_app_about.html")

    
if __name__ == "__main__":
    app.run(debug=True)

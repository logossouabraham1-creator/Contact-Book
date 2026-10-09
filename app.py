from flask import Flask, render_template, request, redirect
app = Flask(__name__)
# Temporary storage for our contacts
contact_list = []
# HOME PAGE
@app.route("/")
def home():
    return render_template("for_app.html", contacts=contact_list)
# CONTACTS PAGE
@app.route("/contacts")
def contacts():
    return render_template("for_app.html", contacts=contact_list)
# ADD A CONTACT
@app.route("/contacts", methods=["POST"])
def add_contact():
    first_name = request.form["first_name"].strip()
    last_name = request.form["last_name"].strip()
    email = request.form["email"].strip()
    phone = request.form["phone"].strip()
    # Create a dictionary containing the contact details
    contact = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone
    }
    # Save the contact in our list
    contact_list.append(contact)
    # Return to the home page
    return redirect("/")
# DELETE A CONTACT
@app.route("/delete/<int:index>")
def delete_contact(index):
    # Check that the contact index exists
    if 0 <= index < len(contact_list):
        contact_list.pop(index)
    # Return to the home page
    return redirect("/")
# ABOUT PAGE
@app.route("/About")
def about_us():
    return render_template("for_app_about.html")
if __name__ == "__main__":
    app.run(debug=True)
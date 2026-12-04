from flask import Flask, render_template, request, redirect, url_for

from database import (
    init_db,
    get_all_contacts,
    get_contact,
    add_contact as db_add_contact,
    update_contact as db_update_contact,
    delete_contact as db_delete_contact
)


app = Flask(__name__)

# Create the database table if it does not exist
init_db()


# HOME PAGE
@app.route("/")
def home():
    contacts = get_all_contacts()
    return render_template("Home.html", contacts=contacts)


# CONTACTS PAGE
@app.route("/contacts")
def contacts():
    contacts = get_all_contacts()
    return render_template("Home.html", contacts=contacts)


# ADD A CONTACT
@app.route("/contacts", methods=["POST"])
def add_contact():
    first_name = request.form.get("first_name", "").strip()
    last_name = request.form.get("last_name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()

    if not first_name or not last_name or not email:
        return redirect(url_for("home"))

    db_add_contact(first_name, last_name, email, phone)

    return redirect(url_for("home"))


# EDIT A CONTACT
@app.route("/edit/<int:contact_id>", methods=["GET", "POST"])
def edit_contact_page(contact_id):
    contact = get_contact(contact_id)

    if contact is None:
        return redirect(url_for("home"))

    if request.method == "POST":
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()

        updated_contact = {
            "id": contact_id,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "phone": phone
        }

        if not first_name or not last_name or not email:
            return render_template(
                "edit_contact.html",
                contact=updated_contact,
                contact_id=contact_id,
                error="Please complete all required fields."
            )

        db_update_contact(
            contact_id,
            first_name,
            last_name,
            email,
            phone
        )

        return redirect(url_for("home"))

    return render_template(
        "edit_contact.html",
        contact=contact,
        contact_id=contact_id,
        error=None
    )


# DELETE A CONTACT
@app.route("/delete/<int:contact_id>", methods=["POST"])
def delete_contact_page(contact_id):
    db_delete_contact(contact_id)
    return redirect(url_for("home"))


# ABOUT PAGE
@app.route("/About")
def about_us():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary storage for contacts
contact_list = []


# HOME PAGE
@app.route("/")
def home():
    return render_template("Home.html", contacts=contact_list)


# CONTACTS PAGE
@app.route("/contacts")
def contacts():
    return render_template("Home.html", contacts=contact_list)


# ADD A CONTACT
@app.route("/contacts", methods=["POST"])
def add_contact():
    first_name = request.form.get("first_name", "").strip()
    last_name = request.form.get("last_name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()

    # Check required fields
    if not first_name or not last_name or not email:
        return redirect("/")

    # Create the contact
    contact = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone
    }

    # Save the contact
    contact_list.append(contact)

    return redirect("/")


# EDIT A CONTACT
@app.route("/edit/<int:index>", methods=["GET", "POST"])
def edit_contact(index):

    # Check whether the requested contact exists
    if not 0 <= index < len(contact_list):
        return redirect("/")

    # Get the existing contact
    contact = contact_list[index]

    # Process the edit form when submitted
    if request.method == "POST":

        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()

        # Collect the submitted details
        updated_contact = {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "phone": phone
        }

        # Make sure required fields are completed
        if not first_name or not last_name or not email:
            return render_template(
                "edit_contact.html",
                contact=updated_contact,
                index=index,
                error="Please complete all required fields."
            )

        # Replace the old contact with the updated details
        contact_list[index] = updated_contact

        # Return to the contact list
        return redirect("/")

    # Display the edit form for a GET request
    return render_template(
        "edit_contact.html",
        contact=contact,
        index=index,
        error=None
    )


# DELETE A CONTACT
@app.route("/delete/<int:index>")
def delete_contact(index):

    # Check that the contact exists before deleting
    if 0 <= index < len(contact_list):
        contact_list.pop(index)

    return redirect("/")


# ABOUT PAGE
@app.route("/About")
def about_us():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
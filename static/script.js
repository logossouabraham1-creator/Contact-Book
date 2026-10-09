// =========================================
// 1. SELECT THE HTML ELEMENTS
// =========================================

const firstNameInput = document.querySelector("#first_name");
const lastNameInput = document.querySelector("#last_name");
const emailInput = document.querySelector("#email");
const phoneInput = document.querySelector("#phone");

const namePreview = document.querySelector("#name-preview");
const formMessage = document.querySelector("#form-message");
const contactForm = document.querySelector("#contact-form");


// =========================================
// 2. UPDATE THE LIVE NAME PREVIEW
// =========================================

function updateNamePreview() {

    // Read the values entered into the name fields.
    const firstName = firstNameInput.value.trim();
    const lastName = lastNameInput.value.trim();

    // Combine whichever names have been entered.
    const fullName = [firstName, lastName]
        .filter(name => name !== "")
        .join(" ");

    // Show the full name, or the default message.
    if (fullName === "") {
        namePreview.textContent =
            "Your full name will appear here.";
    } else {
        namePreview.textContent = fullName;
    }
}


// Update the preview whenever either name field changes.
firstNameInput.addEventListener("input", updateNamePreview);
lastNameInput.addEventListener("input", updateNamePreview);


// =========================================
// 3. VALIDATE THE CONTACT FIELDS
// =========================================

function validateContact() {

    // Get the current values from the input fields.
    const firstName = firstNameInput.value.trim();
    const lastName = lastNameInput.value.trim();
    const email = emailInput.value.trim();

    // Remove the previous status classes.
    formMessage.classList.remove("is-valid", "is-error");


    // Check whether a required field is empty.
    if (
        firstName === "" ||
        lastName === "" ||
        email === ""
    ) {
        formMessage.textContent =
            "Please complete all required fields.";

        formMessage.classList.add("is-error");

        return false;
    }


    // Check whether the email has a valid format.
    if (!emailInput.checkValidity()) {

        formMessage.textContent =
            "Please enter a valid email address.";

        formMessage.classList.add("is-error");

        return false;
    }


    // All required fields have passed our checks.
    formMessage.textContent =
        "Contact details look good!";

    formMessage.classList.add("is-valid");

    return true;
}


// Update the validation message while the user types.
firstNameInput.addEventListener("input", validateContact);
lastNameInput.addEventListener("input", validateContact);
emailInput.addEventListener("input", validateContact);


// =========================================
// 4. CHECK THE FORM WHEN IT IS SUBMITTED
// =========================================

contactForm.addEventListener("submit", function (event) {

    // Prevent submission if our validation fails.
    if (!validateContact()) {
        event.preventDefault();
    }

    /*
    If validation succeeds, we do not prevent the
    submission. The browser sends the form data
    to Flask using the POST request in for_app.html.
    */
});


// =========================================
// 5. SET THE CORRECT INITIAL STATE
// =========================================

// Initialise the preview and message when the page loads.
updateNamePreview();
validateContact();
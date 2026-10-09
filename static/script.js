// 1. Select the HTML elements
const firstNameInput = document.querySelector("#first_name");
const lastNameInput = document.querySelector("#last_name");
const emailInput = document.querySelector("#email");
const phoneInput = document.querySelector("#phone");

const button = document.querySelector("#add-button");
const namePreview = document.querySelector("#name-preview");
const formMessage = document.querySelector("#form-message");
const contactForm = document.querySelector("#contact-form");

// 2. Respond when the Add Contact button is clicked
button.addEventListener("click", function () {
    console.log("First name:", firstNameInput.value);
    console.log("Last name:", lastNameInput.value);
    console.log("Email:", emailInput.value);
    console.log("Phone:", phoneInput.value);

    console.log(
        "Name:",
        firstNameInput.value + " " + lastNameInput.value
    );
});



// 3. Update the full-name preview
function updateNamePreview() {
    const firstName = firstNameInput.value.trim();
    const lastName = lastNameInput.value.trim();

    if (firstName === "" && lastName === "") {
        namePreview.textContent = "Your full name will appear here.";
    } else {
        namePreview.textContent = firstName + " " + lastName;
    }
}

firstNameInput.addEventListener("input", updateNamePreview);
lastNameInput.addEventListener("input", updateNamePreview);


// 4. Validate the contact fields
function validateContact() {
    const firstName = firstNameInput.value.trim();
    const lastName = lastNameInput.value.trim();
    const email = emailInput.value.trim();

    if (firstName === "" || lastName === "" || email === "") {
        formMessage.textContent = "Please complete all required fields.";
    } else {
        formMessage.textContent = "Contact details look good!";
    }
}

firstNameInput.addEventListener("input", validateContact);
lastNameInput.addEventListener("input", validateContact);
emailInput.addEventListener("input", validateContact);

contactForm.addEventListener("submit" ,function () {
    console.log("The contact form is being submitted!")
})

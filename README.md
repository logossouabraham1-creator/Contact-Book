# Contact Book

A web-based Contact Book application built with Python and Flask. It allows users to add, view, edit, and delete contact information through a simple web interface.

## Live Demo

[View Contact Book](https://contact-book-1-lady.onrender.com/)

## Features

- Add new contacts.
- View saved contacts.
- Edit existing contact information.
- Delete contacts with a confirmation prompt.
- Validate required fields before saving.
- Store contact records in an SQLite database.
- Use unique database IDs to identify individual contacts.
- Automated tests for database operations and application routes.

## Technologies Used

- **Python** – Application logic.
- **Flask** – Web framework.
- **SQLite** – Database management.
- **HTML** – Page structure.
- **CSS** – Styling and presentation.
- **JavaScript** – Frontend interactions.
- **Jinja2** – Dynamic template rendering.
- **pytest** – Automated testing.
- **Gunicorn** – Production application server.

## Project Structure

```text
Contact-Book/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── Home.html
│   ├── about.html
│   ├── contact.html
│   └── edit_contact.html
├── static/
│   ├── script.js
│   └── style.css
└── tests/
    ├── conftest.py
    ├── test_app.py
    └── test_database.py
```

## Database Design

The application uses SQLite to store contact information in a table named `contacts`.

| Column | Data type | Description |
|---|---|---|
| id | INTEGER | Primary key, automatically generated |
| first_name | TEXT | Contact's first name |
| last_name | TEXT | Contact's last name |
| email | TEXT | Contact's email address |
| phone | TEXT | Contact's phone number |

The `id` column uniquely identifies each contact and is used when editing or deleting records.

The database table is automatically initialized when the application starts.

## Application Routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Display the homepage |
| GET | `/contacts` | Display contacts |
| POST | `/contacts` | Add a contact |
| GET | `/edit/<contact_id>` | Display the edit form |
| POST | `/edit/<contact_id>` | Update a contact |
| POST | `/delete/<contact_id>` | Delete a contact |
| GET | `/About` | Display the About page |

## Installation and Setup

### 1. Navigate into the project directory

```bash
cd Contact-Book
```

### 2. Create a virtual environment

```bash
python -m venv env
```

### 3. Activate the virtual environment

```bash
source env/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Running Automated Tests

Run the test suite using:

```bash
python -m pytest -v
```

The current test suite contains 18 tests covering:

- Adding and retrieving contacts.
- Updating and deleting contacts.
- Handling nonexistent contacts.
- Application page responses.
- Form validation.
- Contact editing and deletion.
- Rejection of GET requests for deletion.
- Displaying saved contact information.

## Storage

Contact information is stored in an SQLite database named `contacts.db`.

Unlike the original in-memory implementation, records are stored in a database rather than a temporary Python list.

**Deployment note:** Hosting platforms with ephemeral filesystems may not retain SQLite data after a restart or redeployment. Persistent database storage requires an appropriate persistent storage solution.

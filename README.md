# LoocRent - Rental Management System

A full-stack web application built with Python and Flask that demonstrates authentication, role-based access control (RBAC), database management, and rental workflows.

## Live Demo

[Visit LoocRent](https://loocrent-rental-management-system-production.up.railway.app/)

## Features

### Landlords
- Add new property listings.
- Update existing house information.
- Remove property listings.
- Search and view available houses.
- Rent available houses.
- View rental history.
- Return or cancel rentals.

### Tenants
- Search and view available houses.
- Rent available houses.
- View rental history.
- Return or cancel rentals.

## Technologies Used

- **Python** – Main programming language.
- **Flask** – Backend web framework.
- **Flask-WTF** – CSRF protection and form handling.
- **Werkzeug** – Password hashing and security utilities.
- **SQLite** – Relational database.

## Project Structure

```text
loocrent/
├── static/
│   ├── css/
│   │   ├── base.css
│   │   └── forms.css
│   └── images/
│       └── houses/
│           ├── house1.jpg
│           ├── house2.jpg
│           ├── house3.jpg
│           └── house4.jpg
│
├── templates/
│   ├── authentication/
│   │   ├── login.html
│   │   └── signup.html
│   │
│   ├── features/
│   │   ├── add_house.html
│   │   ├── houses.html
│   │   ├── landlord_registration.html
│   │   ├── rent_house.html
│   │   ├── rental_history.html
│   │   └── update_house.html
│   │
│   └── index.html
│
├── .env.example
├── .gitignore
├── app.py
├── CREDITS.md
├── database.py
├── logger.py
├── manager.py
├── models.py
└── README.md
├── requirements.txt
└── utils.py
```

## Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/geralddelarosa1707-dev/loocrent-rental-management-system.git
   ```
2. Navigate to the project directory:
   ```bash
   cd loocrent-rental-management-system
   ```
3. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   ```

   ### Windows (PowerShell):
   ```bash
   .\.venv\Scripts\Activate.ps1
   ```

   ### Linux / macOS / Termux:
   ```bash
   source ./.venv/bin/activate
   ```
4. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Configure the required environment variables in your .env file, including SECRET_KEY.
6. Start the application using your configured local server.

## Notes
- Developed as a learning and portfolio project.
- Focuses on practicing Flask, object-oriented programming (OOP), backend development, authentication, authorization, and SQLite database management.
- Deployed using Railway.

## Credits

Photograph credits and original sources are documented in [CREDITS.md](https://github.com/geralddelarosa1707-dev/loocrent-rental-management-system/blob/main/CREDITS.md)

## Author

**Gerald G. Dela Rosa**

Grade 12 Student | Aspiring Back-End Developer

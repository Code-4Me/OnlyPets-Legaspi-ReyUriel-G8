
# OnlyPets – Pet Care Management System

OnlyPets is a web-based pet care management system developed using Django and Supabase PostgreSQL. It helps pet owners manage their pets and keep track of their vaccination and medication records.

## Features

### Account Management
- User registration and login/logout
- Role-based dashboards for Pet Owners and Admins
- Profile viewing and editing

### Pet Management
- Add, view, edit, and delete pet profiles
- Store pet name, species, breed, and birth date
- Restrict pet records to their respective owners

### Care Records
- Add, view, edit, and delete vaccination and medication records
- Record care dates, next due dates, and notes
- Validate that the next due date is not earlier than the record date

## Technologies Used
- Python
- Django
- Supabase PostgreSQL
- HTML
- Git and GitHub

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root containing your database URL and Django secret key.

5. Apply migrations:

   ```bash
   python manage.py migrate
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

7. Open `http://127.0.0.1:8000/` in your browser.

## Running Tests

Run the automated tests for the pet management and care record features:

```bash
python manage.py test
```

## Environment Variables

The application requires:
- `DATABASE_URL`
- `SECRET_KEY`

Never commit your `.env` file or expose credentials.

## Project Repository

https://github.com/Code-4Me/OnlyPets-Legaspi-ReyUriel-G8

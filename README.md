# Blood Donor Management System

A Django web application for registering blood donors and helping people find
available donors by blood group, city, or name.

Built as a group project for the Django Web Development course.

## Features

- **Create** – Register a new blood donor with name, blood group, phone, optional email, city, and availability.
- **Read** – View all donors in a table, with summary counts (total and currently available).
- **Update** – Edit any donor's details from the *Edit* button.
- **Delete** – Remove a donor after a confirmation page.
- **Search** – Filter donors by blood group, city (partial, case-insensitive), and name. Filters can be combined.
- **Availability toggle** – Mark a donor as available or unavailable with one click.
- **Form validation** – Names must be at least 3 characters and may only contain letters, spaces, dots, hyphens and apostrophes, phone numbers must contain 7–15 digits, and email must be valid.
- **Admin panel** – Donors can also be managed at `/admin/`.

## Technologies

- Python  3.14.8  and Django 6.1.2
- SQLite database
- HTML, CSS, and Bootstrap 5 (loaded from CDN)

## Project Structure

```
BloodDonorSystem/
├── manage.py
├── BloodDonorSystem/        # Project settings and root URL configuration
│   ├── settings.py
│   └── urls.py
└── donors/                  # Main application
    ├── models.py            # BloodDonor model
    ├── forms.py             # DonorForm with validation rules
    ├── views.py             # list, create, update, delete, toggle views
    ├── urls.py              # App URL patterns
    ├── admin.py             # Admin registration
    ├── tests.py             # Model, form, CRUD and search tests
    ├── migrations/
    └── templates/donors/
        ├── base.html            # Shared layout (navbar, Bootstrap, messages)
        ├── donor_list.html      # Donor table and search form
        ├── donor_form.html      # Used for both register and edit
        └── donor_confirm_delete.html
```

## Data Model

`BloodDonor`

| Field           | Type         | Notes                                   |
|-----------------|--------------|-----------------------------------------|
| name            | CharField    | max 100 characters                      |
| blood_group     | CharField    | one of A+, A-, B+, AB+, AB-, O+, O-     |
| phone           | CharField    | max 20 characters                       |
| email           | EmailField   | optional                                |
| city            | CharField    | max 100 characters                      |
| available       | BooleanField | defaults to `True`                      |
| registered_date | DateTimeField| set automatically on creation           |

## Installation and Setup

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd BloodDonorSystem
   ```

2. **Create and activate a virtual environment** (recommended)

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install Django**

   ```bash
   pip install django
   ```

4. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

5. **(Optional) Create an admin account**

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

7. Open **http://127.0.0.1:8000/** in your browser.

## How to Use

| Task                    | Where                                                      |
|-------------------------|------------------------------------------------------------|
| See all donors          | Home page (`/`)                                            |
| Register a donor        | Click **+ Register New Donor**                             |
| Search donors           | Use the Name, City, and Blood group fields, then **Search**|
| Clear the search        | Click **Reset**                                            |
| Edit a donor            | Click **Edit** in the donor's row                          |
| Delete a donor          | Click **Delete**, then confirm                             |
| Mark available/unavail. | Click **Toggle Status** in the donor's row                 |

## Running the Tests

```bash
python manage.py test donors
```

## Team

## Team

| No. | Name                        | Role / Contribution                     |
|---|-------------------------------|-----------------------------------------|
| 1 | Abdiqani Maxamed Diiriye      | Project configuration and shared layout |
| 2 | Yaxye Khadar Maxamed          | Database model and admin                |
| 3 | Sharmake Clxakiin Maxamed     | Donor registration and validation       |
| 4 | Safa Xasan Axmed              | Donor directory interface               |
| 5 | Mulki Mustafe Nuur            | Donor update functionality              |
| 6 | Mayaa Guleed Xasan            | Donor deletion functionality            |
| 7 | Sadiiq Muuse Cilmi            | Testing and documentation               |
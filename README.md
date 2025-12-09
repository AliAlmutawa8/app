# HR Certification Management System

A Flask-based web application for managing employee certifications. HR staff can create certification templates with custom questions, and employees can submit requests to have their certifications approved and added to their records.

## Features

### For HR Users
- Create certification templates with custom questionnaires
- Review employee certification requests
- Approve or reject certification requests
- View all employees and their certifications
- Add new employees to the system
- Track certification statistics (pending, approved, rejected)

### For Employees
- Browse available certification templates
- Submit certification requests with completion date and answers
- Track status of submitted requests (pending, approved, rejected)
- View approved certifications on their record

## Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: Flask-Login
- **Frontend**: HTML5, CSS3 (embedded in templates)
- **Design**: Modern gradient UI with card-based layouts

## Project Structure

```
project_root/
│
├── app.py                          # Main Flask application
├── extensions.py                   # Database initialization
├── helpers.py                      # Helper functions (legacy)
├── models.py                       # Database models
├── seed.py                         # Database seeding script
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── .gitignore                      # Git ignore rules
│
├── routes/                         # Blueprint routes
│   ├── auth.py                     # Login/logout
│   ├── certifications.py          # Certification management
│   ├── employees.py                # Employee management
│   └── main.py                     # Home page
│
└── templates/                      # HTML templates
    ├── base.html                   # Base template with nav
    ├── login.html                  # Login page
    ├── home.html                   # Dashboard
    ├── cert_list.html              # List certifications
    ├── cert_new.html               # Create certification
    ├── cert_request.html           # Request certification
    ├── cert_review.html            # HR review requests
    ├── cert_my_requests.html       # Employee view requests
    ├── employees.html              # List employees
    ├── employee_new.html           # Add employee
    └── employee_detail.html        # Employee details
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd hr-certification-system
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Seed the database**
   ```bash
   python seed.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Access the application**
   
   Open your browser and navigate to: `http://127.0.0.1:5000`

## Test Users

After running `seed.py`, you can log in with these test accounts:

### HR Account
- **Email**: `hr1@example.com`
- **Password**: `password123`

### Employee Accounts
- **Email**: `emp1@example.com` | **Password**: `password123`
- **Email**: `alice.woods@company.com` | **Password**: `password123`
- **Email**: `bob.stone@company.com` | **Password**: `password123`

## Sample Certification Templates

The seed script creates three sample certification templates:

1. **First Aid & CPR** (Red Cross)
   - What is your certification number?
   - When did you complete the training?
   - Where did you complete the training?
   - What is the expiry date of your certification?

2. **Forklift Operator License** (OSHA)
   - What is your license number?
   - What type of forklift are you certified for?
   - Who was your training instructor?
   - What is the maximum load capacity you are certified for?

3. **Food Safety Handler** (Health Department)
   - What is your certification number?
   - When did you complete the course?
   - What score did you achieve on the exam?
   - List three key food safety practices you learned

## Usage Guide

### As an Employee

1. **Login** with employee credentials
2. Click **"Available Certifications"** in the navigation
3. Click on any certification to **request it**
4. Fill out the form:
   - Enter your full name
   - Select the completion date
   - Answer all required questions
5. Click **"Submit Request"**
6. Track your request status in **"My Requests"**

### As HR Staff

1. **Login** with HR credentials
2. Click **"Certifications"** to view/create templates
3. Click **"Requests"** to review pending requests
4. Review employee answers and either:
   - Click **"✓ Approve"** to add certification to employee record
   - Click **"✗ Reject"** to deny the request
5. Click **"Employees"** to view all employees and their certifications

## Database Models

### User
- Handles authentication for both HR and employees
- Fields: email, password_hash, role (hr/employee)

### Employee (Legacy)
- Optional tracking table for employee information
- Fields: first_name, last_name, email

### CertificationTemplate
- Defines certification types and required questions
- Fields: name, issuer, questions (JSON array)

### Certification
- Approved certifications for employees
- Fields: employee_id, name, issuer, issue_date, expiry_date, notes

### CertificationRequest
- Employee requests pending HR approval
- Fields: employee_id, cert_template_id, requested_date, answers (JSON), status

## Configuration

### Security Settings (app.py)
```python
app.config['SECRET_KEY'] = "dev-secret-key-change-in-production"
```
**Important**: Change the `SECRET_KEY` to a random string in production!

### Database
The application uses SQLite by default. The database file `app.db` is created automatically in the project root.

To use a different database:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://user:pass@localhost/dbname"
```

## Development

### Reset Database
To reset the database and re-seed with test data:
```bash
python seed.py
```

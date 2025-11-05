# University Database Management System

A Python-based CLI application for managing a university database with student, teacher, group, subject, and grade information. Built with SQLAlchemy ORM and PostgreSQL.

## Project Structure

```
goit-pythonweb-hw-06/
├── config.py          # Database configuration
├── models.py          # SQLAlchemy models
├── seed.py            # Database seeding with random data
├── my_select.py       # 10 required queries + 2 additional queries
├── main.py            # CLI CRUD application
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## Features

### Core Models
- **Students**: Student information with group assignment
- **Groups**: Student groups (3 created by default)
- **Teachers**: Teacher information
- **Subjects**: Courses with teacher assignment
- **Grades**: Student grades in subjects with timestamps

### CRUD Operations
- Create: Add new records to any model
- Read: List all records or query specific data
- Update: Modify existing records
- Remove: Delete records from the database

### Query Functions
10 required queries in `my_select.py`:
1. Top 5 students by average grade
2. Student with highest grade in a subject
3. Average score in group for a subject
4. Overall average grade in the system
5. Courses taught by a teacher
6. Students in a group
7. Grades of students in group for a subject
8. Average grade given by a teacher
9. Courses a student attends
10. Courses a teacher teaches to a student

Plus 2 advanced queries:
11. Average grade a teacher gives to a student
12. Last grades in a group for a subject

## Prerequisites

- Python 3.8+
- PostgreSQL running in Docker or locally

## Installation

### 1. Start PostgreSQL Docker Container

```bash
docker run --name some-postgres -p 5432:5432 -e POSTGRES_PASSWORD=mysecretpassword -d postgres
```

Wait for the container to be ready (check with `docker ps`).

### 2. Create Database

```bash
docker exec some-postgres psql -U postgres -c "CREATE DATABASE university;"
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize Database and Seed Data

```bash
python seed.py
```

This will:
- Create all database tables
- Clear any existing data
- Generate ~30-50 students in 3 groups
- Create 3-5 teachers
- Create 5-8 subjects
- Generate grades for each student

## Usage

### CLI Commands

#### Create Operations

**Create a Teacher:**
```bash
python main.py -a create -m Teacher -n 'Boris Johnson'
```

**Create a Group:**
```bash
python main.py -a create -m Group -n 'AD-101'
```

**Create a Student:**
```bash
python main.py -a create -m Student -n 'John Doe' -e 'john@example.com' --group-id 1
```

**Create a Subject:**
```bash
python main.py -a create -m Subject -n 'Mathematics' --teacher-id 1
```

**Create a Grade:**
```bash
python main.py -a create -m Grade -v 95 --student-id 1 --subject-id 1
```

#### List Operations

**List all Groups:**
```bash
python main.py -a list -m Group
```

**List all Teachers:**
```bash
python main.py -a list -m Teacher
```

**List all Students:**
```bash
python main.py -a list -m Student
```

**List all Subjects:**
```bash
python main.py -a list -m Subject
```

**List all Grades:**
```bash
python main.py -a list -m Grade
```

#### Update Operations

**Update a Teacher:**
```bash
python main.py -a update -m Teacher --id 1 -n 'New Name' -e 'newemail@example.com'
```

**Update a Group:**
```bash
python main.py -a update -m Group --id 1 -n 'AD-102'
```

**Update a Student:**
```bash
python main.py -a update -m Student --id 1 -n 'Jane Doe' --group-id 2
```

**Update a Grade:**
```bash
python main.py -a update -m Grade --id 1 -v 98
```

#### Remove Operations

**Remove a Group:**
```bash
python main.py -a remove -m Group --id 1
```

**Remove a Teacher:**
```bash
python main.py -a remove -m Teacher --id 1
```

**Remove a Student:**
```bash
python main.py -a remove -m Student --id 1
```

**Remove a Subject:**
```bash
python main.py -a remove -m Subject --id 1
```

**Remove a Grade:**
```bash
python main.py -a remove -m Grade --id 1
```

### Query Examples

Run queries from Python:

```python
from my_select import *

# Get top 5 students by average grade
top_students = select_1()

# Get student with highest grade in subject 1
best_student = select_2(subject_id=1)

# Get average grade in the stream
avg_grade = select_4()

# Get courses taught by teacher 1
courses = select_5(teacher_id=1)

# Get students in group 1
students = select_6(group_id=1)
```

## Database Schema

### Students
- id: Integer (PK)
- name: String
- email: String (unique)
- group_id: Integer (FK to Groups)
- created_at: DateTime

### Groups
- id: Integer (PK)
- name: String (unique)
- created_at: DateTime

### Teachers
- id: Integer (PK)
- name: String
- email: String (unique)
- created_at: DateTime

### Subjects
- id: Integer (PK)
- name: String
- teacher_id: Integer (FK to Teachers)
- description: Text
- created_at: DateTime

### Grades
- id: Integer (PK)
- value: Float (1-100)
- student_id: Integer (FK to Students)
- subject_id: Integer (FK to Subjects)
- created_at: DateTime

## Troubleshooting

### Connection Error
If you get a connection error, check:
1. PostgreSQL is running: `docker ps | grep postgres`
2. Database exists: `docker exec some-postgres psql -U postgres -l | grep university`
3. Database URL in `config.py` matches your setup

### Import Errors
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Reset Database
To clear all data and start fresh:
```bash
python seed.py
```

## Configuration

Edit `config.py` to change database connection settings:

```python
DATABASE_URL = "postgresql://user:password@host:port/database"
```

## Dependencies

- **SQLAlchemy** (2.0.23): ORM for database operations
- **psycopg2-binary** (2.9.9): PostgreSQL adapter
- **alembic** (1.12.1): Database migrations
- **faker** (20.1.0): Generate random test data

## Author

Created for Goit Python Web Development Course - Homework 06

## License

MIT

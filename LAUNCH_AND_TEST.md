# 🎓 University Database Management System - Launch & Test Guide

## Quick Overview

This project implements a complete University Database Management System with:
- 5 SQLAlchemy ORM models (Students, Groups, Teachers, Subjects, Grades)
- 12 database queries (10 required + 2 advanced)
- Full CRUD CLI application with argparse
- ~40 students with realistic data using Faker
- PostgreSQL database in Docker

---

## 🚀 How to Launch the Project

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**What installs:**
- SQLAlchemy==2.0.23 (ORM)
- psycopg2-binary==2.9.9 (PostgreSQL driver)
- alembic==1.12.1 (Migrations)
- faker==20.1.0 (Test data)

### Step 2: Start PostgreSQL Database

```bash
docker-compose up -d
```

This starts PostgreSQL on port 5433 with:
- User: `postgres`
- Password: `mysecretpassword`
- Database: `university`

Verify: `docker ps | grep postgres`

### Step 3: Initialize Database with Test Data

```bash
python seed.py
```

Creates 3 groups, 4 teachers, 5 subjects, 35 students, and 423 grades.

---

## ✅ How to Check the Work

### Test 1: Verify Data

```bash
python main.py -a list -m Group
python main.py -a list -m Teacher
python main.py -a list -m Student
```

### Test 2: Test CRUD Operations

**Create:**
```bash
python main.py -a create -m Teacher -n 'Dr. John Smith' -e 'john@uni.com'
python main.py -a create -m Group -n 'AD-104'
python main.py -a create -m Student -n 'Alice' -e 'alice@uni.com' --group-id 1
python main.py -a create -m Subject -n 'Python' --teacher-id 1
python main.py -a create -m Grade -v 92 --student-id 1 --subject-id 1
```

**Update:**
```bash
python main.py -a update -m Teacher --id 1 -n 'Prof. John Smith'
python main.py -a update -m Student --id 1 -e 'alice.new@uni.com'
python main.py -a update -m Grade --id 1 -v 95
```

**Delete:**
```bash
python main.py -a remove -m Grade --id 1
python main.py -a remove -m Student --id 1
python main.py -a remove -m Subject --id 1
python main.py -a remove -m Group --id 1
python main.py -a remove -m Teacher --id 1
```

### Test 3: Test Queries

```bash
# All 12 queries (select_1 through select_12)
python -c "from my_select import select_1; print(select_1())"
python -c "from my_select import select_2; print(select_2(subject_id=1))"
python -c "from my_select import select_3; print(select_3(subject_id=1, group_id=1))"
python -c "from my_select import select_4; print(f'Avg: {select_4():.2f}')"
python -c "from my_select import select_5; print(select_5(teacher_id=1))"
python -c "from my_select import select_6; print(select_6(group_id=1))"
python -c "from my_select import select_7; print(select_7(group_id=1, subject_id=1))"
python -c "from my_select import select_8; print(f'Avg: {select_8(teacher_id=1):.2f}')"
python -c "from my_select import select_9; print(select_9(student_id=1))"
python -c "from my_select import select_10; print(select_10(teacher_id=1, student_id=1))"
python -c "from my_select import select_11; print(select_11(teacher_id=1, student_id=1))"
python -c "from my_select import select_12; print(select_12(group_id=1, subject_id=1))"
```

### Test 4: Run Full Test Suite

```bash
python test_all.py
```

Should show all operations as PASSED ✓

### Test 5: CLI Help

```bash
python main.py -h
```

Shows all available commands and options.

---

## �� Project Files

```
Core Application:
  ✓ config.py         - Database configuration
  ✓ models.py         - 5 SQLAlchemy ORM models
  ✓ seed.py           - Data seeding with Faker
  ✓ my_select.py      - 12 query functions
  ✓ main.py           - CLI CRUD application

Configuration:
  ✓ requirements.txt  - Python dependencies
  ✓ docker-compose.yml - PostgreSQL Docker setup
  ✓ .env.example      - Environment template
  ✓ init_alembic.sh   - Alembic initialization

Testing & Docs:
  ✓ test_all.py       - Test suite
  ✓ LAUNCH_AND_TEST.md - This guide
  ✓ COMPLETION_REPORT.txt - Feature checklist
  ✓ FILE_GUIDE.txt    - File descriptions
```

---

## 🗄️ Database Schema

```
groups: id, name, created_at
teachers: id, name, email, created_at
subjects: id, name, teacher_id (FK), description, created_at
students: id, name, email, group_id (FK), created_at
grades: id, value (0-100), student_id (FK), subject_id (FK), created_at
```

---

## 📋 Features

✅ 5 SQLAlchemy ORM models with relationships
✅ 10 required + 2 advanced database queries
✅ 15 CRUD operations (Create, Read, Update, Delete for 5 models)
✅ CLI with argparse
✅ ~40 students with realistic Faker data
✅ PostgreSQL in Docker
✅ Full error handling & validation
✅ Type hints throughout
✅ Complete test coverage

---

## 🔧 Troubleshooting

**Database connection error?**
```bash
docker ps | grep postgres  # Check if running
docker-compose down && docker-compose up -d  # Restart
```

**Import errors?**
```bash
pip install --upgrade -r requirements.txt
```

**Reset database?**
```bash
docker-compose down -v && docker-compose up -d && python seed.py
```

---

## Summary

1. **Install**: `pip install -r requirements.txt`
2. **Start DB**: `docker-compose up -d`
3. **Seed Data**: `python seed.py`
4. **Verify**: `python test_all.py` or run individual tests above

✅ **Status: Complete and Ready**

---

*Last Updated: November 5, 2025*

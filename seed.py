from faker import Faker
from config import get_session
from models import Base, Group, Teacher, Subject, Student, Grade
from config import engine
import random

fake = Faker()

def init_database():
    """Create all tables in the database"""
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created")

def seed_groups(session):
    """Seed 3 groups"""
    groups_data = ['AD-101', 'AD-102', 'AD-103']
    groups = []
    
    for name in groups_data:
        group = Group(name=name)
        session.add(group)
        groups.append(group)
    
    session.commit()
    print(f"✓ Created {len(groups)} groups")
    return groups

def seed_teachers(session):
    """Seed 3-5 teachers"""
    num_teachers = random.randint(3, 5)
    teachers = []
    
    for _ in range(num_teachers):
        teacher = Teacher(
            name=fake.name(),
            email=fake.unique.email()
        )
        session.add(teacher)
        teachers.append(teacher)
    
    session.commit()
    print(f"✓ Created {len(teachers)} teachers")
    return teachers

def seed_subjects(session, teachers):
    """Seed 5-8 subjects"""
    subject_names = [
        'Mathematics', 'Physics', 'Chemistry', 'Biology',
        'English', 'History', 'Geography', 'Computer Science',
        'Literature', 'Art'
    ]
    
    num_subjects = random.randint(5, 8)
    subjects = []
    
    selected_subjects = random.sample(subject_names, num_subjects)
    
    for subject_name in selected_subjects:
        subject = Subject(
            name=subject_name,
            teacher_id=random.choice(teachers).id,
            description=fake.text(max_nb_chars=200)
        )
        session.add(subject)
        subjects.append(subject)
    
    session.commit()
    print(f"✓ Created {len(subjects)} subjects")
    return subjects

def seed_students(session, groups, subjects):
    """Seed 30-50 students"""
    num_students = random.randint(30, 50)
    students = []
    
    for _ in range(num_students):
        student = Student(
            name=fake.name(),
            email=fake.unique.email(),
            group_id=random.choice(groups).id
        )
        session.add(student)
        students.append(student)
    
    session.commit()
    print(f"✓ Created {len(students)} students")
    return students

def seed_grades(session, students, subjects):
    """Seed up to 20 grades for each student in all subjects"""
    grades_count = 0
    
    for student in students:
        num_grades = random.randint(5, 20)
        
        for _ in range(num_grades):
            grade = Grade(
                value=random.uniform(1, 100),
                student_id=student.id,
                subject_id=random.choice(subjects).id
            )
            session.add(grade)
            grades_count += 1
    
    session.commit()
    print(f"✓ Created {grades_count} grades")

def seed_database():
    """Run all seeding functions"""
    session = get_session()
    
    try:
        # Clear existing data
        from sqlalchemy import text
        session.execute(text("TRUNCATE TABLE grades, student_subject, students, subjects, teachers, groups RESTART IDENTITY CASCADE"))
        session.commit()
        print("✓ Database cleared")
        
        groups = seed_groups(session)
        teachers = seed_teachers(session)
        subjects = seed_subjects(session, teachers)
        students = seed_students(session, groups, subjects)
        seed_grades(session, students, subjects)
        
        print("\n✓ Database seeding completed successfully!")
        
    except Exception as e:
        session.rollback()
        print(f"✗ Error during seeding: {e}")
        raise
    finally:
        session.close()

if __name__ == '__main__':
    init_database()
    seed_database()

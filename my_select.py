from sqlalchemy import func, desc
from config import get_session
from models import Student, Grade, Subject, Group, Teacher

def select_1():
    """Find the 5 students with the highest average score in all subjects."""
    session = get_session()
    try:
        result = session.query(
            Student.id,
            Student.name,
            func.avg(Grade.value).label('avg_grade')
        ).join(Grade).group_by(Student.id).order_by(desc('avg_grade')).limit(5).all()
        
        return result
    finally:
        session.close()

def select_2(subject_id):
    """Find the student with the highest average score in a particular subject."""
    session = get_session()
    try:
        result = session.query(
            Student.id,
            Student.name,
            func.avg(Grade.value).label('avg_grade')
        ).join(Grade).filter(
            Grade.subject_id == subject_id
        ).group_by(Student.id).order_by(desc('avg_grade')).first()
        
        return result
    finally:
        session.close()

def select_3(subject_id, group_id):
    """Find the average score in groups in a particular subject."""
    session = get_session()
    try:
        result = session.query(
            Group.name,
            func.avg(Grade.value).label('avg_grade')
        ).select_from(Group).join(Student).join(Grade).filter(
            Grade.subject_id == subject_id,
            Student.group_id == group_id
        ).group_by(Group.id).all()
        
        return result
    finally:
        session.close()

def select_4():
    """Find the average score in the stream (across the entire grade table)."""
    session = get_session()
    try:
        result = session.query(
            func.avg(Grade.value).label('avg_grade')
        ).scalar()
        
        return result
    finally:
        session.close()

def select_5(teacher_id):
    """Find which courses a particular teacher teaches."""
    session = get_session()
    try:
        result = session.query(
            Subject.id,
            Subject.name
        ).filter(Subject.teacher_id == teacher_id).all()
        
        return result
    finally:
        session.close()

def select_6(group_id):
    """Find a list of students in a specific group."""
    session = get_session()
    try:
        result = session.query(
            Student.id,
            Student.name,
            Group.name.label('group_name')
        ).join(Group).filter(Student.group_id == group_id).all()
        
        return result
    finally:
        session.close()

def select_7(group_id, subject_id):
    """Find the grades of students in a specific group in a specific subject."""
    session = get_session()
    try:
        result = session.query(
            Student.name,
            Subject.name.label('subject_name'),
            Grade.value,
            Grade.created_at
        ).join(Student).join(Subject).filter(
            Student.group_id == group_id,
            Grade.subject_id == subject_id
        ).order_by(Student.name).all()
        
        return result
    finally:
        session.close()

def select_8(teacher_id):
    """Find the average grade that a specific teacher gave in his subjects."""
    session = get_session()
    try:
        result = session.query(
            func.avg(Grade.value).label('avg_grade')
        ).select_from(Teacher).join(Subject).join(Grade).filter(
            Teacher.id == teacher_id
        ).scalar()
        
        return result
    finally:
        session.close()

def select_9(student_id):
    """Find a list of courses that a specific student attends."""
    session = get_session()
    try:
        result = session.query(
            Subject.id,
            Subject.name,
            Teacher.name.label('teacher_name')
        ).join(Grade).join(Teacher).filter(
            Grade.student_id == student_id
        ).distinct().all()
        
        return result
    finally:
        session.close()

def select_10(teacher_id, student_id):
    """List of courses that a specific teacher teaches to a specific student."""
    session = get_session()
    try:
        result = session.query(
            Subject.id,
            Subject.name
        ).join(Grade).filter(
            Subject.teacher_id == teacher_id,
            Grade.student_id == student_id
        ).distinct().all()
        
        return result
    finally:
        session.close()


# Additional queries
def select_11(teacher_id, student_id):
    """The average grade that a specific teacher gives to a specific student."""
    session = get_session()
    try:
        result = session.query(
            func.avg(Grade.value).label('avg_grade')
        ).select_from(Grade).join(Subject).filter(
            Subject.teacher_id == teacher_id,
            Grade.student_id == student_id
        ).scalar()
        
        return result
    finally:
        session.close()

def select_12(group_id, subject_id):
    """Grades of students in a specific group in a specific subject in the last lesson."""
    session = get_session()
    try:
        result = session.query(
            Student.name,
            Grade.value,
            Grade.created_at
        ).join(Student).join(Subject).filter(
            Student.group_id == group_id,
            Grade.subject_id == subject_id
        ).order_by(desc(Grade.created_at)).limit(1).all()
        
        return result
    finally:
        session.close()


if __name__ == '__main__':
    # Test queries
    print("Testing Select Queries...")
    
    print("\n1. Top 5 students by average grade:")
    result = select_1()
    for row in result:
        print(f"   {row.name}: {row.avg_grade:.2f}")
    
    print("\n2. Student with highest average in subject 1:")
    result = select_2(1)
    if result:
        print(f"   {result.name}: {result.avg_grade:.2f}")
    
    print("\n4. Average grade across entire stream:")
    result = select_4()
    print(f"   {result:.2f}")
    
    print("\n✓ Query tests completed!")

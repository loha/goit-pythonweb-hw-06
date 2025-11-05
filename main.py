import argparse
import sys
from config import get_session
from models import Base, Group, Teacher, Subject, Student, Grade
from config import engine
from seed import init_database
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from datetime import datetime

# Initialize database
init_database()

class CRUD:
    """CRUD operations for all models"""
    
    @staticmethod
    def create_group(name):
        """Create a new group"""
        session = get_session()
        try:
            group = Group(name=name)
            session.add(group)
            session.commit()
            print(f"✓ Group '{name}' created successfully (ID: {group.id})")
            return group
        except IntegrityError:
            session.rollback()
            print(f"✗ Group '{name}' already exists")
        except Exception as e:
            session.rollback()
            print(f"✗ Error creating group: {e}")
        finally:
            session.close()

    @staticmethod
    def create_teacher(name, email=None):
        """Create a new teacher"""
        session = get_session()
        try:
            teacher = Teacher(name=name, email=email)
            session.add(teacher)
            session.commit()
            print(f"✓ Teacher '{name}' created successfully (ID: {teacher.id})")
            return teacher
        except IntegrityError:
            session.rollback()
            print(f"✗ Teacher with email '{email}' already exists")
        except Exception as e:
            session.rollback()
            print(f"✗ Error creating teacher: {e}")
        finally:
            session.close()

    @staticmethod
    def create_subject(name, teacher_id, description=None):
        """Create a new subject"""
        session = get_session()
        try:
            subject = Subject(name=name, teacher_id=teacher_id, description=description)
            session.add(subject)
            session.commit()
            print(f"✓ Subject '{name}' created successfully (ID: {subject.id})")
            return subject
        except Exception as e:
            session.rollback()
            print(f"✗ Error creating subject: {e}")
        finally:
            session.close()

    @staticmethod
    def create_student(name, email, group_id):
        """Create a new student"""
        session = get_session()
        try:
            student = Student(name=name, email=email, group_id=group_id)
            session.add(student)
            session.commit()
            print(f"✓ Student '{name}' created successfully (ID: {student.id})")
            return student
        except IntegrityError:
            session.rollback()
            print(f"✗ Student with email '{email}' already exists")
        except Exception as e:
            session.rollback()
            print(f"✗ Error creating student: {e}")
        finally:
            session.close()

    @staticmethod
    def create_grade(value, student_id, subject_id):
        """Create a new grade"""
        session = get_session()
        try:
            grade = Grade(value=value, student_id=student_id, subject_id=subject_id)
            session.add(grade)
            session.commit()
            print(f"✓ Grade created successfully (ID: {grade.id}, Value: {value})")
            return grade
        except Exception as e:
            session.rollback()
            print(f"✗ Error creating grade: {e}")
        finally:
            session.close()

    @staticmethod
    def list_groups():
        """List all groups"""
        session = get_session()
        try:
            groups = session.query(Group).all()
            if not groups:
                print("No groups found")
                return
            print(f"\n{'ID':<5} {'Name':<20} {'Created':<20} {'Students':<10}")
            print("-" * 55)
            for group in groups:
                student_count = len(group.students)
                print(f"{group.id:<5} {group.name:<20} {str(group.created_at):<20} {student_count:<10}")
        except Exception as e:
            print(f"✗ Error listing groups: {e}")
        finally:
            session.close()

    @staticmethod
    def list_teachers():
        """List all teachers"""
        session = get_session()
        try:
            teachers = session.query(Teacher).all()
            if not teachers:
                print("No teachers found")
                return
            print(f"\n{'ID':<5} {'Name':<30} {'Email':<30} {'Subjects':<10}")
            print("-" * 75)
            for teacher in teachers:
                subject_count = len(teacher.subjects)
                email = teacher.email or "N/A"
                print(f"{teacher.id:<5} {teacher.name:<30} {email:<30} {subject_count:<10}")
        except Exception as e:
            print(f"✗ Error listing teachers: {e}")
        finally:
            session.close()

    @staticmethod
    def list_subjects():
        """List all subjects"""
        session = get_session()
        try:
            subjects = session.query(Subject).all()
            if not subjects:
                print("No subjects found")
                return
            print(f"\n{'ID':<5} {'Name':<30} {'Teacher':<30} {'Grades':<10}")
            print("-" * 75)
            for subject in subjects:
                grade_count = len(subject.grades)
                print(f"{subject.id:<5} {subject.name:<30} {subject.teacher.name:<30} {grade_count:<10}")
        except Exception as e:
            print(f"✗ Error listing subjects: {e}")
        finally:
            session.close()

    @staticmethod
    def list_students():
        """List all students"""
        session = get_session()
        try:
            students = session.query(Student).all()
            if not students:
                print("No students found")
                return
            print(f"\n{'ID':<5} {'Name':<30} {'Email':<30} {'Group':<15} {'Grades':<10}")
            print("-" * 90)
            for student in students:
                grade_count = len(student.grades)
                email = student.email or "N/A"
                print(f"{student.id:<5} {student.name:<30} {email:<30} {student.group.name:<15} {grade_count:<10}")
        except Exception as e:
            print(f"✗ Error listing students: {e}")
        finally:
            session.close()

    @staticmethod
    def list_grades():
        """List all grades"""
        session = get_session()
        try:
            grades = session.query(Grade).all()
            if not grades:
                print("No grades found")
                return
            print(f"\n{'ID':<5} {'Value':<10} {'Student':<30} {'Subject':<30} {'Created':<20}")
            print("-" * 95)
            for grade in grades:
                print(f"{grade.id:<5} {grade.value:<10.2f} {grade.student.name:<30} {grade.subject.name:<30} {str(grade.created_at):<20}")
        except Exception as e:
            print(f"✗ Error listing grades: {e}")
        finally:
            session.close()

    @staticmethod
    def update_group(group_id, name):
        """Update a group"""
        session = get_session()
        try:
            group = session.query(Group).filter(Group.id == group_id).first()
            if not group:
                print(f"✗ Group with ID {group_id} not found")
                return
            group.name = name
            session.commit()
            print(f"✓ Group {group_id} updated successfully")
        except IntegrityError:
            session.rollback()
            print(f"✗ Group name '{name}' already exists")
        except Exception as e:
            session.rollback()
            print(f"✗ Error updating group: {e}")
        finally:
            session.close()

    @staticmethod
    def update_teacher(teacher_id, name=None, email=None):
        """Update a teacher"""
        session = get_session()
        try:
            teacher = session.query(Teacher).filter(Teacher.id == teacher_id).first()
            if not teacher:
                print(f"✗ Teacher with ID {teacher_id} not found")
                return
            if name:
                teacher.name = name
            if email:
                teacher.email = email
            session.commit()
            print(f"✓ Teacher {teacher_id} updated successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error updating teacher: {e}")
        finally:
            session.close()

    @staticmethod
    def update_subject(subject_id, name=None, teacher_id=None):
        """Update a subject"""
        session = get_session()
        try:
            subject = session.query(Subject).filter(Subject.id == subject_id).first()
            if not subject:
                print(f"✗ Subject with ID {subject_id} not found")
                return
            if name:
                subject.name = name
            if teacher_id:
                subject.teacher_id = teacher_id
            session.commit()
            print(f"✓ Subject {subject_id} updated successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error updating subject: {e}")
        finally:
            session.close()

    @staticmethod
    def update_student(student_id, name=None, email=None, group_id=None):
        """Update a student"""
        session = get_session()
        try:
            student = session.query(Student).filter(Student.id == student_id).first()
            if not student:
                print(f"✗ Student with ID {student_id} not found")
                return
            if name:
                student.name = name
            if email:
                student.email = email
            if group_id:
                student.group_id = group_id
            session.commit()
            print(f"✓ Student {student_id} updated successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error updating student: {e}")
        finally:
            session.close()

    @staticmethod
    def update_grade(grade_id, value):
        """Update a grade"""
        session = get_session()
        try:
            grade = session.query(Grade).filter(Grade.id == grade_id).first()
            if not grade:
                print(f"✗ Grade with ID {grade_id} not found")
                return
            grade.value = value
            session.commit()
            print(f"✓ Grade {grade_id} updated successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error updating grade: {e}")
        finally:
            session.close()

    @staticmethod
    def remove_group(group_id):
        """Remove a group"""
        session = get_session()
        try:
            group = session.query(Group).filter(Group.id == group_id).first()
            if not group:
                print(f"✗ Group with ID {group_id} not found")
                return
            session.delete(group)
            session.commit()
            print(f"✓ Group {group_id} removed successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error removing group: {e}")
        finally:
            session.close()

    @staticmethod
    def remove_teacher(teacher_id):
        """Remove a teacher"""
        session = get_session()
        try:
            teacher = session.query(Teacher).filter(Teacher.id == teacher_id).first()
            if not teacher:
                print(f"✗ Teacher with ID {teacher_id} not found")
                return
            session.delete(teacher)
            session.commit()
            print(f"✓ Teacher {teacher_id} removed successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error removing teacher: {e}")
        finally:
            session.close()

    @staticmethod
    def remove_subject(subject_id):
        """Remove a subject"""
        session = get_session()
        try:
            subject = session.query(Subject).filter(Subject.id == subject_id).first()
            if not subject:
                print(f"✗ Subject with ID {subject_id} not found")
                return
            session.delete(subject)
            session.commit()
            print(f"✓ Subject {subject_id} removed successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error removing subject: {e}")
        finally:
            session.close()

    @staticmethod
    def remove_student(student_id):
        """Remove a student"""
        session = get_session()
        try:
            student = session.query(Student).filter(Student.id == student_id).first()
            if not student:
                print(f"✗ Student with ID {student_id} not found")
                return
            session.delete(student)
            session.commit()
            print(f"✓ Student {student_id} removed successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error removing student: {e}")
        finally:
            session.close()

    @staticmethod
    def remove_grade(grade_id):
        """Remove a grade"""
        session = get_session()
        try:
            grade = session.query(Grade).filter(Grade.id == grade_id).first()
            if not grade:
                print(f"✗ Grade with ID {grade_id} not found")
                return
            session.delete(grade)
            session.commit()
            print(f"✓ Grade {grade_id} removed successfully")
        except Exception as e:
            session.rollback()
            print(f"✗ Error removing grade: {e}")
        finally:
            session.close()


def main():
    parser = argparse.ArgumentParser(
        description='University Database Management System',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py -a create -m Teacher -n 'Boris Johnson'
  python main.py -a create -m Group -n 'AD-101'
  python main.py -a create -m Student -n 'John Doe' -e 'john@example.com' --group-id 1
  python main.py -a create -m Subject -n 'Mathematics' --teacher-id 1
  python main.py -a create -m Grade -v 95 --student-id 1 --subject-id 1
  python main.py -a list -m Teacher
  python main.py -a list -m Group
  python main.py -a update -m Teacher --id 1 -n 'New Name'
  python main.py -a remove -m Group --id 1
        """
    )
    
    parser.add_argument('-a', '--action', choices=['create', 'list', 'update', 'remove'],
                        required=True, help='CRUD action to perform')
    parser.add_argument('-m', '--model', choices=['Group', 'Teacher', 'Subject', 'Student', 'Grade'],
                        required=True, help='Database model to operate on')
    parser.add_argument('-n', '--name', help='Name (for create/update)')
    parser.add_argument('-e', '--email', help='Email (for create/update)')
    parser.add_argument('--id', type=int, help='Record ID (for update/remove)')
    parser.add_argument('-v', '--value', type=float, help='Grade value (for grade create/update)')
    parser.add_argument('--teacher-id', type=int, help='Teacher ID (for subject)')
    parser.add_argument('--student-id', type=int, help='Student ID (for grade)')
    parser.add_argument('--subject-id', type=int, help='Subject ID (for grade)')
    parser.add_argument('--group-id', type=int, help='Group ID (for student)')
    
    args = parser.parse_args()
    
    crud = CRUD()
    
    # CREATE operations
    if args.action == 'create':
        if args.model == 'Group':
            if not args.name:
                print("✗ --name is required for creating a Group")
                return
            crud.create_group(args.name)
        elif args.model == 'Teacher':
            if not args.name:
                print("✗ --name is required for creating a Teacher")
                return
            crud.create_teacher(args.name, args.email)
        elif args.model == 'Subject':
            if not args.name or not args.teacher_id:
                print("✗ --name and --teacher-id are required for creating a Subject")
                return
            crud.create_subject(args.name, args.teacher_id)
        elif args.model == 'Student':
            if not args.name or not args.group_id:
                print("✗ --name and --group-id are required for creating a Student")
                return
            crud.create_student(args.name, args.email, args.group_id)
        elif args.model == 'Grade':
            if args.value is None or not args.student_id or not args.subject_id:
                print("✗ -v/--value, --student-id, and --subject-id are required for creating a Grade")
                return
            crud.create_grade(args.value, args.student_id, args.subject_id)
    
    # LIST operations
    elif args.action == 'list':
        if args.model == 'Group':
            crud.list_groups()
        elif args.model == 'Teacher':
            crud.list_teachers()
        elif args.model == 'Subject':
            crud.list_subjects()
        elif args.model == 'Student':
            crud.list_students()
        elif args.model == 'Grade':
            crud.list_grades()
    
    # UPDATE operations
    elif args.action == 'update':
        if not args.id:
            print("✗ --id is required for update operation")
            return
        if args.model == 'Group':
            if not args.name:
                print("✗ --name is required for updating a Group")
                return
            crud.update_group(args.id, args.name)
        elif args.model == 'Teacher':
            crud.update_teacher(args.id, args.name, args.email)
        elif args.model == 'Subject':
            crud.update_subject(args.id, args.name, args.teacher_id)
        elif args.model == 'Student':
            crud.update_student(args.id, args.name, args.email, args.group_id)
        elif args.model == 'Grade':
            if args.value is None:
                print("✗ -v/--value is required for updating a Grade")
                return
            crud.update_grade(args.id, args.value)
    
    # REMOVE operations
    elif args.action == 'remove':
        if not args.id:
            print("✗ --id is required for remove operation")
            return
        if args.model == 'Group':
            crud.remove_group(args.id)
        elif args.model == 'Teacher':
            crud.remove_teacher(args.id)
        elif args.model == 'Subject':
            crud.remove_subject(args.id)
        elif args.model == 'Student':
            crud.remove_student(args.id)
        elif args.model == 'Grade':
            crud.remove_grade(args.id)


if __name__ == '__main__':
    main()

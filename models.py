from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Table, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

# Association table for many-to-many relationship between students and subjects
student_subject = Table(
    'student_subject',
    Base.metadata,
    Column('student_id', Integer, ForeignKey('students.id', ondelete='CASCADE'), primary_key=True),
    Column('subject_id', Integer, ForeignKey('subjects.id', ondelete='CASCADE'), primary_key=True)
)


class Group(Base):
    __tablename__ = 'groups'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    
    # Relationships
    students = relationship('Student', back_populates='group')
    
    def __repr__(self):
        return f"<Group(id={self.id}, name='{self.name}')>"


class Teacher(Base):
    __tablename__ = 'teachers'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    email = Column(String(120), unique=True, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    
    # Relationships
    subjects = relationship('Subject', back_populates='teacher')
    
    def __repr__(self):
        return f"<Teacher(id={self.id}, name='{self.name}')>"


class Subject(Base):
    __tablename__ = 'subjects'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    teacher_id = Column(Integer, ForeignKey('teachers.id', ondelete='CASCADE'), nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    
    # Relationships
    teacher = relationship('Teacher', back_populates='subjects')
    grades = relationship('Grade', back_populates='subject')
    
    def __repr__(self):
        return f"<Subject(id={self.id}, name='{self.name}', teacher_id={self.teacher_id})>"


class Student(Base):
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    email = Column(String(120), unique=True, nullable=True)
    group_id = Column(Integer, ForeignKey('groups.id', ondelete='CASCADE'), nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    
    # Relationships
    group = relationship('Group', back_populates='students')
    grades = relationship('Grade', back_populates='student', cascade='all, delete-orphan')
    subjects = relationship('Subject', secondary=student_subject, backref='students_list')
    
    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}', group_id={self.group_id})>"


class Grade(Base):
    __tablename__ = 'grades'
    
    id = Column(Integer, primary_key=True)
    value = Column(Float, nullable=False)  # Grade value (e.g., 1-100 or 1-5)
    student_id = Column(Integer, ForeignKey('students.id', ondelete='CASCADE'), nullable=False)
    subject_id = Column(Integer, ForeignKey('subjects.id', ondelete='CASCADE'), nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    
    # Relationships
    student = relationship('Student', back_populates='grades')
    subject = relationship('Subject', back_populates='grades')
    
    def __repr__(self):
        return f"<Grade(id={self.id}, value={self.value}, student_id={self.student_id}, subject_id={self.subject_id})>"

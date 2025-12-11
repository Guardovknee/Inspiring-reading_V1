import os
import django
from django.utils import timezone
from datetime import timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from portal.models import User, Course, Assignment, Enrollment

def create_demo_data():
    print("Creating demo data...")

    # Create Teacher
    teacher, created = User.objects.get_or_create(username='teacher', defaults={
        'email': 'teacher@example.com',
        'first_name': 'John',
        'last_name': 'Keats',
        'role': 'teacher'
    })
    if created:
        teacher.set_password('password123')
        teacher.save()
        print(f"Created teacher: {teacher.username}")

    # Create Student
    student, created = User.objects.get_or_create(username='student', defaults={
        'email': 'student@example.com',
        'first_name': 'Alice',
        'last_name': 'Wonderland',
        'role': 'student'
    })
    if created:
        student.set_password('password123')
        student.save()
        print(f"Created student: {student.username}")

    # Create Admin
    admin, created = User.objects.get_or_create(username='admin', defaults={
        'email': 'admin@example.com',
        'role': 'admin',
        'is_staff': True,
        'is_superuser': True
    })
    if created:
        admin.set_password('password123')
        admin.save()
        print(f"Created admin: {admin.username}")

    # Create Courses
    courses_data = [
        {'title': 'Introduction to Computer Science', 'code': 'CS101', 'credits': 4, 'desc': 'Basics of algos.'},
        {'title': 'Advanced Mathematics', 'code': 'MATH202', 'credits': 3, 'desc': 'Calculus and beyond.'},
        {'title': 'World History', 'code': 'HIST101', 'credits': 2, 'desc': 'History of everything.'},
    ]

    for c_data in courses_data:
        course, created = Course.objects.get_or_create(code=c_data['code'], defaults={
            'title': c_data['title'],
            'description': c_data['desc'],
            'credits': c_data['credits'],
            'teacher': teacher,
            'semester': 'Fall 2025'
        })
        if created:
            print(f"Created course: {course.title}")

            # Enroll student
            Enrollment.objects.get_or_create(student=student, course=course)

            # Create Assignments
            Assignment.objects.create(
                course=course,
                title=f"Midterm Project for {course.code}",
                description="Complete the project.",
                due_date=timezone.now() + timedelta(days=7),
                max_points=100
            )
            Assignment.objects.create(
                course=course,
                title=f"Final Exam for {course.code}",
                description="Final exam.",
                due_date=timezone.now() + timedelta(days=30),
                max_points=100
            )

    print("Demo data created successfully.")

if __name__ == '__main__':
    create_demo_data()

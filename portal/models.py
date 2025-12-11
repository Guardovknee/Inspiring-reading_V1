from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """Custom User Model"""
    ROLES = (
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=ROLES, default='student')
    middle_name = models.CharField("Middle Name", max_length=100, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True, verbose_name="About")

    @property
    def is_student(self):
        return self.role == 'student'

    @property
    def is_teacher(self):
        return self.role == 'teacher'

class Course(models.Model):
    """Course Model"""
    title = models.CharField("Title", max_length=200)
    code = models.CharField("Course Code", max_length=20, unique=True)
    description = models.TextField("Description")
    credits = models.PositiveIntegerField("ECTS Credits", default=3)
    teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='courses_teaching')
    semester = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.code} - {self.title}"

class Enrollment(models.Model):
    """Student Enrollment in a Course"""
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    date_enrolled = models.DateTimeField(auto_now_add=True)
    final_grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        unique_together = ('student', 'course')

class Assignment(models.Model):
    """Assignment within a Course"""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assignments')
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateTimeField("Due Date")
    max_points = models.IntegerField(default=100)

    def __str__(self):
        return self.title

class Submission(models.Model):
    """Student Submission"""
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to='submissions/%Y/%m/%d/', blank=True, null=True)
    text_content = models.TextField(blank=True, verbose_name="Text Answer")
    submitted_at = models.DateTimeField(auto_now_add=True)
    grade = models.IntegerField(null=True, blank=True)
    feedback = models.TextField(blank=True, verbose_name="Teacher Feedback")

    class Meta:
        ordering = ['-submitted_at']
        unique_together = ('assignment', 'student')

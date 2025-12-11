from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course, Assignment, Enrollment

@login_required
def dashboard(request):
    # Determine user role and fetch appropriate data
    if request.user.role == 'student':
        # Get courses the student is enrolled in
        enrollments = Enrollment.objects.filter(student=request.user)
        courses = [e.course for e in enrollments]

        # Get assignments for these courses, ordered by due date
        assignments = Assignment.objects.filter(course__in=courses).order_by('due_date')
    else:
        # For teachers/admins, show all or teaching courses
        courses = Course.objects.all()
        assignments = []

    return render(request, 'portal/dashboard.html', {
        'courses': courses,
        'assignments': assignments,
    })

@login_required
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    assignments = Assignment.objects.filter(course=course).order_by('due_date')
    return render(request, 'portal/course_detail.html', {
        'course': course,
        'assignments': assignments,
    })

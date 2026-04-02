from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import User
from .forms import MessageForm, SubmissionForm
from .models import (
    Announcement,
    Assignment,
    AttendanceRecord,
    Conversation,
    Course,
    Enrollment,
    Grade,
    Message,
    Notification,
    ScheduleItem,
    Submission,
)

DAY_MAP = {
    'Monday': 'mon',
    'Tuesday': 'tue',
    'Wednesday': 'wed',
    'Thursday': 'thu',
    'Friday': 'fri',
    'Saturday': 'sat',
    'Sunday': 'sun',
}

def _student_enrollments(user):
    return Enrollment.objects.select_related('course', 'course__teacher').filter(student=user)

@login_required
def dashboard(request):
    enrollments = _student_enrollments(request.user)
    course_ids = list(enrollments.values_list('course_id', flat=True))
    today_code = DAY_MAP[date.today().strftime('%A')]

    latest_grades = Grade.objects.filter(enrollment__student=request.user).select_related('enrollment__course')[:5]
    today_schedule = ScheduleItem.objects.filter(course_id__in=course_ids, day_of_week=today_code).select_related('course')
    upcoming_assignments = Assignment.objects.filter(course_id__in=course_ids, status=Assignment.Status.PUBLISHED).order_by('due_date')[:5]
    announcements = Announcement.objects.filter(Q(course__in=course_ids) | Q(course__isnull=True)).select_related('course')[:6]
    attendance = AttendanceRecord.objects.filter(enrollment__student=request.user)
    present_count = attendance.filter(status=AttendanceRecord.Status.PRESENT).count()
    total_attendance = attendance.count() or 1
    attendance_rate = round(present_count / total_attendance * 100, 1)

    grade_stats = Grade.objects.filter(enrollment__student=request.user).aggregate(avg=Avg('score'))
    stats = {
        'courses': enrollments.count(),
        'avg_grade': round(float(grade_stats['avg'] or 0), 1),
        'upcoming': upcoming_assignments.count(),
        'attendance_rate': attendance_rate,
    }
    return render(request, 'diary/dashboard.html', {
        'stats': stats,
        'enrollments': enrollments[:4],
        'today_schedule': today_schedule,
        'upcoming_assignments': upcoming_assignments,
        'announcements': announcements,
        'latest_grades': latest_grades,
    })

@login_required
def course_list(request):
    query = request.GET.get('q', '').strip()
    enrollments = _student_enrollments(request.user)
    if query:
        enrollments = enrollments.filter(Q(course__title__icontains=query) | Q(course__code__icontains=query))
    return render(request, 'diary/course_list.html', {'enrollments': enrollments.order_by('course__code'), 'query': query})

@login_required
def course_detail(request, course_id):
    enrollment = get_object_or_404(_student_enrollments(request.user), course_id=course_id)
    grades = enrollment.grades.all()
    assignments = enrollment.course.assignments.filter(status=Assignment.Status.PUBLISHED)
    announcements = enrollment.course.announcements.all()[:10]
    attendance = enrollment.attendance_records.all()[:10]
    total = grades.aggregate(total_score=Sum('score'), total_max=Sum('max_score'))
    total_score = float(total['total_score'] or 0)
    total_max = float(total['total_max'] or 0)
    percent = round(total_score / total_max * 100, 1) if total_max else 0
    return render(request, 'diary/course_detail.html', {
        'enrollment': enrollment,
        'grades': grades,
        'assignments': assignments,
        'announcements': announcements,
        'attendance': attendance,
        'percent': percent,
    })

@login_required
def grades_view(request):
    enrollments = _student_enrollments(request.user)
    data = []
    for enrollment in enrollments:
        grades = enrollment.grades.all()
        total = grades.aggregate(total_score=Sum('score'), total_max=Sum('max_score'))
        total_score = float(total['total_score'] or 0)
        total_max = float(total['total_max'] or 0)
        percent = round(total_score / total_max * 100, 1) if total_max else 0
        data.append({'enrollment': enrollment, 'grades': grades, 'percent': percent})
    return render(request, 'diary/grades.html', {'data': data})

@login_required
def schedule_view(request):
    enrollments = _student_enrollments(request.user)
    schedule_items = ScheduleItem.objects.filter(course__in=enrollments.values_list('course_id', flat=True)).select_related('course')
    return render(request, 'diary/schedule.html', {'schedule_items': schedule_items})

@login_required
def attendance_view(request):
    enrollments = _student_enrollments(request.user)
    rows = []
    for enrollment in enrollments:
        records = enrollment.attendance_records.all()
        total = records.count() or 1
        present = records.filter(status=AttendanceRecord.Status.PRESENT).count()
        rate = round(present / total * 100, 1)
        rows.append({'enrollment': enrollment, 'records': records[:6], 'rate': rate})
    return render(request, 'diary/attendance.html', {'rows': rows})

@login_required
def assignments_view(request):
    enrollments = _student_enrollments(request.user)
    assignments = Assignment.objects.filter(course__in=enrollments.values_list('course_id', flat=True), status=Assignment.Status.PUBLISHED).select_related('course')
    submissions = {s.assignment_id: s for s in Submission.objects.filter(student=request.user, assignment__in=assignments)}
    return render(request, 'diary/assignments.html', {'assignments': assignments, 'submissions': submissions})

@login_required
def assignment_detail(request, assignment_id):
    assignment = get_object_or_404(Assignment.objects.select_related('course'), pk=assignment_id, status=Assignment.Status.PUBLISHED)
    if not Enrollment.objects.filter(student=request.user, course=assignment.course).exists() and not request.user.is_staff:
        messages.error(request, 'Нет доступа к заданию.')
        return redirect('diary:assignments')
    submission = Submission.objects.filter(assignment=assignment, student=request.user).first()
    form = SubmissionForm(request.POST or None, request.FILES or None, instance=submission)
    if request.method == 'POST':
        if form.is_valid():
            sub = form.save(commit=False)
            sub.assignment = assignment
            sub.student = request.user
            sub.save()
            Notification.objects.create(
                user=request.user,
                title='Задание отправлено',
                body=f'Ты отправил: {assignment.title}',
                link='/assignments/',
            )
            messages.success(request, 'Задание отправлено.')
            return redirect('diary:assignment_detail', assignment_id=assignment.id)
    return render(request, 'diary/assignment_detail.html', {'assignment': assignment, 'form': form, 'submission': submission})

@login_required
def announcements_view(request):
    enrollments = _student_enrollments(request.user)
    announcements = Announcement.objects.filter(Q(course__in=enrollments.values_list('course_id', flat=True)) | Q(course__isnull=True)).select_related('course')
    return render(request, 'diary/announcements.html', {'announcements': announcements})

@login_required
def notifications_view(request):
    notifications = Notification.objects.filter(user=request.user)
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return render(request, 'diary/notifications.html', {'notifications': notifications})

@login_required
def conversations_view(request):
    conversations = request.user.conversations.prefetch_related('participants', 'messages').all()
    return render(request, 'diary/messages.html', {'conversations': conversations})

@login_required
def conversation_detail(request, conversation_id):
    conversation = get_object_or_404(Conversation.objects.prefetch_related('participants', 'messages__sender'), pk=conversation_id, participants=request.user)
    form = MessageForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        message = form.save(commit=False)
        message.conversation = conversation
        message.sender = request.user
        message.save()
        for user in conversation.participants.exclude(id=request.user.id):
            Notification.objects.create(
                user=user,
                title='Новое сообщение',
                body=f'{request.user.username}: {message.body[:60]}',
                link=f'/messages/{conversation.id}/',
            )
        messages.success(request, 'Сообщение отправлено.')
        return redirect('diary:conversation_detail', conversation_id=conversation.id)
    return render(request, 'diary/conversation_detail.html', {'conversation': conversation, 'form': form})

def teacher_required(user):
    return user.is_authenticated and (user.role in [User.Roles.TEACHER, User.Roles.ADMIN] or user.is_staff)

@login_required
def teacher_panel(request):
    if not teacher_required(request.user):
        messages.error(request, 'Доступ только для преподавателя/админа.')
        return redirect('diary:dashboard')
    courses = Course.objects.filter(Q(teacher=request.user) | Q(teacher__isnull=True, teacher_name=request.user.username) if False else Q(teacher=request.user)).distinct()
    if request.user.is_staff and not courses.exists():
        courses = Course.objects.all()
    assignments = Assignment.objects.filter(Q(created_by=request.user) | Q(course__teacher=request.user))
    submissions = Submission.objects.filter(assignment__course__teacher=request.user) if request.user.role == User.Roles.TEACHER else Submission.objects.all()
    return render(request, 'diary/teacher_panel.html', {
        'courses': courses,
        'assignments_count': assignments.count(),
        'submissions_count': submissions.count(),
        'recent_submissions': submissions.select_related('assignment', 'student')[:10],
    })

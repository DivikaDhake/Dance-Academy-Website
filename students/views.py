from functools import wraps
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from .models import Student, AcademyDetails, Coach
from .forms import StudentRegistrationForm, AdminLoginForm, PricingForm, ContactForm, CoachForm


def admin_required(view):
    @wraps(view)
    @never_cache
    def wrapped(request, *args, **kwargs):
        if not (request.user.is_authenticated and request.user.is_active and request.user.is_staff and request.user.is_superuser):
            return redirect('admin_login')
        return view(request, *args, **kwargs)
    return wrapped


def home(request):
    return render(request, 'students/home.html')


def register(request):
    form = StudentRegistrationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('thank_you')
    return render(request, 'students/register.html', {'form': form})


def thank_you(request):
    return render(request, 'students/thank_you.html')


def about(request):
    return render(request, 'students/about.html', {'details': AcademyDetails.objects.filter(pk=1).first()})


def contact(request):
    return render(request, 'students/contact.html', {'details': AcademyDetails.objects.filter(pk=1).first(), 'coaches': Coach.objects.order_by('id')})


class AdminLogin(LoginView):
    template_name = 'students/admin_login.html'
    authentication_form = AdminLoginForm
    def get_success_url(self):
        return str(reverse_lazy('dashboard'))


class AdminPasswordChange(PasswordChangeView):
    template_name = 'students/management_form.html'
    success_url = reverse_lazy('dashboard')
    extra_context = {'heading': 'Change password', 'submit_label': 'Update password'}
    def form_valid(self, form):
        messages.success(self.request, 'Password updated successfully.')
        return super().form_valid(form)


@admin_required
def dashboard(request):
    return render(request, 'students/dashboard.html', {'student_count': Student.objects.count(), 'coach_count': Coach.objects.count()})


@admin_required
def manage_students(request):
    q = request.GET.get('q', '').strip()[:100]
    students = Student.objects.order_by('-date', '-id')
    if q:
        students = students.filter(Q(name__icontains=q) | Q(email__icontains=q) | Q(style__icontains=q))
    return render(request, 'students/student_list.html', {'students': students, 'q': q})


def edit_form(request, form_class, instance, heading, destination):
    form = form_class(request.POST if request.method == 'POST' else None, instance=instance)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Changes saved successfully.')
        return redirect(destination)
    return render(request, 'students/management_form.html', {'form': form, 'heading': heading, 'cancel_url': destination})


@admin_required
def edit_student(request, pk):
    return edit_form(request, StudentRegistrationForm, get_object_or_404(Student, pk=pk), 'Edit student', 'students_list')


@admin_required
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student removed.')
        return redirect('students_list')
    return render(request, 'students/confirm_delete.html', {'object': student, 'cancel_url': 'students_list'})


@admin_required
def pricing(request):
    details, _ = AcademyDetails.objects.get_or_create(pk=1)
    return edit_form(request, PricingForm, details, 'Edit pricing and offers', 'dashboard')


@admin_required
def manage_contact(request):
    details, _ = AcademyDetails.objects.get_or_create(pk=1)
    return edit_form(request, ContactForm, details, 'Edit academy contact details', 'manage_coaches')


@admin_required
def manage_coaches(request):
    return render(request, 'students/manage_coaches.html', {'coaches': Coach.objects.order_by('id')})


@admin_required
def edit_coach(request, pk=None):
    coach = get_object_or_404(Coach, pk=pk) if pk is not None else None
    return edit_form(request, CoachForm, coach, 'Edit coach' if coach else 'Add coach', 'manage_coaches')


@admin_required
def delete_coach(request, pk):
    coach = get_object_or_404(Coach, pk=pk)
    if request.method == 'POST':
        coach.delete()
        messages.success(request, 'Coach removed.')
        return redirect('manage_coaches')
    return render(request, 'students/confirm_delete.html', {'object': coach, 'cancel_url': 'manage_coaches'})


@require_POST
def admin_logout(request):
    logout(request)
    return redirect('home')

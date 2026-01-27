
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.views import View
from .models import Student, Group
from django.views.generic import ListView


import random
from django.contrib.auth.models import User
from django.contrib import messages
from .models import EmailCode
from django.core.mail import send_mail
from django.conf import settings



class StudentView(ListView):
    model = Student
    template_name = 'student.html'
    context_object_name = 'students'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['groups'] = Group.objects.all()
        return context

class StudentCreateView(View):
    def post(self, request):
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        birth_date = request.POST.get('birth_date')
        passport = request.POST.get('passport')
        gender = request.POST.get('gender')
        status = request.POST.get('status', 'Faol')
        group_id = request.POST.get('group')
        image = request.FILES.get('image')

        try:
            group_obj = Group.objects.get(id=group_id)
            Student.objects.create(
                full_name=full_name, phone=phone, birth_date=birth_date,
                passport=passport, gender=gender, status=status,
                group=group_obj, image=image
            )
        except (Group.DoesNotExist, ValueError):
            pass

        return redirect('index')

class StudentDetailView(View):
    def get(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        return render(request, 'student_detail.html', {'student': student})

class StudentUpdateView(View):
    def get(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        groups = Group.objects.all()
        return render(request, 'student.html', {
            'student': student,
            'groups': groups,
            'update_mode': True
        })

    def post(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        student.full_name = request.POST.get('full_name')
        student.phone = request.POST.get('phone')
        student.birth_date = request.POST.get('birth_date')
        student.passport = request.POST.get('passport')
        student.gender = request.POST.get('gender')
        if request.FILES.get('image'):
            student.image = request.FILES.get('image')
        student.save()
        return redirect('index')

class StudentDeleteView(View):
    def get(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        student.delete()
        return redirect('index')



def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'base.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, f'"{username}" nomi allaqachon band. Boshqa nom tanlang!')
            return render(request, 'signup.html')

        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.is_active = False
            user.save()

            generated_code = str(random.randint(100000, 999999))
            EmailCode.objects.create(user=user, code=generated_code)

            subject = 'Najot CRM - Tasdiqlash kodi'
            message = f'Salom {username}, sizning tasdiqlash kodingiz: {generated_code}'

            send_mail(subject, message, settings.EMAIL_HOST_USER, [email])

            request.session['user_id'] = user.id
            messages.success(request, "Emailingizga tasdiqlash kodi yuborildi!")
            return redirect('verify_email')

        except Exception as e:
            messages.error(request, f"Kutilmagan xatolik: {e}")
            return render(request, 'signup.html')

    return render(request, 'signup.html')


def verify_email_view(request):
    if request.method == "POST":
        input_code = request.POST.get('code')
        user_id = request.session.get('user_id')

        if not user_id:
            return redirect('signup')

        email_code = EmailCode.objects.filter(user_id=user_id).last()

        if email_code and email_code.code == input_code:
            if not email_code.is_expired():
                user = User.objects.get(id=user_id)
                user.is_active = True
                user.save()

                email_code.is_activated = True
                email_code.save()

                login(request, user)
                messages.success(request, "Profilingiz tasdiqlandi va tizimga kirdingiz!")
                return redirect('index')
            else:
                messages.error(request, "Kodning muddati o'tgan!")
        else:
            messages.error(request, "Kod noto'g'ri!")

    return render(request, 'verify.html')



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Grievance
from .forms import RegisterForm, GrievanceForm

def is_admin(user):
    return user.is_superuser

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    if request.user.is_superuser:
        return redirect('admin_panel')
    grievances = Grievance.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'dashboard.html', {'grievances': grievances})

@login_required
def submit_grievance(request):
    if request.method == 'POST':
        form = GrievanceForm(request.POST)
        if form.is_valid():
            g = form.save(commit=False)
            g.student = request.user
            g.save()
            messages.success(request, 'Grievance submitted successfully')
            return redirect('dashboard')
    else:
        form = GrievanceForm()
    return render(request, 'submit.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def admin_panel(request):
    grievances = Grievance.objects.all().order_by('-created_at')
    if request.method == 'POST':
        gid = request.POST.get('gid')
        status = request.POST.get('status')
        g = get_object_or_404(Grievance, id=gid)
        g.status = status
        g.save()
        messages.success(request, 'Status updated')
        return redirect('admin_panel')
    return render(request, 'admin_panel.html', {'grievances': grievances})

from django.shortcuts import render, redirect
from .models import Skill, About, Project, Experience
from django.contrib import messages
from .models import *
from django.contrib.auth.decorators import login_required



def home(request):
    about = About.objects.first()
    skills = Skill.objects.all()
    projects = Project.objects.all().order_by('-created_at')[:6]
    experiences = Experience.objects.all().order_by('-start_date')

    context = {
        'about': about,
        'skills': skills,
        'projects': projects,
        'experiences': experiences,
    }
    return render(request, 'Main/home.html', context)



def projects(request):
    all_projects = Project.objects.all().order_by('-created_at')
    return render(request, 'projects.html', {'projects': all_projects})


def resume(request):
    experiences = Experience.objects.all().order_by('-start_date')
    return render(request, 'resume.html', {'experiences': experiences})



@login_required(login_url='login_user')  
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message_text = request.POST.get('message')

      
        Contact.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message_text
        )

        messages.success(request, 'پیام شما با موفقیت ارسال شد ✅')
        return redirect('home')

 
    return render(request, 'Main/home.html')

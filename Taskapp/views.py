
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate,login
from django.contrib.auth.decorators import login_required
from .models import Tasklist
from django.contrib.auth.models import User


# Create your views here.
def base_view(request):
    return render(request,'base.html')

# Register Page
def register_view(request):
    if request.method == 'POST':
        user = request.POST.get('username')
        email = request.POST.get('email')
        Pass1 = request.POST.get('password')
        Pass2 = request.POST.get('confirmpassword')
        if Pass1 != Pass2:
            return HttpResponse("Password Does Not Match !")
        else:
            Myusers = User.objects.create_user(user,email,Pass1)
            Myusers.save()
            return redirect('login')
    return render(request,'register.html')

#Login Page
def login_view(request):
    if request.method == 'POST':
        users = request.POST.get('username')
        pass1 = request.POST.get('password')
        Myuser = authenticate(request,username = users, password = pass1)
        if Myuser is not None:
            login(request,Myuser)
            return redirect('task')
    return render(request,'login.html')

#AddTask Page
def addtask_view(request):
    if request.method == 'POST':
        Titles = request.POST.get('title')
        Descriptions = request.POST.get('description')
        Mytask = Tasklist.objects.create( title = Titles , description = Descriptions, user = request.user)
        Mytask.save()
        return redirect('task')
    else:
        return render(request,'addtask.html')

  
# Update task :-
@login_required 
def updatetask_view(request,id):
    updatetask = Tasklist.objects.get(id=id)
    if request.method == 'POST':
        updatetask.title = request.POST.get('title')
        updatetask.description = request.POST.get('description')
        updatetask.save()
        return redirect('task')
    else:
        return render(request,'update.html',{'updatetask':updatetask})

# Delete Task :-
@login_required 
def deletetask_view(request,id):
    deletetask = Tasklist.objects.get(id=id)
    deletetask.delete()
    return redirect('task')

    
#task Page
@login_required # Login Process complete then redirect Task.html Page
def task_view(request):
    tasks  = Tasklist.objects.all()
    return render(request,'task.html',{'tasks':tasks})
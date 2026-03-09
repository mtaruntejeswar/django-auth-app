from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request,username=username,password=password)
        
        if user is not None:
            login(request,user)
            messages.success(request,"Login Successfull")
            return redirect('home')
        else:
            messages.error(request,'Invalid Credentials!')
            return redirect('login')
      
    return render(request,'login_app/login.html')
    

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        if password1 != password2:
            messages.error(request,"Password do not match!")
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request,"Username Already exists!")
            return redirect('registter')
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )
        
        user.save()
        messages.success(request, "Account created successfully")
        return redirect('login')
    
    return render(request,'login_app/register.html')

@login_required(login_url='login')
def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
    return redirect('login')


@login_required(login_url='login')
def home(request):
    user = User.objects.get(username = request.user)
    context = {
        'user' : user,
    }
    return render(request,'login_app/home.html',context)
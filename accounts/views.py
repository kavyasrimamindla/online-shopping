from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import RegisterForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

# Create your views here.
def registeruser(request):
    if request.method=='GET':
        emptyform=RegisterForm()
        return render(request,'accounts/register.html',{'form':emptyform})
    if request.method=='POST':
        dataform=RegisterForm(request.POST)
        if dataform.is_valid() == True:
            uname=dataform.cleaned_data['username']
            pwd=dataform.cleaned_data['password']
            email=dataform.cleaned_data['email']
            #
            uobj=User.objects.create(
                username=uname,
                password=pwd,
                email=email
                )
            uobj.set_password(pwd)
            uobj.save()
            return redirect('loginurl')
        else:
            return render(request,'accounts/register.html',{'form':dataform})


def loginuser(request):
    if request.method=='GET':
        return render(request,'accounts/login.html')
    if request.method=='POST':
        uname=request.POST['uname']
        pwd=request.POST['pwd']
        uobj=authenticate(request,username=uname,password=pwd)
        if uobj is None:
            return redirect('loginurl')
        else:
            login(request,uobj)
            return redirect('homeurl')

def logoutuser(request):
    logout(request)
    return redirect('loginurl')
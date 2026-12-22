from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def display(request):
    obj=HttpResponse('hello world')
    return obj
def show(request):
    obj=HttpResponse('iam learning django')
    return obj
def calculator(request):
    if request.method=="GET":
        obj=render(request,'firstapp/calculator.html')
        return obj
    if request.method=="POST":
        print(request.POST)
        v1=int(request.POST['t1'])
        v2=int(request.POST['t2'])
        if 'add' in request.POST:
            res=v1+v2
            action="Addition"
        elif 'subs' in request.POST:
            res=v1-v2
            action="Substraction"
        elif 'multi' in request.POST:
            res=v1*v2
            action="Multiplication"
        else:
            res=v1/v2
            action="Division"
        return render(request,'firstapp/calculator.html',{'result':res,'action':action})
def students_list(request):

    students=[
        {"name":"kavya","marks":90},
        {"name":"sneha","marks":80},
        {"name":"arshi","marks":75},
        {"name":"ashya","marks":50},
        {"name":"ravi","marks":60},
        {"name":"anshu","marks":93},
        {"name":"rajesh","marks":85},
        {"name":"eshwar","marks":65},
        {"name":"wahiii","marks":92},
        {"name":"rahul","marks":83}
    ]
    context={'students':students}
    return render(request,'firstapp/students.html',context)
def welcome(request):
    return render(request,'welcome.html')
def mathtable(request):
    if request.method=="GET":
        return render(request,'firstapp/mtable.html')
    if request.method=="POST":
        output=[]
        num=int(request.POST['t1'])
        for i in range(1,11):
            output.append(str(num)+'*'+str(i)+'='+str(i*num))
        return render(request,'firstapp/mtable.html',{'output':output})

def home_view(request):
    return render(request,'firstapp/home.html')
def about_view(request):
    return render(request,'firstapp/about.html')
def contact_view(request):
    return render(request,'firstapp/contact.html')

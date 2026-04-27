from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib.auth.models import User
from .models import Student
from django.contrib import messages
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import StudentSerializer

# Create your views here.
def loginPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect("/")
        else:
            return render(request,"login.html",{"error":"Invalid username and password"})
    return render(request,"login.html")

def logoutPage(request):
    logout(request)
    return redirect('login')


def registerPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request,"register.html",{"error":"Username already exists"})
        
        User.objects.create_user(username=username,password=password)
        return redirect('login')
    return render(request,"register.html")


@login_required(login_url='login')
def index(request):
    data = Student.objects.all()
    context = {"data":data}

    return render(request,"index.html",context)

@login_required(login_url='login')
def insertData(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        number = request.POST.get('number')
        gender = request.POST.get('gender')
        query = Student(name=name,email=email,number=number,gender=gender)
        query.save()
        messages.success(request,"Data Inserted Successfully")
        return redirect("/")

    return render(request,"index.html")

@login_required(login_url='login')
def updateData(request,id):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        number = request.POST.get('number')
        gender = request.POST.get('gender')
        edit = Student.objects.get(id=id)
        edit.name = name
        edit.email = email
        edit.number = number
        edit.gender = gender
        edit.save()
        messages.success(request,"Data Updated Successfully")
        return redirect("/")
    
    d = Student.objects.get(id=id)
    context = {"d":d}
    return render(request,"update.html",context)

@login_required(login_url='login')
def deleteData(request,id):
    d = Student.objects.get(id=id)
    d.delete()
    messages.error(request,"Data Deleted Successfully")
    return redirect("/")

@api_view(['GET','POST'])
def get_students(request):
    if request.method == "GET":
        students = Student.objects.all()
        serializer = StudentSerializer(students, many = True)
        return Response(serializer.data)
    
    elif request.method == "POST":
        serializer = StudentSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
@api_view(['GET', 'PUT', 'DELETE', 'PATCH'])
def student_detail(request,id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response({"error":"Student not found"})
    
    if request.method == "GET":
        serializer = StudentSerializer(student)
        return Response(serializer.data)
    
    elif request.method == "PUT":
        serializer = StudentSerializer(student,data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    elif request.method == 'PATCH':
        serializer = StudentSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    if request.method == "DELETE":
        student.delete()
        return Response({"message":"Student Deleted Seccessfully"})
    



    

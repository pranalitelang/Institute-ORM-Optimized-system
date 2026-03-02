from django.shortcuts import render,redirect
# from django.http import HttpResponse
from .forms import StudentForm,TeacherForm,InstituteForm
from .models import Student,Teacher,Institute


# Create your views here.
def index(request):
    return render(request,'index.html')


def addStudent(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()

    form = StudentForm()
    return render(request,'adds.html',{'form': form})

def addTeacher(request):
    if request.method=='POST':
        form=TeacherForm(request.POST)
        if form.is_valid():
            form.save()
    form = TeacherForm()
    return render(request,'addt.html',{'form': form})

def addInstitute(request):
    if request.method=='POST':
        form=InstituteForm(request.POST)
        if form.is_valid():
            form.save()
    form = InstituteForm()
    return render(request,'addi.html',{'form': form})

def viewInstitute(request):
    institute=Institute.objects.all()
    print(institute.query)
    return render(request,'viewInstitute.html',{'institute':institute})

def viewStudent(request):
    student=Student.objects.all()
    print(student.query)
    return render(request,'viewStudent.html',{'student':student})

def viewTeacher(request):
    teacher=Teacher.objects.all()
    print(teacher.query)
    return render(request,'viewTeacher.html',{'teacher':teacher})

def editInstitute(request,iid):
   
    institute=Institute.objects.get(iid=iid)
    if request.method=='POST':
        form=InstituteForm(request.POST,instance=institute)
       
        if form.is_valid():
            form.save()
            return redirect('../viewinstitute')
           
        else:
            form=InstituteForm(instance=institute)
        return render(request,'editi.html',{'form':form})


def editTeacher(request,tid):
    teacher=Teacher.objects.get(tid=tid)
    if request.method=='POST':
        form=TeacherForm(request.POST,instance=teacher)
       
        if form.is_valid():
            form.save()
            return redirect('/viewteacher')
           
        else:
            form=TeacherForm(instance=teacher)
        return render(request,'editt.html',{'form':form})
    
def editStudent(request,sid):
    student=Student.objects.get(sid=sid)
    if request.method=='POST':
        form=StudentForm(request.POST,instance=student)
       
        if form.is_valid():
            form.save()
            return redirect('../viewstudent')
           
        else:
            form=StudentForm(instance=student)
        return render(request,'edits.html',{'form':form})

def deleteInstitute(request,iid):
    institute=Institute.objects.get(iid=iid)
    institute.delete()
    return redirect("../viewinstitute")
    
def deleteStudent(request,sid):
    student=Student.objects.get(sid=sid)
    student.delete()
    return redirect("../viewstudent")
   
def deleteTeacher(request,tid):
    teacher=Teacher.objects.get(tid=tid)
    teacher.delete()
    return redirect("../viewteacher")


#join query perform
def viewInstituteTeacher(request):
    institute=Institute.objects.prefetch_related('teachers').all()
    print(institute)
    print(institute.query) 
    return render(request,'viewIT.html',{'institute':institute})

#(many to one)
def viewTeacherInstitute(request):
    teacher=Teacher.objects.select_related('institute').all()
    print(teacher)
    print(teacher.query)
    return render(request,'viewTI.html',{'teacher':teacher}) 


    
    

def viewAll(request):
    institute=Institute.objects.prefetch_related('teachers__students').all()
    print(institute.query)
    return render(request,'viewAll.html',{'institute':institute})

def viewStudentTeacher(request):
    




















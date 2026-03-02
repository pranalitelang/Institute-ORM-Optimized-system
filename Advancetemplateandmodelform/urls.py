"""
URL configuration for Advancetemplateandmodelform project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from testapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('addstudent',views.addStudent),
    path('addinstitute',views.addInstitute),
    path('addteacher',views.addTeacher),
    path('viewstudent',views.viewStudent),
    path('viewinstitute/',views.viewInstitute),
    path('viewteacher',views.viewTeacher),
    path('editInstitute/<int:iid>',views.editInstitute,name='editInstitute'),
    path('deleteInstitute/<int:iid>',views.deleteInstitute,name='deleteInstitute'),
    path('editStudent/<int:sid>',views.editStudent,name='editStudent'),
    path('deleteStudent/<int:sid>',views.deleteStudent,name='deleteStudent'),
    path('editTeacher/<int:tid>',views.editTeacher,name='editTeacher'),
    path('deleteTeacher/<int:tid>',views.deleteTeacher,name='deleteTeacher'),
    path('viewIT',views.viewInstituteTeacher),
    path('viewST',views.viewStudentTeacher),
    path('viewAll',views.viewAll),
    path('viewTI',views.viewTeacherInstitute),
]

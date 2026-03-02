from django import forms 
from .models import Student,Teacher,Institute

class StudentForm(forms.ModelForm):
    
    class Meta:
        model =Student 
        fields = '__all__'
        labels={
            'sid':'Student ID',
            'sname':'Student Name',
            'smark':'Student Marks',
            'saddr':'Student Address'

        }
        widgets={
            'sid':forms.TextInput(attrs={
                'placeholder':'Enter the student ID'
            }),
            'sname':forms.TextInput(attrs={
                'placeholder':'Enter the student name'
            }),
            'smark':forms.TextInput(attrs={
                'placeholder':'Enter the student marks'
            }),
            'saddr':forms.TextInput(attrs={
                'placeholder':'enter the student adress'
            }),
        }

class TeacherForm(forms.ModelForm):
    
    class Meta:
        model =Teacher
        fields = '__all__'
    #     exclue=['tid']
    # def __init__(self,*args,**kwargs):
    #     super().__init__(*args,**kwargs)
    #     self.fields['institute'].queryset=Institute.objects.all()

class InstituteForm(forms.ModelForm):
    
    class Meta:
        model =Institute

        fields = '__all__'

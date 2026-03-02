from django.db import models

class Institute(models.Model):
    iid=models.IntegerField(primary_key=True)
    iname=models.CharField(max_length=100)
    iaddr=models.CharField(max_length=100)


class Teacher(models.Model):
    tid=models.IntegerField(primary_key=True)
    tname=models.CharField(max_length=100)
    tsubject=models.CharField(max_length=100)
    taddr=models.CharField(max_length=100)
    institute=models.ForeignKey(Institute, on_delete=models.CASCADE,related_name="teachers")
    def __str__(self):
        return self.tname
    

class Student(models.Model):
    sid=models.IntegerField(primary_key=True)
    sname=models.CharField(max_length=100)
    smarks=models.IntegerField()
    saddr=models.CharField(max_length=100)
    Teacher=models.ForeignKey(Teacher, on_delete=models.CASCADE,related_name="students")
    def __str__(self):
        return self.sname
    


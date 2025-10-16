from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class CV(models.Model):
    user = models.ForeignKey(User , on_delete=models.CASCADE, related_name="cvs")
    title = models.CharField(max_length=250)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
class Intro(models.Model):
    cv = models.OneToOneField(CV, on_delete=models.CASCADE, related_name="intro")
    name = models.CharField(max_length=250)
    designation = models.CharField(max_length=250)
    number = models.CharField(max_length=250)
    gmail = models.EmailField()
    link = models.CharField(max_length=250)

    def __str__(self):
        return self.designation
    

class Summary(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name="summaries")
    description = models.TextField()

    def __str__(self):
        return f"Summary for {self.cv.title}"

class Experience(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name="experiences")
    title = models.CharField(max_length=250)
    company = models.CharField(max_length=250, blank=True, null=True)
    period = models.CharField(max_length=250)
    details = models.TextField()

    def __str__(self):
        return self.title
    
class Education(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name="educations")
    faculty = models.CharField(max_length=250)
    timeperiod = models.CharField(max_length=250)
    school = models.CharField(max_length=250)
    gpa = models.CharField(max_length=250)

    def __str__(self):
        return self.faculty
    

class Project(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name="projects")
    name = models.CharField(max_length=250)
    features = models.TextField()
    link = models.CharField(max_length=250)

    def __str__(self):
        return self.name

class Training(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name="trainings")
    institution = models.CharField(max_length=250, blank= True, null= True)
    description = models.TextField(blank= True, null= True)
    link = models.CharField(max_length=250, blank= True, null= True)

    def __str__(self):
        return f"Training at {self.institution} ({self.cv.title})"

class Skill(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=250)
    description = models.TextField()

    def __str__(self):
            return f"{self.name} ({self.cv.title})"
    

class Language(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name="languages")
    name = models.CharField(max_length=250)


    def __str__(self):
        return f"{self.name} ({self.cv.title})"

class Reference(models.Model):
    cv = models.ForeignKey(CV, on_delete=models.CASCADE, related_name="references")
    name = models.CharField(max_length=250, blank= True, null= True)
    phone = models.CharField(max_length=250, blank=True, null= True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.cv.title})"
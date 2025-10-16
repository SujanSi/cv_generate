from django import forms
from .models import CV, Intro, Summary, Experience, Education, Project, Training, Skill, Language, Reference


class CVForm(forms.ModelForm):
    class Meta:
        model = CV
        fields = ['title']


class IntroForm(forms.ModelForm):
    class Meta:
        model = Intro
        fields = ['name', 'designation', 'number', 'gmail', 'link']



class SummaryForm(forms.ModelForm):
    class Meta:
        model = Summary
        fields = ['description']



class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = ['title', 'company', 'period', 'details']



class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = ['faculty', 'timeperiod', 'school', 'gpa']


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'features', 'link']



class TrainingForm(forms.ModelForm):
    class Meta:
        model = Training
        fields = ['institution', 'description', 'link']



class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'description']



class LanguageForm(forms.ModelForm):
    class Meta:
        model = Language
        fields = ['name']



class ReferenceForm(forms.ModelForm):
    class Meta:
        model = Reference
        fields = ['name', 'phone', 'email']

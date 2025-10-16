from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import (
    CV,
    Intro,
    Summary,
    Experience,
    Education,
    Project,
    Training,
    Skill,
    Language,
    Reference,
)
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.http import HttpResponse

# Create your views here.



def cv_list(request):
    cvs = request.user.cvs.all()  # all CVs of the logged-in user
    return render(request, "resume/cv_list.html", {"cvs": cvs})


@login_required
def cv_create(request):
    if request.method == "POST":
        form = CVForm(request.POST)
        if form.is_valid():
            cv = form.save(commit=False)
            cv.user = request.user  # assign logged-in user
            cv.save()
            return redirect("cv_list")  # go back to CV list after saving
    else:
        form = CVForm()
    return render(request, "resume/create_cv.html", {"form": form})

from django.contrib import messages
from django.forms import inlineformset_factory
@login_required
def cv_add(request, pk):
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    # Define formsets
    SummaryFormSet = inlineformset_factory(CV, Summary, form=SummaryForm, extra=1, can_delete=False)
    ExperienceFormSet = inlineformset_factory(CV, Experience, form=ExperienceForm, extra=1, can_delete=False)
    EducationFormSet = inlineformset_factory(CV, Education, form=EducationForm, extra=1, can_delete=False)
    ProjectFormSet = inlineformset_factory(CV, Project, form=ProjectForm, extra=1, can_delete=False)
    TrainingFormSet = inlineformset_factory(CV, Training, form=TrainingForm, extra=1, can_delete=False)
    SkillFormSet = inlineformset_factory(CV, Skill, form=SkillForm, extra=1, can_delete=False)
    LanguageFormSet = inlineformset_factory(CV, Language, form=LanguageForm, extra=1, can_delete=False)
    ReferenceFormSet = inlineformset_factory(CV, Reference, form=ReferenceForm, extra=1, can_delete=False)

    intro = getattr(cv, 'intro', None)

    if request.method == "POST":
        intro_form = IntroForm(request.POST, instance=intro)
        summary_formset = SummaryFormSet(request.POST, instance=cv)
        experience_formset = ExperienceFormSet(request.POST, instance=cv)
        education_formset = EducationFormSet(request.POST, instance=cv)
        project_formset = ProjectFormSet(request.POST, instance=cv)
        training_formset = TrainingFormSet(request.POST, instance=cv)
        skill_formset = SkillFormSet(request.POST, instance=cv)
        language_formset = LanguageFormSet(request.POST, instance=cv)
        reference_formset = ReferenceFormSet(request.POST, instance=cv)

        if (
            intro_form.is_valid() and
            summary_formset.is_valid() and
            experience_formset.is_valid() and
            education_formset.is_valid() and
            project_formset.is_valid() and
            training_formset.is_valid() and
            skill_formset.is_valid() and
            language_formset.is_valid() and
            reference_formset.is_valid()
        ):
            if intro_form.has_changed():
                intro = intro_form.save(commit=False)
                intro.cv = cv
                intro.save()
            summary_formset.save()
            experience_formset.save()
            education_formset.save()
            project_formset.save()
            training_formset.save()
            skill_formset.save()
            language_formset.save()
            reference_formset.save()
            messages.success(request, f"Details added to CV '{cv.title}' successfully.")
            return redirect("cv_list")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        intro_form = IntroForm(instance=intro)
        summary_formset = SummaryFormSet(instance=cv)
        experience_formset = ExperienceFormSet(instance=cv)
        education_formset = EducationFormSet(instance=cv)
        project_formset = ProjectFormSet(instance=cv)
        training_formset = TrainingFormSet(instance=cv)
        skill_formset = SkillFormSet(instance=cv)
        language_formset = LanguageFormSet(instance=cv)
        reference_formset = ReferenceFormSet(instance=cv)

    return render(request, "resume/cv_builder.html", {
        "cv": cv,
        "intro_form": intro_form,
        "summary_formset": summary_formset,
        "experience_formset": experience_formset,
        "education_formset": education_formset,
        "project_formset": project_formset,
        "training_formset": training_formset,
        "skill_formset": skill_formset,
        "language_formset": language_formset,
        "reference_formset": reference_formset,
    })

@login_required
def cv_edit(request, pk):
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    # Define formsets
    SummaryFormSet = inlineformset_factory(CV, Summary, form=SummaryForm, extra=1, can_delete=False)
    ExperienceFormSet = inlineformset_factory(CV, Experience, form=ExperienceForm, extra=1, can_delete=False)
    EducationFormSet = inlineformset_factory(CV, Education, form=EducationForm, extra=1, can_delete=False)
    ProjectFormSet = inlineformset_factory(CV, Project, form=ProjectForm, extra=1, can_delete=False)
    TrainingFormSet = inlineformset_factory(CV, Training, form=TrainingForm, extra=1, can_delete=False)
    SkillFormSet = inlineformset_factory(CV, Skill, form=SkillForm, extra=1, can_delete=False)
    LanguageFormSet = inlineformset_factory(CV, Language, form=LanguageForm, extra=1, can_delete=False)
    ReferenceFormSet = inlineformset_factory(CV, Reference, form=ReferenceForm, extra=1, can_delete=False)

    intro = getattr(cv, 'intro', None)

    if request.method == "POST":
        intro_form = IntroForm(request.POST, instance=intro)
        summary_formset = SummaryFormSet(request.POST, instance=cv)
        experience_formset = ExperienceFormSet(request.POST, instance=cv)
        education_formset = EducationFormSet(request.POST, instance=cv)
        project_formset = ProjectFormSet(request.POST, instance=cv)
        training_formset = TrainingFormSet(request.POST, instance=cv)
        skill_formset = SkillFormSet(request.POST, instance=cv)
        language_formset = LanguageFormSet(request.POST, instance=cv)
        reference_formset = ReferenceFormSet(request.POST, instance=cv)

        if (
            intro_form.is_valid() and
            summary_formset.is_valid() and
            experience_formset.is_valid() and
            education_formset.is_valid() and
            project_formset.is_valid() and
            training_formset.is_valid() and
            skill_formset.is_valid() and
            language_formset.is_valid() and
            reference_formset.is_valid()
        ):
            if intro_form.has_changed():
                intro = intro_form.save(commit=False)
                intro.cv = cv
                intro.save()
            summary_formset.save()
            experience_formset.save()
            education_formset.save()
            project_formset.save()
            training_formset.save()
            skill_formset.save()
            language_formset.save()
            reference_formset.save()
            messages.success(request, f"CV '{cv.title}' updated successfully.")
            return redirect("cv_list")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        intro_form = IntroForm(instance=intro)
        summary_formset = SummaryFormSet(instance=cv)
        experience_formset = ExperienceFormSet(instance=cv)
        education_formset = EducationFormSet(instance=cv)
        project_formset = ProjectFormSet(instance=cv)
        training_formset = TrainingFormSet(instance=cv)
        skill_formset = SkillFormSet(instance=cv)
        language_formset = LanguageFormSet(instance=cv)
        reference_formset = ReferenceFormSet(instance=cv)

    return render(request, "resume/cv_builder.html", {
        "cv": cv,
        "intro_form": intro_form,
        "summary_formset": summary_formset,
        "experience_formset": experience_formset,
        "education_formset": education_formset,
        "project_formset": project_formset,
        "training_formset": training_formset,
        "skill_formset": skill_formset,
        "language_formset": language_formset,
        "reference_formset": reference_formset,
    })




@login_required
def cv_delete(request, pk):
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    if request.method == "POST":
        cv.delete()
        messages.success(request, f"CV '{cv.title}' deleted successfully.")
        return redirect("cv_list")
    return render(request, "resume/cv_confirm_delete.html", {"cv": cv})


@login_required
def cv_detail(request, pk):
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    return render(request, "resume/cv_detail.html", {"cv": cv})


def home(request):
    if request.user.is_authenticated:
        return redirect('cv_list')
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'resume/signup.html', {'form': form})



def SignupView(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # just save the new user
            return redirect("login")  # redirect to login instead of auto login
    else:
        form = UserCreationForm()
    return render(request, "resume/signup.html", {"form": form})



@login_required
def cv_pdf(request, pk):
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    template = get_template('resume/cv_pdf.html')
    html = template.render({'cv': cv})

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{cv.title}.pdf"'

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('We had some errors while generating PDF <pre>' + html + '</pre>')
    return response
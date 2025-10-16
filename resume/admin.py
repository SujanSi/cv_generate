from django.contrib import admin
from .models import CV, Intro, Summary, Experience, Education, Project, Training, Skill, Language, Reference

# Register each model individually
admin.site.register(CV)
admin.site.register(Intro)
admin.site.register(Summary)
admin.site.register(Experience)
admin.site.register(Education)
admin.site.register(Project)
admin.site.register(Training)
admin.site.register(Skill)
admin.site.register(Language)
admin.site.register(Reference)

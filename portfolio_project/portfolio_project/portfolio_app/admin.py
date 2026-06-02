from django.contrib import admin

# Register your models here.
from .models import PersonalDetails, ProfessionalDetails, Skill, Project
admin.site.register(PersonalDetails)
admin.site.register(ProfessionalDetails)
admin.site.register(Skill)
admin.site.register(Project)

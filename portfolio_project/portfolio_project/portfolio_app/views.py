from django.shortcuts import render
# Create your views here.
from .models import PersonalDetails, ProfessionalDetails, Skill, Project
def home(request):

    personal = PersonalDetails.objects.first()
    professional = ProfessionalDetails.objects.first()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    context = {
        'personal': personal,
        'professional': professional,
        'skills': skills,
        'projects': projects
    }
    return render(request, 'home.html', context)
from django.shortcuts import render
from django.http import HttpResponse


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        print("NAME:", name)
        print("EMAIL:", email)
        print("MESSAGE:", message)

        return HttpResponse("Thank you for contacting us!")

    return render(request, "contact.html")

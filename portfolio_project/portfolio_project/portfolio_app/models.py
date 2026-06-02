from django.db import models


class PersonalDetails(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    profile_image = models.ImageField(upload_to='profile_images/')


class ProfessionalDetails(models.Model):
    qualification = models.CharField(max_length=200)
    experience = models.CharField(max_length=200)
    designation = models.CharField(max_length=100)
    company = models.CharField(max_length=100)


class Skill(models.Model):
    skill_name = models.CharField(max_length=100)
    skill_level = models.CharField(max_length=50)


class Project(models.Model):
    project_name = models.CharField(max_length=200)
    description = models.TextField()
    technologies = models.CharField(max_length=200)
    github_link = models.URLField()


from django.db import models

# Create your models here.

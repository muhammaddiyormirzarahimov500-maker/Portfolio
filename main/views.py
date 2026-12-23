from django.shortcuts import render
from . import models

def home(request):  # sizdagi funksiya nomini qoldiring
    banner = models.Banner.objects.last()
    works = models.Works.objects.all()
    about_me = models.About.objects.last()
    skills = models.Skills.objects.all()
    social = models.Social.objects.all()
    service = models.Service.objects.all()

    context = {
        "banner": banner,
        "works": works,
        "about": about_me,
        "skills": skills,
        "social": social,
        "service": service,
    }
    return render(request, template_name="index.html", context=context)
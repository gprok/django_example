from django.shortcuts import render, redirect

from .models import Person, Skill

def home(request):
     return render(request, 'home.html')


def persons(request):
     all_persons = Person.objects.all()
     return render(request, 'persons.html', {'persons': all_persons})


def skills(request):
     all_skills = Skill.objects.all()
     return render(request, 'skills.html', {'skills': all_skills})


def skill_details(request, sid):
     current_skill = Skill.objects.filter(id=sid).first()
     persons = current_skill.person_set.all()
     return render(request, 'skill.html', {'skill': current_skill, 'persons': persons})


def person_details(request, pid):
     current_person = Person.objects.filter(id=pid).first()
     skills = current_person.skills.all()
     return render(request, 'person.html', {'person': current_person, 'skills': skills})


def add_skill(request):
     if request.method == 'POST':
          new_skill_name = request.POST.get('skill')
          new_skill = Skill()
          new_skill.name = new_skill_name
          new_skill.save()
          return redirect('/skills')

     

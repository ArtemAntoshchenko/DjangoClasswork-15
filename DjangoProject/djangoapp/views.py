from django.shortcuts import render, HttpResponse
from .models import Person

def index(request):
    # person=Person.objects.create(name='Elena', age=17)
    vazgen=Person.objects.get(name='Vazgen')
    peaplebyage=Person.objects.filter(age=26)
    for i in peaplebyage:
        print(f'{i.name}-{i.age}')

    peaplebyage2=Person.objects.exclude(age=26)
    for i in peaplebyage2:
        print(f'{i.name}-{i.age}')

    peaplebyage3=Person.objects.filter(name__iexact='vazgen')
    for i in peaplebyage3:
        print(f'{i.name}-{i.age}')

    elena = Person.objects.filter(name__exact="Elena")
    print(elena.values)
    

    
    return HttpResponse()





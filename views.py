from django.shortcuts import render
from django.http import HttpResponse
from  .models import Student
from .models import Student
import datetime,random

def animal(request):
    return render(request,'Animal.html')

def lion(request):
    return render(request, 'Base.html')

def tiger(request):
    return render(request, 'Demo.html', {"name":"Hareesh","age":22})


def home(request):
    return render(request, 'home.html', {'name': 'Hareesh'})

def about(request):
    post=Student.objects.all()
    return render(request, 'about.html',{'post':post})



def results_view(request):
    msg_list = [
            'A bright opportunity is waiting for you — keep going strong!',
            'Your hard work and consistency will open new doors soon.',
            'Stay focused and positive — success is on its way!',
            'Believe in yourself; you’re closer to your dream than you think.',
            'An exciting career breakthrough is coming soon.',
            'Your skills and patience will soon pay off in unexpected ways.',
            'Great things are about to happen — keep learning and growing!',
            'Your next big achievement is just around the corner!'
    ]
    names_list =['Google','Microsoft','TCS','Wipro','Deloittle', 'IBM','Infosys','Accenture']
    time = datetime.datetime.now()
    h = int(time.strftime('%H'))
    if h < 12:
        s = 'Good Morning'
    elif h < 16:
        s = 'Good Afternoon'
    elif h < 21:
        s = 'Good Evening'
    else:
        s = 'Good Night'
    name = random.choice(names_list)
    msg = random.choice(msg_list)
    my_dict = {'time':time,'name':name,'msg':msg,'wish':s}
    return render(request,'astr.html',my_dict)

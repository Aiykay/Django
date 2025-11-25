from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
def newsletter_view(request):
    return render(request, 'newsletter.html', {'message': 'Take a deep breath, make one tiny improvement today, and watch how quickly momentum grows.!'})

def AboutMe_view(request):
    return render(request, 'AboutMe.html', {'message': 'A short details about me.!'})



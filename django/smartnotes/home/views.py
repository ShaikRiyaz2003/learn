from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
from django.contrib.auth.decorators import login_required
# Create your views here.

def home(request):
    return render(request, 'home/welcome.html', {'today': datetime.now()})
    # return HttpResponse("<h1>Welcome to Smart Notes</h1>")
    
@login_required(login_url='/admin')
def authorized(request):
    return render(request, 'home/authorized.html', {})
    # return HttpResponse("<h1>Welcome to Smart Notes</h1>")

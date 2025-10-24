from django.shortcuts import render
from .models import Student
# Create your views here.

def index(request):
    site_info = SiteInfo.objects.latest('id') 
    return render(request, 'index.html', {'site_info': site_info})

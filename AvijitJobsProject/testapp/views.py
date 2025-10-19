from django.shortcuts import render

# Create your views here.
def homepage_view(request):
    return render(request,'testapp/index.html')

from testapp.models import Hydjobs
def hydpage_view(request):
    jobs_list = Hydjobs.objects.all()
    my_dict = {'jobs_list':jobs_list}
    return render(request,'testapp/hydjobs.html',my_dict)
from testapp.models import Bangjobs
def bangpage_view(request):
    jobs_list = Bangjobs.objects.all()
    my_dict = {'jobs_list': jobs_list}
    return render(request, 'testapp/bangjobs.html', my_dict)
from testapp.models import Punejobs
def punepage_view(request):
    jobs_list = Punejobs.objects.all()
    my_dict = {'jobs_list': jobs_list}
    return render(request, 'testapp/punejobs.html', my_dict)

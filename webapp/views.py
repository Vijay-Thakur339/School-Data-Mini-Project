from django.shortcuts import render,redirect
from .forms import SchoolForm
from .models import School

# Create your views here.


def add_school(request):
    form = SchoolForm()
    if request.method =="POST":
        form = SchoolForm(request.POST , request.FILES)
        if form.is_valid:
            form.save()
            return redirect('show-school')
        else:
            form = SchoolForm()
    return render(request,'add_school.html',{'form':form})



def show_schools(request):
    schools = School.objects.all().order_by('-id')
    context  = {'schools':schools}
    return render(request, 'show_school.html',context)
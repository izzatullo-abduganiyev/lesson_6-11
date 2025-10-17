from django.shortcuts import render, redirect, get_object_or_404
from decimal import Decimal
from django.db import models

from .forms import XodimForm
from .models import Xodim

# Create your views here.

def home(request):
    xodimlar = Xodim.objects.all()
    return render(request, 'employee/home.html', {'xodimlar' : xodimlar})

def create_xodim(request):
    form = XodimForm()

    if request.method =='POST':
        form = XodimForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('home')

    return render(request, 'employee/create.html', {'form': form})


def search(request):
    name = request.GET.get('name')
    pos = request.GET.get('position')
    min = request.GET.get('min')
    max = request.GET.get('max')
    city = request.GET.get('city')


    if not any([name, pos, min, max, city]):
        return render(request, 'employee/search.html',{'xodimlar':[]})

    xodimlar = Xodim.objects.all()
    
    if name:
        xodimlar = xodimlar.filter(name__icontains=name)

    if pos:
        xodimlar = xodimlar.filter(position__icontains=pos)

    if min:
        xodimlar = xodimlar.filter(salary__gt = min)

    if max:
        xodimlar = xodimlar.filter(salary__lt = max)
    
    if city:
        xodimlar = xodimlar.filter(city__icontains = city)

    return render(request, 'employee/search.html', {'xodimlar': xodimlar, 'reqs': request.GET})


def stat(request):
    xodimlar = Xodim.objects.all()
    jami = xodimlar.count()
    if jami == 0:
        return render(request, 'employee/stat.html', {'jami': jami})
    
    max = xodimlar.order_by('-salary').first()
    min = xodimlar.order_by('salary').first()
    avg = xodimlar.aggregate(models.Avg('salary'))['salary__avg']
    sum = xodimlar.aggregate(models.Sum('salary'))['salary__sum']

    return render(request, 'employee/stats.html', {
        'jami': jami,
        'max': max,
        'min': min,
        'avg': round(avg, 2),
        'sum': sum
    })

def xodim(request, id):
    xodim = get_object_or_404(Xodim,id=id)
    return render(request, 'employee/xodim.html', {'xodim': xodim})


def delete(request, id):
    xodim = get_object_or_404(Xodim, id=id)
    if request.method == "POST":
        xodim.delete()
        return redirect('home')
                        
    return render(request, 'employee/delete.html', {'xodim': xodim})
    
def edit(request, id):
    xodim = get_object_or_404(Xodim, id=id)

    if request.method == "POST":
        form = XodimForm(request.POST, instance=xodim)
        if form.is_valid():
            form.save()
            return redirect('home') 
    else:
        form = XodimForm(instance=xodim)

    return render(request, 'employee/edit.html', {'form': form, 'xodim': xodim})
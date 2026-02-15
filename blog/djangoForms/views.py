from django.shortcuts import render
from .forms import *



def formdata(request):
    form = MyForm
    return render(request, 'Form.html', {'form': form})

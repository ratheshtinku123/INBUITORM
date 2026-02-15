from . import  views
from django.urls import path

urlpatterns = [

    path('myforms/', views.formdata, name='home'),

]
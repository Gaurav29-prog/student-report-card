from django.urls import path
from . import admin
from .views import *  # Import views from current directory

urlpatterns = [
    # path('', views.home, name='home'), 
    path('',get_students, name="success_page"), # Connects root URL to home view
    
    path('see_marks/<student_id>/',see_marks, name="see_marks"),

]
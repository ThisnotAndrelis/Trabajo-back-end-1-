

from django.urls import path
from . import views

app_name = 'app_django'

urlpatterns = [path('', views.home, name='home')]
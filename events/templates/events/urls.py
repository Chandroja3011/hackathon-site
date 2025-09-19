from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.hackathon_list, name='hackathon_list'),
    path('<slug:slug>/', views.hackathon_detail, name='hackathon_detail'),
    path('team/<int:team_id>/submit/', views.project_submit, name='project_submit'),
]

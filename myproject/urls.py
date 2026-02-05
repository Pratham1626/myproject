from django.contrib import admin
from django.urls import path
from core import views   # adjust app name if different

urlpatterns = [
    path('admin/', admin.site.urls),  # ✅ THIS LINE IS IMPORTANT
    path('', views.home, name='home'),
    path('teams/', views.teams, name='teams'),
    path('captains/', views.captains, name='captains'),
    path('venue/', views.venue, name='venue'),
    path('owner/', views.owner, name='owner'),
   path('stats/', views.stats, name='stats'),

]

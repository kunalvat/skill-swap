from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('signup/', views.signup, name='signup'),
    path('profile/',views.create_profile,name='profile'),
    path('match',views.match,name='match'),
    path('offer-skill/', views.offer_skill, name='offer_skill'),

    
]


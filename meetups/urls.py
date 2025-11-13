from django.urls import path
from . import views


urlpatterns = [
    path('meetups/', views.index, name='all-details'),
    path("meetups/<slug:meetup_slug>", views.meetup_details, name='meetup-details'),
    path('success', views.registration_success_view, name='registration-success-page'),
]

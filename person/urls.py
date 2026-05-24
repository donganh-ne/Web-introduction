from django.urls import path
from . import views

urlpatterns = [
    path('', views.PersonListView.as_view(), name='person_list'),
    path('add/', views.PersonCreateView.as_view(), name='person_add'),
]

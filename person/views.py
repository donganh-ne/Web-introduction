from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Person
from .forms import PersonForm


class PersonListView(ListView):
    model = Person
    template_name = 'person/list.html'
    context_object_name = 'persons'


class PersonCreateView(CreateView):
    model = Person
    form_class = PersonForm
    template_name = 'person/form.html'
    success_url = reverse_lazy('person_list')

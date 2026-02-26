from django.db.models import Count

from .models import *

def get_countries(request):
    countries = Country.objects.annotate(clubs=Count('club')).order_by('-clubs')
    countries_left = []
    countries_right = []

    for i, country in enumerate(countries):
        if i % 2 == 0:
            countries_left.append(country)
        else:
            countries_right.append(country)

    context = {
        'countries_left': countries_left,
        'countries_right': countries_right,
    }
    return context
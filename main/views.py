import datetime

from django.db.models import Count, ExpressionWrapper, F, Sum
from django.db.models.functions import Abs
from django.shortcuts import render,get_object_or_404,redirect
from django.template.context_processors import request
from django.views import View
from .models import *

class  Homeview(View):
    def get(self, request):
        return render(request, 'index.html')

class ClubsView(View):
    def get(self, request):
        clubs = Club.objects.annotate(player_count=Count('player')).order_by('-player_count')

        country = request.GET.get('country')
        if country:
            clubs = clubs.filter(country__name=country)
        context = {
            'clubs': clubs
        }
        return render(request, 'clubs.html', context)

class ClubDetailsView(View):
    def get(self, request, pk):
        club = get_object_or_404(Club,id=pk)
        players = club.player_set.order_by('-price')
        context = {
            'club': club,
            'players': players
        }
        return render(request, 'club-details.html', context)

class LatestTransfersView(View):
    def get(self, request):
        transfers = Transfer.objects.filter(season=Season.objects.last()).order_by('-price')
        context = {
            'transfers': transfers
        }
        return render(request, 'latest-transfers.html', context)

class PlayersView(View):
    def get(self, request):
        players = Player.objects.order_by('-price')
        context = {
            'players': players
        }
        return render(request, 'players.html', context)

class U20PlayersView(View):
    def get(self, request):
        now = datetime.datetime.now()
        date = now - datetime.timedelta(weeks=1043)
        players = Player.objects.all().order_by('-price')
        context = {
            'players': players
        }
        return render(request, 'u-20-players.html', context)

class TryoutsView(View):
    def get(self, request):
        return render(request, 'tryouts.html')


def stats(request):
    context = {
        'last_season': Season.objects.last()
    }

    return render(request, 'stats.html',context)


class AboutView(View):
    def get(self, request):
        return render(request, 'about.html')

class Top150AccouratePredictions(View):
    def get(self, request):
        top_accurate_transfers = Transfer.objects.annotate(
            moa=Abs(
                (1- F('price') / F('price_tft')) * 100
            )
        ).order_by('moa')[:150]
        context = {
            'top_accurate_transfers': top_accurate_transfers
        }
        return render(request, 'stats/top-150-accurate-predictions.html', context)


class Top50ClubsByExpenditure(View):
    def get(self, request):
        clubs = Club.objects.annotate(
            total_expense=Sum('import_transfers__price')
        ).order_by('total_expense')[:50]
        context = {
            'last_season': Season.objects.last(),
            'clubs': clubs
        }
        return render(request, 'stats/top-50-clubs-by-expenditure.html', context)


class Top50ClubsByIncome(View):
    def get(self, request):
        clubs = Club.objects.annotate(
            total_income=Sum('export_transfers__price')
        ).order_by('total_income')[:50]
        context = {
            'last_season': Season.objects.last(),
            'clubs': clubs
        }

        return render(request,'stats/top-50-clubs-by-income.html',context)


def transfers_records(request):
    season_id = request.GET.get('season')

    transfers = Transfer.objects.select_related(
        'player',
        'old_club',
        'new_club',
        'season'
    ).order_by('-price')

    if season_id:
        transfers = transfers.filter(season_id=season_id)

    context = {
        'transfers': transfers[:50],  # TOP-50 transfer
        'seasons': Season.objects.all(),
        'selected_season': season_id,
        'page_title': 'Transfers records'
    }

    return render(request, 'stats/transfers-records.html', context)




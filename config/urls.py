from django.contrib import admin
from django.urls import path

from django.conf.urls.static import static
from django.conf import settings

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Homeview.as_view(), name='home'),
    path('clubs/', ClubsView.as_view(), name='clubs'),
    path('clubs/<int:pk>/details/', ClubDetailsView.as_view(), name='club-details'),
    path('latest-transfers/', LatestTransfersView.as_view(), name='latest-transfers'),
    path('players/', PlayersView.as_view(), name='players'),
    path('u-20-players/', U20PlayersView.as_view(), name='u-20-players'),
    path('tryouts/', TryoutsView.as_view(), name='tryouts'),
    path('statistics/', stats, name='statistics'),
    path('top-150-accurate-predictions/', Top150AccouratePredictions.as_view(), name='top-150-accurate-predictions'),
    path('top-50-clubs-by-expenditure', Top50ClubsByExpenditure.as_view(), name='top-50-clubs-by-expenditure'),
    path('top-50-clubs-by-income/', Top50ClubsByIncome.as_view(), name='top-50-clubs-by-income'),
    path('transfers-records/', transfers_records, name='transfers-records'),
    path('about/', AboutView.as_view(), name='about'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
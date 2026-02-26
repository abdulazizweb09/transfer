import datetime

from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class Season(models.Model):
    name = models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Country(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Club(models.Model):
    name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='media/', blank=True, null=True)
    coach = models.CharField(max_length=255, blank=True, null=True)
    president = models.CharField(max_length=255, blank=True, null=True)
    found_date = models.DateField(blank=True, null=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.name

class Player(models.Model):
    name = models.CharField(max_length=255)
    number = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(99)])
    position = models.CharField(max_length=50)
    price = models.FloatField(validators=[MinValueValidator(0)])
    club = models.ForeignKey(Club, on_delete=models.SET_NULL, blank=True, null=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.name


class Transfer(models.Model):
    player = models.ForeignKey(Player, on_delete=models.SET_NULL, blank=True, null=True)
    old_club = models.ForeignKey(Club, on_delete=models.SET_NULL, blank=True, null=True, related_name='export_transfers')
    new_club = models.ForeignKey(Club, on_delete=models.SET_NULL, blank=True, null=True, related_name='import_transfers')
    price = models.FloatField(validators=[MinValueValidator(0)])
    price_tft = models.FloatField(validators=[MinValueValidator(0)])
    season = models.ForeignKey(Season, on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player.name}: {self.old_club.name} -> {self.new_club.name}"

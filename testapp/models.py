from django.db import models
from django.contrib.auth.models import User

class AdvUser(models.Model):
    is_activated = models.BooleanField(default=False)
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
    )

class Spare(models.Model):
    name = models.CharField(max_length=30)

class Machine(models.Model):
    name = models.CharField(max_length=30)
    spares = models.ManyToManyField(
        Spare
    )

class Human(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    age = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Parent(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Child(models.Model):
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE)
    name = models.CharField(max_length=20)
    age = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} (child)"


class IceCreamKiosk(models.Model):
    name = models.CharField(max_length=50)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class IceCream(models.Model):
    flavor = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    kiosk = models.ForeignKey(IceCreamKiosk, on_delete=models.CASCADE)

    def __str__(self):
        return self.flavor



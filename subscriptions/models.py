from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class CreditHistory(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    credits_used = models.PositiveIntegerField(default=1)

    action = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.action}"


class SubscriptionPlan(models.Model):
    name = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    credits = models.PositiveIntegerField()

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class UserSubscription(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    plan = models.ForeignKey(
        SubscriptionPlan,
        on_delete=models.SET_NULL,
        null=True
    )

    start_date = models.DateTimeField(auto_now_add=True)

    expiry_date = models.DateTimeField()

    active = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username
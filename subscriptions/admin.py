from django.contrib import admin
from .models import CreditHistory,SubscriptionPlan,UserSubscription
# Register your models here.

admin.site.register(CreditHistory)
admin.site.register(SubscriptionPlan)
admin.site.register(UserSubscription)

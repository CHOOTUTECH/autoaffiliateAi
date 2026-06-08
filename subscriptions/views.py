from django.shortcuts import render
from .models import CreditHistory, SubscriptionPlan, UserSubscription
# Create your views here.
def subscriptions(request):
    return render(request, 'subscription_affiliate_pro_ai/code.html')


#  credit  history:

from django.shortcuts import render


def Dashboard(request):
    return render(request, 'dashboard_affiliate_pro_ai/code.html')



def home(request):
    return render(request, 'home.html')
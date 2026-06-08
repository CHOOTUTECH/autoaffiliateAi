from django.shortcuts import render
from django.shortcuts import redirect

from django.conf import settings
from google_auth_oauthlib.flow import Flow
# Create your views here.
def login(request):
    return render(request, 'login_affiliate_pro_ai/code.html')


def register(request):
    return render(request, 'register_affiliate_pro_ai/code.html')


SCOPES = [
    "https://www.googleapis.com/auth/userinfo.email",
]

def google_login(request):

    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
            }
        },
        scopes=SCOPES,
        redirect_uri="http://localhost:8000/accounts/google/callback/",
    )

    authorization_url, state = flow.authorization_url(
        access_type="offline"
    )

    request.session["state"] = state

    return redirect(authorization_url)

# Google OAuth2 callback view
from django.shortcuts import redirect, render
from django.http import HttpResponse
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from django.conf import settings

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]

def google_callback(request):
    try:
        flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": settings.GOOGLE_CLIENT_ID,
                    "client_secret": settings.GOOGLE_CLIENT_SECRET,
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                }
            },
            scopes=SCOPES,
            state=request.session.get("state"),
            redirect_uri="http://localhost:8000/accounts/google/callback/",
        )

        flow.fetch_token(
            authorization_response=request.build_absolute_uri()
        )

        credentials = flow.credentials

        request.session["token"] = {
            "token": credentials.token,
            "refresh_token": credentials.refresh_token,
            "token_uri": credentials.token_uri,
            "client_id": credentials.client_id,
            "client_secret": credentials.client_secret,
            "scopes": credentials.scopes,
        }

        return redirect("accounts:fetch_emails")

    except Exception as e:
        return HttpResponse(f"Error: {e}")
    
# View to fetch emails using Gmail API
from google.oauth2.credentials import Credentials

def fetch_emails(request):

    token_data = request.session.get("token")

    if not token_data:
        return HttpResponse("Please login first")

    creds = Credentials(
        token=token_data["token"],
        refresh_token=token_data.get("refresh_token"),
        token_uri=token_data["token_uri"],
        client_id=token_data["client_id"],
        client_secret=token_data["client_secret"],
        scopes=token_data["scopes"],
    )

    service = build("gmail", "v1", credentials=creds)

    results = service.users().messages().list(
        userId="me",
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    emails = []

    for msg in messages:
        msg_data = service.users().messages().get(
            userId="me",
            id=msg["id"]
        ).execute()

        emails.append({
            "snippet": msg_data.get("snippet", "")
        })

    return render(
        request,
        "emails.html",
        {"emails": emails}
    )
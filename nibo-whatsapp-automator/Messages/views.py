from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
import os

class CallBack(View):

  def get(self, request, *args, **kwargs):
    webhooks_request = {
      'model': request.GET.get('hub.mode'),
      'token': request.GET.get('hub.verify'),
      'challenge': request.GET.get('hub.challenge')
    }

    try:
      if os.environ['WHATSAPP_TOKEN_VERIFY'] == webhooks_request["token"]:
        return HttpResponse(webhooks_request.challenge, status=200)
    except ValueError as e:
      return HttpResponse(f'error: {e}', status = 403)
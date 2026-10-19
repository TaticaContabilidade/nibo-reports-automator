from django.urls import path
from Messages.views import CallBack

urlpatterns = [
  path('message/', CallBack.as_view(), name="HelloWord"),
]  
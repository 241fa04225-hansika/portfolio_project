from django.urls import path
from .views import home, contact

urlpatterns = [
    path('', home),
#http://127.0.0.1:8000/contact/
    path('contact/', contact),
]
from django.urls import path
from .views import hello_page, api_hello

urlpatterns = [
	path('', hello_page, name='hello'),  # page normale
	path('api/hello/', api_hello, name='api_hello'),  #API DRF
]

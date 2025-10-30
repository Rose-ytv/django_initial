from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response

def hello_page(request):
	return HttpResponse("Hello 'MIAGE-ists' !")
	
@api_view(['GET'])
def api_hello(request):
	return Response({"message": "Hello MIAGE-ists from DRF!"})

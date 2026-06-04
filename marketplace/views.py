from django.shortcuts import render
from .models import Anuncio

def index(request):
    query = request.GET.get('q', '')
    if query:
        todos_anuncios = Anuncio.objects.filter(titulo__icontains=query)
    else:
        todos_anuncios = Anuncio.objects.all()
        
    return render(request, 'marketplace/index.html', {'anuncios': todos_anuncios, 'query': query})
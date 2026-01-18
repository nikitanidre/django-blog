from django.shortcuts import render
from .models import Media

def media_list(request):
    media_files = Media.objects.all()
    return render(request, 'media.html', {'media': media_files})

"""
URL Configuration for music-related endpoints only.

This separates music URLs from authentication URLs for cleaner routing.

Endpoints:
    - GET /api/music/mood/<str:mood>/  - Get playlist for specific mood
    - GET /api/music/moods/            - List all available moods

Example usage:
    - Get happy playlist: GET /api/music/mood/happy/
    - List all moods: GET /api/music/moods/
"""

from django.urls import path
from .music_views import get_mood_playlist, list_all_moods


# Define the URL patterns for music endpoints
urlpatterns = [
    # Get playlist for a specific mood
    # Example: GET /api/music/mood/happy/
    path(
        'mood/<str:mood>/',
        get_mood_playlist,
        name='get_mood_playlist'
    ),
    
    # List all available moods
    # Example: GET /api/music/moods/
    path(
        '',
        list_all_moods,
        name='list_all_moods'
    ),
]

"""
API View for mood-based music recommendations

Returns playlist data based on selected mood
"""

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response


# Mock playlist database (in production, this would come from Spotify API or database)
MOOD_PLAYLISTS = {
    'happy': {
        'title': 'Happy Vibes',
        'emoji': '😊',
        'color': '#FFD700',
        'description': 'Uplifting tracks to keep you smiling!',
        'songs': [
            {'id': 1, 'title': 'Happy', 'artist': 'Pharrell Williams', 'duration': '3:53', 'cover': '🎵'},
            {'id': 2, 'title': "Can't Stop the Feeling!", 'artist': 'Justin Timberlake', 'duration': '3:56', 'cover': '🎶'},
            {'id': 3, 'title': 'Walking on Sunshine', 'artist': 'Katrina and the Waves', 'duration': '3:39', 'cover': '☀️'},
            {'id': 4, 'title': 'Good as Hell', 'artist': 'Lizzo', 'duration': '2:59', 'cover': '✨'},
            {'id': 5, 'title': 'Shake It Off', 'artist': 'Taylor Swift', 'duration': '3:39', 'cover': '💃'},
            {'id': 6, 'title': "Don't Stop Me Now", 'artist': 'Queen', 'duration': '3:29', 'cover': '👑'},
            {'id': 7, 'title': 'I Gotta Feeling', 'artist': 'Black Eyed Peas', 'duration': '4:49', 'cover': '🎉'},
            {'id': 8, 'title': 'Three Little Birds', 'artist': 'Bob Marley', 'duration': '3:00', 'cover': '🐦'},
        ]
    },
    'sad': {
        'title': 'Sad & Emotional',
        'emoji': '😢',
        'color': '#4A90E2',
        'description': 'Songs that understand your feelings',
        'songs': [
            {'id': 1, 'title': 'Someone Like You', 'artist': 'Adele', 'duration': '4:45', 'cover': '💙'},
            {'id': 2, 'title': 'Fix You', 'artist': 'Coldplay', 'duration': '4:55', 'cover': '🔧'},
            {'id': 3, 'title': 'The Night We Met', 'artist': 'Lord Huron', 'duration': '3:28', 'cover': '🌙'},
            {'id': 4, 'title': 'All I Want', 'artist': 'Kodaline', 'duration': '4:09', 'cover': '🎸'},
            {'id': 5, 'title': 'Skinny Love', 'artist': 'Bon Iver', 'duration': '3:58', 'cover': '🍂'},
            {'id': 6, 'title': 'Everybody Hurts', 'artist': 'R.E.M.', 'duration': '5:17', 'cover': '💔'},
            {'id': 7, 'title': 'Hurt', 'artist': 'Johnny Cash', 'duration': '3:38', 'cover': '🎤'},
            {'id': 8, 'title': 'Creep', 'artist': 'Radiohead', 'duration': '3:56', 'cover': '🌧️'},
        ]
    },
    'energetic': {
        'title': 'High Energy',
        'emoji': '🔥',
        'color': '#FF6B6B',
        'description': 'Pump up the volume and get moving!',
        'songs': [
            {'id': 1, 'title': 'Eye of the Tiger', 'artist': 'Survivor', 'duration': '4:04', 'cover': '🐯'},
            {'id': 2, 'title': 'Stronger', 'artist': 'Kanye West', 'duration': '5:11', 'cover': '💪'},
            {'id': 3, 'title': 'Titanium', 'artist': 'David Guetta ft. Sia', 'duration': '4:05', 'cover': '⚡'},
            {'id': 4, 'title': 'Power', 'artist': 'Kanye West', 'duration': '4:52', 'cover': '⚡'},
            {'id': 5, 'title': 'Remember the Name', 'artist': 'Fort Minor', 'duration': '3:50', 'cover': '📝'},
            {'id': 6, 'title': 'Lose Yourself', 'artist': 'Eminem', 'duration': '5:26', 'cover': '🎤'},
            {'id': 7, 'title': 'Thunderstruck', 'artist': 'AC/DC', 'duration': '4:52', 'cover': '⚡'},
            {'id': 8, 'title': 'Uptown Funk', 'artist': 'Mark Ronson ft. Bruno Mars', 'duration': '4:30', 'cover': '🕺'},
        ]
    },
    'chill': {
        'title': 'Chill & Relax',
        'emoji': '😌',
        'color': '#95E1D3',
        'description': 'Smooth sounds for relaxation',
        'songs': [
            {'id': 1, 'title': 'Weightless', 'artist': 'Marconi Union', 'duration': '8:00', 'cover': '🌊'},
            {'id': 2, 'title': 'Sunset Lover', 'artist': 'Petit Biscuit', 'duration': '3:31', 'cover': '🌅'},
            {'id': 3, 'title': 'Electric Feel', 'artist': 'MGMT', 'duration': '3:49', 'cover': '✨'},
            {'id': 4, 'title': 'Feels Like We Only Go Backwards', 'artist': 'Tame Impala', 'duration': '3:12', 'cover': '🌀'},
            {'id': 5, 'title': 'Pink + White', 'artist': 'Frank Ocean', 'duration': '3:04', 'cover': '🌸'},
            {'id': 6, 'title': 'Heat Waves', 'artist': 'Glass Animals', 'duration': '3:58', 'cover': '🔥'},
            {'id': 7, 'title': 'Sweater Weather', 'artist': 'The Neighbourhood', 'duration': '4:00', 'cover': '🧥'},
            {'id': 8, 'title': 'Midnight City', 'artist': 'M83', 'duration': '4:03', 'cover': '🌃'},
        ]
    },
    'heartbreak': {
        'title': 'Heartbreak Healing',
        'emoji': '💔',
        'color': '#C44569',
        'description': 'Songs for a broken heart',
        'songs': [
            {'id': 1, 'title': "We Don't Talk Anymore", 'artist': 'Charlie Puth ft. Selena Gomez', 'duration': '3:37', 'cover': '💬'},
            {'id': 2, 'title': 'Drivers License', 'artist': 'Olivia Rodrigo', 'duration': '4:02', 'cover': '🚗'},
            {'id': 3, 'title': 'Before You Go', 'artist': 'Lewis Capaldi', 'duration': '3:34', 'cover': '👋'},
            {'id': 4, 'title': 'Say Something', 'artist': 'A Great Big World', 'duration': '3:51', 'cover': '🗣️'},
            {'id': 5, 'title': 'When I Was Your Man', 'artist': 'Bruno Mars', 'duration': '3:33', 'cover': '🤵'},
            {'id': 6, 'title': 'Stay', 'artist': 'Rihanna ft. Mikky Ekko', 'duration': '4:00', 'cover': '⚓'},
            {'id': 7, 'title': 'Love Yourself', 'artist': 'Justin Bieber', 'duration': '3:53', 'cover': '💛'},
            {'id': 8, 'title': 'Irreplaceable', 'artist': 'Beyoncé', 'duration': '3:47', 'cover': '👑'},
        ]
    },
    'dreamy': {
        'title': 'Dreamy Escape',
        'emoji': '🌙',
        'color': '#A8E6CF',
        'description': 'Ethereal soundscapes for daydreaming',
        'songs': [
            {'id': 1, 'title': 'Space Song', 'artist': 'Beach House', 'duration': '5:20', 'cover': '🌌'},
            {'id': 2, 'title': 'Apocalypse', 'artist': 'Cigarettes After Sex', 'duration': '5:42', 'cover': '🚬'},
            {'id': 3, 'title': 'Holocene', 'artist': 'Bon Iver', 'duration': '5:36', 'cover': '❄️'},
            {'id': 4, 'title': 'Myth', 'artist': 'Beach House', 'duration': '4:15', 'cover': '✨'},
            {'id': 5, 'title': 'Intro', 'artist': 'The xx', 'duration': '2:07', 'cover': '🎹'},
            {'id': 6, 'title': 'Flightless Bird, American Mouth', 'artist': 'Iron & Wine', 'duration': '4:00', 'cover': '🐦'},
            {'id': 7, 'title': 'Such Great Heights', 'artist': 'Iron & Wine', 'duration': '4:26', 'cover': '🏔️'},
            {'id': 8, 'title': 'To Build a Home', 'artist': 'Cinematic Orchestra', 'duration': '6:18', 'cover': '🏠'},
        ]
    },
    'focused': {
        'title': 'Deep Focus',
        'emoji': '😤',
        'color': '#5F27CD',
        'description': 'Concentration-boosting beats',
        'songs': [
            {'id': 1, 'title': 'Time', 'artist': 'Hans Zimmer', 'duration': '4:35', 'cover': '⏰'},
            {'id': 2, 'title': 'Experience', 'artist': 'Ludovico Einaudi', 'duration': '5:15', 'cover': '🎹'},
            {'id': 3, 'title': 'On Melancholy Hill', 'artist': 'Gorillaz', 'duration': '3:53', 'cover': '🏔️'},
            {'id': 4, 'title': 'Resonance', 'artist': 'Home', 'duration': '3:32', 'cover': '🎮'},
            {'id': 5, 'title': 'Genesis', 'artist': 'Grimes', 'duration': '4:05', 'cover': '🎨'},
            {'id': 6, 'title': 'Strobe', 'artist': 'Deadmau5', 'duration': '10:37', 'cover': '🎧'},
            {'id': 7, 'title': 'Windowlicker', 'artist': 'Aphex Twin', 'duration': '6:07', 'cover': '🪟'},
            {'id': 8, 'title': 'Kiara', 'artist': 'Bonobo', 'duration': '4:05', 'cover': '🌿'},
        ]
    },
    'euphoric': {
        'title': 'Euphoric Bliss',
        'emoji': '✨',
        'color': '#F9CA24',
        'description': 'Pure musical ecstasy',
        'songs': [
            {'id': 1, 'title': 'Levels', 'artist': 'Avicii', 'duration': '3:18', 'cover': '📈'},
            {'id': 2, 'title': 'Clarity', 'artist': 'Zedd ft. Foxes', 'duration': '4:31', 'cover': '💎'},
            {'id': 3, 'title': 'Animals', 'artist': 'Martin Garrix', 'duration': '5:02', 'cover': '🦁'},
            {'id': 4, 'title': 'Fade Into Darkness', 'artist': 'Avicii', 'duration': '3:25', 'cover': '🌅'},
            {'id': 5, 'title': 'Reload', 'artist': 'Sebastian Ingrosso & Tommy Trash', 'duration': '3:28', 'cover': '🔄'},
            {'id': 6, 'title': 'Calling (Lose My Mind)', 'artist': 'Alesso & Sebastian Ingrosso', 'duration': '3:31', 'cover': '📞'},
            {'id': 7, 'title': 'One (Your Name)', 'artist': 'Swedish House Mafia', 'duration': '3:42', 'cover': '1️⃣'},
            {'id': 8, 'title': 'Language', 'artist': 'Porter Robinson', 'duration': '4:19', 'cover': '🌐'},
        ]
    },
}


@api_view(['GET'])
@permission_classes([AllowAny])
def get_mood_playlist(request, mood):
    """
    Get playlist for a specific mood
    
    Endpoint: GET /api/music/mood/<mood>/
    
    Returns playlist data with songs for the specified mood
    
    Args:
        mood (str): Mood name (happy, sad, energetic, etc.)
    
    Returns:
        JSON response with playlist data or 404 if mood not found
    """
    print(f"🎵 Mood request received: {mood}")
    
    # Normalize mood (lowercase, strip whitespace)
    mood = mood.lower().strip()
    
    # Check if mood exists in our database
    if mood in MOOD_PLAYLISTS:
        playlist = MOOD_PLAYLISTS[mood]
        print(f"✅ Found playlist for mood: {mood}")
        
        return Response({
            'success': True,
            'mood': mood,
            'playlist': playlist
        })
    else:
        print(f"❌ Mood not found: {mood}")
        return Response({
            'success': False,
            'error': f'Mood "{mood}" not found. Available moods: {list(MOOD_PLAYLISTS.keys())}'
        }, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
@permission_classes([AllowAny])
def list_all_moods(request):
    """
    List all available moods
    
    Endpoint: GET /api/music/moods/
    
    Returns list of all available moods with basic info
    """
    moods_list = []
    for mood_key, mood_data in MOOD_PLAYLISTS.items():
        moods_list.append({
            'key': mood_key,
            'title': mood_data['title'],
            'emoji': mood_data['emoji'],
            'song_count': len(mood_data['songs'])
        })
    
    print(f"📋 Returning list of {len(moods_list)} moods")
    
    return Response({
        'success': True,
        'moods': moods_list
    })

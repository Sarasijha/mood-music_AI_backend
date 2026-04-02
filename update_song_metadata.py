"""
Update Dummy Song Data with Real MP3 Files

This script:
1. Scans your downloaded MP3 files
2. Reads their metadata (title, artist, duration)
3. Updates the music_views.py file with real data
4. Creates a backup of the original file
"""

import os
import re
from pathlib import Path
from datetime import datetime

try:
    from mutagen.mp3 import MP3
    from mutagen.id3 import ID3, TIT2, TPE1
    HAS_MUTAGEN = True
except ImportError:
    print("⚠️  Installing mutagen for MP3 metadata reading...")
    os.system('pip install mutagen')
    try:
        from mutagen.mp3 import MP3
        from mutagen.id3 import ID3, TIT2, TPE1
        HAS_MUTAGEN = True
    except ImportError:
        HAS_MUTAGEN = False
        print("❌ Could not install mutagen. Will use filename-based detection.")

# Configuration
MUSIC_DIR = Path(r"c:\music_app\server\media\music")
BACKEND_DIR = Path(r"c:\music_app\server\accounts")
VIEWS_FILE = BACKEND_DIR / "music_views.py"

def get_mp3_metadata(mp3_path):
    """Extract metadata from MP3 file"""
    metadata = {
        'title': mp3_path.stem,  # Default to filename
        'artist': 'Unknown Artist',
        'duration': '0:00'
    }
    
    if not HAS_MUTAGEN:
        return metadata
    
    try:
        audio = MP3(mp3_path)
        duration_seconds = int(audio.info.length)
        minutes = duration_seconds // 60
        seconds = duration_seconds % 60
        metadata['duration'] = f"{minutes}:{seconds:02d}"
        
        # Try to read ID3 tags
        if mp3_path.suffix.lower() == '.mp3':
            try:
                tags = ID3(mp3_path)
                if TIT2 in tags:
                    metadata['title'] = str(tags[TIT2])
                if TPE1 in tags:
                    metadata['artist'] = str(tags[TPE1])
            except:
                pass
    except Exception as e:
        print(f"⚠️  Error reading {mp3_path.name}: {e}")
    
    return metadata

def update_mood_playlists(mp3_metadata_map):
    """Update the MOOD_PLAYLISTS dictionary in music_views.py"""
    
    if not VIEWS_FILE.exists():
        print(f"❌ File not found: {VIEWS_FILE}")
        return False
    
    # Read the current file
    with open(VIEWS_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create backup
    backup_path = BACKEND_DIR / f"music_views_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.py"
    with open(backup_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"💾 Created backup: {backup_path}")
    
    # Update each mood's songs
    moods = ['happy', 'sad', 'energetic', 'chill', 'heartbreak', 'dreamy', 'focused', 'euphoric']
    
    for mood in moods:
        # Find the songs array for this mood
        pattern = rf"('{mood}':\s*{{[^}}]*?'songs':\s*\[)([^\]]*)(\])"
        match = re.search(pattern, content, re.DOTALL)
        
        if match:
            # We found the songs array for this mood
            songs_array_start = match.start(2)
            songs_array_end = match.end(2)
            
            # Build new songs array based on available MP3s
            new_songs = []
            for song_id in range(1, 9):
                if song_id in mp3_metadata_map:
                    meta = mp3_metadata_map[song_id]
                    song_data = {
                        'id': song_id,
                        'title': meta['title'],
                        'artist': meta['artist'],
                        'duration': meta['duration'],
                        'cover': '🎵'  # Generic music emoji
                    }
                    new_songs.append(song_data)
            
            # Format as Python list
            songs_text = "\n"
            for song in new_songs:
                songs_text += f"            {repr(song)},\n"
            
            # Replace in content
            content = content[:songs_array_start] + songs_text + content[songs_array_end:]
            print(f"✅ Updated {mood} playlist with {len(new_songs)} songs")
    
    # Write updated content
    with open(VIEWS_FILE, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Updated {VIEWS_FILE}")
    return True

def main():
    print("\n" + "="*60)
    print("🎵 Update Dummy Data with Real MP3 Metadata")
    print("="*60 + "\n")
    
    # Scan for MP3 files
    mp3_files = sorted(MUSIC_DIR.glob("*.mp3"))
    
    if not mp3_files:
        print("❌ No MP3 files found in music directory!")
        print(f"   Directory: {MUSIC_DIR}")
        print("\n💡 Download MP3s first or use existing WAV files.")
        input("\nPress ENTER to exit...")
        return
    
    print(f"📂 Found {len(mp3_files)} MP3 file(s):\n")
    
    # Extract metadata from each MP3
    mp3_metadata_map = {}
    for mp3_file in mp3_files:
        # Extract song ID from filename (e.g., "1.mp3" → ID=1)
        try:
            song_id = int(mp3_file.stem)
            metadata = get_mp3_metadata(mp3_file)
            mp3_metadata_map[song_id] = metadata
            
            print(f"  ✓ {mp3_file.name}")
            print(f"    Title: {metadata['title']}")
            print(f"    Artist: {metadata['artist']}")
            print(f"    Duration: {metadata['duration']}")
            print()
        except ValueError:
            print(f"⚠️  Skipping {mp3_file.name} (filename must be a number like 1.mp3)")
    
    if not mp3_metadata_map:
        print("❌ No valid MP3 files found!")
        input("\nPress ENTER to exit...")
        return
    
    # Update the views file
    print("\n⏳ Updating song metadata in code...\n")
    success = update_mood_playlists(mp3_metadata_map)
    
    if success:
        print("\n" + "="*60)
        print("✅ SUCCESS!")
        print("="*60)
        print("\n📋 What was done:")
        print(f"   • Scanned {len(mp3_metadata_map)} MP3 file(s)")
        print("   • Extracted metadata (title, artist, duration)")
        print("   • Updated all 8 mood playlists")
        print("   • Created backup of original file")
        
        print("\n🔄 Next steps:")
        print("   1. Restart Django backend:")
        print("      cd c:\\music_app\\server")
        print("      python manage.py runserver")
        print("\n   2. Refresh browser and enjoy REAL music with REAL metadata! 🎵")
        
        print("\n💡 Note: If metadata is incorrect, you can:")
        print("   - Edit music_views.py manually")
        print("   - Or restore from backup file")
    else:
        print("\n❌ Failed to update file!")
    
    input("\nPress ENTER to exit...")

if __name__ == '__main__':
    main()

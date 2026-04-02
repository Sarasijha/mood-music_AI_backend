# 🎵 Complete MP3 Integration Guide

## 🚀 **REPLACE DUMMY DATA WITH REAL MP3s**

This guide shows you how to replace test audio and dummy data with your downloaded real MP3s!

---

## ⚡ **QUICK START (5 Minutes)**

### Step 1: Download MP3s

Run this script which opens music sites for you:

```powershell
cd c:\music_app
.\open_music_sites.ps1
```

Download 8 MP3 songs from:
- https://pixabay.com/music/ (easiest - no account needed)
- https://www.bensound.com/free-music
- https://freemusicarchive.org/

### Step 2: Replace WAV with MP3

Run the replacement script:

```powershell
cd c:\music_app
.\replace_with_mp3.ps1
```

This script will:
- Find your downloaded MP3s
- Let you choose which song goes in which slot
- Backup old WAV files
- Install new MP3s as 1.mp3, 2.mp3... 8.mp3

### Step 3: Update Song Metadata

Run the metadata updater:

```powershell
cd c:\music_app
python update_song_metadata.py
```

This will:
- Read MP3 metadata (title, artist, duration)
- Update all mood playlists with real data
- Create backup of original code

### Step 4: Restart Backend

```bash
cd c:\music_app\server
python manage.py runserver
```

### Step 5: Test!

Refresh browser → http://localhost:5173  
Login → Click mood → Press play ▶️

**You'll hear REAL MUSIC with REAL metadata!** 🎵

---

## 📋 **DETAILED STEPS**

### Method A: Automated (Recommended)

#### Script 1: Download Helper
**File:** `auto_download_mp3.ps1`

Opens music sites and helps you download:
```powershell
.\auto_download_mp3.ps1
```

#### Script 2: File Replacer
**File:** `replace_with_mp3.ps1`

Interactive script that:
- Shows current files (WAV test tones)
- Finds your downloaded MP3s
- Lets you map MP3s to slots (1-8)
- Backs up old files
- Installs new MP3s

#### Script 3: Metadata Updater
**File:** `update_song_metadata.py`

Python script that:
- Scans MP3 files
- Reads ID3 tags (title, artist, duration)
- Updates `music_views.py` automatically
- Creates backup

---

### Method B: Manual

If you prefer full control:

#### 1. Download MP3s Manually

Go to these sites:
- **Pixabay Music**: https://pixabay.com/music/
- **Bensound**: https://www.bensound.com/free-music
- **Free Music Archive**: https://freemusicarchive.org/

Download 8 songs you like.

#### 2. Rename Files

In your Downloads folder:
```
"Happy Song.mp3" → "1.mp3"
"Sad Piano.mp3" → "2.mp3"
"Energetic Dance.mp3" → "3.mp3"
... etc up to 8.mp3
```

#### 3. Copy to Music Folder

Move all renamed files to:
```
c:\music_app\server\media\music\
```

#### 4. Update Metadata Manually

Open: `c:\music_app\server\accounts\music_views.py`

Find each mood's songs array and update:

**Before (dummy data):**
```python
'songs': [
    {'id': 1, 'title': 'Happy', 'artist': 'Pharrell Williams', ...},
    ...
]
```

**After (real data):**
```python
'songs': [
    {'id': 1, 'title': 'Your Actual Song Title', 'artist': 'Actual Artist', 'duration': '3:45', ...},
    ...
]
```

Do this for all 8 moods.

#### 5. Restart Backend

```bash
cd c:\music_app\server
python manage.py runserver
```

---

## 🔧 **WHAT EACH SCRIPT DOES**

### Script Comparison:

| Script | Purpose | When to Use |
|--------|---------|-------------|
| `auto_download_mp3.ps1` | Opens sites & finds downloads | First time setup |
| `replace_with_mp3.ps1` | Swaps WAV → MP3 files | Replacing test audio |
| `update_song_metadata.py` | Updates song titles/artists | After adding MP3s |

### Recommended Order:

1. **First time:** Run `auto_download_mp3.ps1` → Download MP3s
2. **Then:** Run `replace_with_mp3.ps1` → Install MP3s
3. **Finally:** Run `update_song_metadata.py` → Update metadata
4. **Done:** Restart backend

---

## ✅ **VERIFICATION CHECKLIST**

After setup, verify:

- [ ] MP3 files in `server/media/music/`
- [ ] Files named 1.mp3 through 8.mp3
- [ ] Metadata updated in `music_views.py`
- [ ] Backend restarted
- [ ] Browser refreshed (Ctrl+Shift+R)
- [ ] Can hear real music
- [ ] Song titles match actual MP3s
- [ ] Progress bar shows correct duration

---

## 🎯 **EXPECTED RESULTS**

### Before (Dummy Data):
```
Playing: "Happy" by Pharrell Williams
Duration: 3:53
Audio: Test tone (WAV file)
```

### After (Real MP3s):
```
Playing: "Your Downloaded Song" by Actual Artist
Duration: 3:45
Audio: Real MP3 music! 🎵
```

---

## 💡 **TROUBLESHOOTING**

### Issue: No MP3 Files Found

**Solution:**
- Make sure files are in Downloads folder
- Check file extension is `.mp3`
- Download at least 1 file before running scripts

### Issue: Metadata Not Updated

**Solution:**
- Check if mutagen installed: `pip install mutagen`
- Run metadata script again: `python update_song_metadata.py`
- Or update manually in `music_views.py`

### Issue: Still Hearing Test Tones

**Solution:**
- Verify MP3 files exist: `dir server\media\music\*.mp3`
- Check code loads MP3 (not WAV)
- Hard refresh browser (Ctrl+Shift+R)
- Clear browser cache

### Issue: Wrong Duration Displayed

**Solution:**
- Run metadata updater script again
- Or manually edit `music_views.py`
- Duration format: `"3:45"` (minutes:seconds)

---

## 🎼 **SONG ORGANIZATION TIPS**

### By Mood (Recommended):

Organize your 8 MP3s to match moods:

| Slot | Mood | Song Type |
|------|------|-----------|
| 1 | Happy | Upbeat, cheerful |
| 2 | Sad | Emotional, slow |
| 3 | Energetic | Fast, high-energy |
| 4 | Chill | Relaxed, calm |
| 5 | Heartbreak | Melancholic, longing |
| 6 | Dreamy | Ethereal, ambient |
| 7 | Focused | Minimal, repetitive |
| 8 | Euphoric | Epic, uplifting |

### Same Songs for All Moods (Simpler):

Use the same 8 MP3s for every mood:
- Just download any 8 songs you like
- Don't worry about mood matching
- System works either way!

---

## 📊 **FILE STRUCTURE**

After complete setup:

```
c:\music_app\
├── auto_download_mp3.ps1      # Download helper
├── replace_with_mp3.ps1       # File swapper
├── update_song_metadata.py    # Metadata updater
└── server\
    └── media\
        └── music\
            ├── 1.mp3          ← Your real MP3s
            ├── 2.mp3
            ├── 3.mp3
            ├── 4.mp3
            ├── 5.mp3
            ├── 6.mp3
            ├── 7.mp3
            └── 8.mp3
    └── accounts\
        └── music_views.py     ← Updated with real metadata
```

---

## 🔄 **BACKUP & RESTORE**

### Automatic Backups Created:

**WAV files backed up to:**
```
server/media/music/backup_YYYYMMDD_HHMMSS/
```

**Code backed up to:**
```
server/accounts/music_views_backup_YYYYMMDD_HHMMSS.py
```

### To Restore Original:

If something goes wrong:

**Restore WAV files:**
```powershell
Copy-Item -Path "server/media/music/backup_*/1.wav" -Destination "server/media/music/" -Force
```

**Restore code:**
```powershell
Copy-Item -Path "server/accounts/music_views_backup_*.py" -Destination "server/accounts/music_views.py" -Force
```

---

## 🎉 **SUMMARY**

### What You're Doing:
✅ Replacing test WAV files with real MP3s  
✅ Updating dummy song metadata with real data  
✅ Making the app actually usable with real music  

### Time Required:
- **Downloading:** 2-3 minutes
- **Installing:** 1 minute (automated)
- **Metadata update:** 30 seconds (automated)
- **Total:** ~5 minutes

### Result:
🎵 Real music playing  
🎵 Real song titles  
🎵 Real artist names  
🎵 Real durations  
🎵 Professional music player!  

---

## 📞 **READY TO START?**

### Quick Start Commands:

```powershell
# 1. Download MP3s
cd c:\music_app
.\auto_download_mp3.ps1

# 2. Replace WAV with MP3
.\replace_with_mp3.ps1

# 3. Update metadata
python update_song_metadata.py

# 4. Restart backend
cd server
python manage.py runserver
```

**That's it! Refresh browser and enjoy! 🎵**

---

**Created:** April 2, 2026  
**Scripts:** 3 automated helpers  
**Result:** Fully functional music player with real MP3s!

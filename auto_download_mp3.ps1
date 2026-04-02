# Automated MP3 Download & Integration Script
# Makes it super easy to download and set up real MP3s

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "🎵 Real MP3 Setup Assistant" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$downloadsDir = "$env:USERPROFILE\Downloads"
$targetDir = "c:\music_app\server\media\music"

Write-Host "📂 Downloads: $downloadsDir" -ForegroundColor Yellow
Write-Host "📁 Target: $targetDir`n" -ForegroundColor Yellow

Write-Host "STEP 1: Download Songs" -ForegroundColor Cyan
Write-Host "─────────────────────────────────────" -ForegroundColor Gray
Write-Host "`nOpening recommended music sites...`n" -ForegroundColor White

# Open best sites
Start-Process "https://pixabay.com/music/"
Write-Host "✅ Opened: Pixabay Music (No account needed)" -ForegroundColor Green
Start-Sleep -Milliseconds 500

Start-Process "https://www.bensound.com/free-music"
Write-Host "✅ Opened: Bensound (Professional quality)" -ForegroundColor Green
Start-Sleep -Milliseconds 500

Start-Process "https://freemusicarchive.org/"
Write-Host "✅ Opened: Free Music Archive (Completely free)" -ForegroundColor Green

Write-Host "`n💡 INSTRUCTIONS:" -ForegroundColor Yellow
Write-Host "1. Download 8 MP3 songs from any of these sites" -ForegroundColor White
Write-Host "2. Save them to your Downloads folder" -ForegroundColor White
Write-Host "3. Come back here when done (press Enter to continue)`n" -ForegroundColor White

Read-Host "Press ENTER when you've downloaded at least 1 song..."

Write-Host "`nSTEP 2: Auto-Setup" -ForegroundColor Cyan
Write-Host "─────────────────────────────────────" -ForegroundColor Gray

# Find recent MP3 downloads
$recentMp3s = Get-ChildItem -Path $downloadsDir -Filter "*.mp3" | 
    Sort-Object LastWriteTime -Descending | 
    Select-Object -First 8

if ($recentMp3s.Count -eq 0) {
    Write-Host "`n❌ No MP3 files found in Downloads!" -ForegroundColor Red
    Write-Host "Please download at least one MP3 file first." -ForegroundColor Yellow
    Read-Host "Press ENTER to exit"
    exit
}

Write-Host "`n📊 Found $($recentMp3s.Count) MP3 file(s):`n" -ForegroundColor Green

for ($i = 0; $i -lt $recentMp3s.Count; $i++) {
    $file = $recentMp3s[$i]
    $newName = "$($i + 1).mp3"
    $targetPath = Join-Path $targetDir $newName
    
    Write-Host "  $($i + 1). $($file.Name)" -ForegroundColor Gray
    
    try {
        Copy-Item -Path $file.FullName -Destination $targetPath -Force
        Write-Host "     ✅ Copied → $newName" -ForegroundColor Green
    }
    catch {
        Write-Host "     ❌ Error: $_" -ForegroundColor Red
    }
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Summary:" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$installedFiles = Get-ChildItem -Path $targetDir -Filter "*.mp3" | Sort-Object Name
if ($installedFiles.Count -gt 0) {
    Write-Host "✅ Successfully installed $($installedFiles.Count) MP3 file(s)!`n" -ForegroundColor Green
    
    Write-Host "NEXT STEPS:" -ForegroundColor Yellow
    Write-Host "1. Update code in MusicPlayer.jsx line 94:" -ForegroundColor White
    Write-Host "   Change .wav to .mp3" -ForegroundColor Gray
    Write-Host "`n2. Restart Django backend:" -ForegroundColor White
    Write-Host "   cd c:\music_app\server" -ForegroundColor Gray
    Write-Host "   python manage.py runserver" -ForegroundColor Gray
    Write-Host "`n3. Test in browser! 🎵" -ForegroundColor Green
} else {
    Write-Host "⚠️  No files were installed. Please try again." -ForegroundColor Yellow
}

Write-Host "`nPress any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

# Quick Download Helper - Opens recommended music sites

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "🎵 Music Download Assistant" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "Opening recommended music websites...`n" -ForegroundColor Yellow

Write-Host "1️⃣  Bensound (Recommended - Professional Quality)" -ForegroundColor Green
Start-Process "https://www.bensound.com/free-music"
Write-Host "   → Click any song → Download MP3 → Save to Downloads`n" -ForegroundColor Gray

Write-Host "2️⃣  Pixabay Music (No Account Needed)" -ForegroundColor Green
Start-Process "https://pixabay.com/music/"
Write-Host "   → Search by mood → Download MP3 → No registration`n" -ForegroundColor Gray

Write-Host "3️⃣  Free Music Archive (Completely Free)" -ForegroundColor Green
Start-Process "https://freemusicarchive.org/"
Write-Host "   → Browse genres → Download → Copyright-free`n" -ForegroundColor Gray

Write-Host "4️⃣  NCS (Electronic/EDM)" -ForegroundColor Green
Start-Process "https://ncsmusic.com/"
Write-Host "   → High-energy tracks → Electronic music`n" -ForegroundColor Gray

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "WHAT TO DO:" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "Step 1: Download 8 songs from any of these sites" -ForegroundColor White
Write-Host "Step 2: Rename them to: 1.mp3, 2.mp3, ... 8.mp3" -ForegroundColor White
Write-Host "Step 3: Move to: c:\music_app\server\media\music\" -ForegroundColor White
Write-Host "Step 4: Restart backend: python manage.py runserver" -ForegroundColor White
Write-Host "Step 5: Test in browser! 🎵`n" -ForegroundColor Green

Write-Host "Detailed guide saved at: c:\music_app\QUICK_SONG_DOWNLOADS.md`n" -ForegroundColor Yellow

Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

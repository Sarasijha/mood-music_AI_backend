# Replace Test Audio with Real MP3s
# This script helps you swap WAV files for MP3s

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "🎵 Replace Test Audio with Real MP3s" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$downloadsDir = "$env:USERPROFILE\Downloads"
$targetDir = "c:\music_app\server\media\music"

Write-Host "📂 Current files in music folder:" -ForegroundColor Yellow
$currentFiles = Get-ChildItem -Path $targetDir
foreach ($file in $currentFiles) {
    Write-Host "   $($file.Name) ($([math]::Round($file.Length/1KB, 1)) KB)" -ForegroundColor Gray
}

Write-Host "`n💡 This script will:" -ForegroundColor Cyan
Write-Host "1. Find your recently downloaded MP3s" -ForegroundColor White
Write-Host "2. Let you choose which replaces which" -ForegroundColor White
Write-Host "3. Backup old files and install new ones" -ForegroundColor White

Read-Host "`nPress ENTER to continue..."

# Find recent MP3 downloads (last 7 days)
$cutoffDate = (Get-Date).AddDays(-7)
$recentMp3s = Get-ChildItem -Path $downloadsDir -Filter "*.mp3" | 
    Where-Object { $_.LastWriteTime -gt $cutoffDate } |
    Sort-Object LastWriteTime -Descending

if ($recentMp3s.Count -eq 0) {
    Write-Host "`n❌ No recently downloaded MP3 files found!" -ForegroundColor Red
    Write-Host "Please download MP3s first from:" -ForegroundColor Yellow
    Write-Host "  - https://pixabay.com/music/" -ForegroundColor Gray
    Write-Host "  - https://www.bensound.com/free-music" -ForegroundColor Gray
    Write-Host "  - https://freemusicarchive.org/" -ForegroundColor Gray
    Read-Host "Press ENTER to exit"
    exit
}

Write-Host "`n✅ Found $($recentMp3s.Count) recently downloaded MP3(s):`n" -ForegroundColor Green

# Show available MP3s
for ($i = 0; $i -lt $recentMp3s.Count; $i++) {
    $file = $recentMp3s[$i]
    Write-Host "  [$($i+1)] $($file.Name)" -ForegroundColor White
    Write-Host "      Size: $([math]::Round($file.Length/1KB, 1)) KB" -ForegroundColor Gray
    Write-Host "      Downloaded: $($file.LastWriteTime)" -ForegroundColor Gray
    Write-Host ""
}

Write-Host "`n📋 INSTRUCTIONS:" -ForegroundColor Cyan
Write-Host "For each slot (1-8), enter the number of the MP3 file you want to use." -ForegroundColor White
Write-Host "Press ENTER to skip a slot (keep existing file)." -ForegroundColor Gray
Write-Host ""

# Create backup directory
$backupDir = Join-Path $targetDir "backup_$(Get-Date -Format 'yyyyMMdd_HHmmss')"
New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
Write-Host "💾 Created backup folder: $backupDir`n" -ForegroundColor Yellow

# Map slots to files
$slotMapping = @{}

for ($slot = 1; $slot -le 8; $slot++) {
    $choice = Read-Host "Slot #$slot → Enter MP3 number (1-$($recentMp3s.Count)) or ENTER to skip"
    
    if ([string]::IsNullOrWhiteSpace($choice)) {
        Write-Host "   ⊘ Skipped - keeping existing file" -ForegroundColor Gray
        continue
    }
    
    $choiceNum = [int]$choice - 1
    if ($choiceNum -ge 0 -and $choiceNum -lt $recentMp3s.Count) {
        $selectedFile = $recentMp3s[$choiceNum]
        $slotMapping[$slot] = $selectedFile
        Write-Host "   ✅ Will use: $($selectedFile.Name)" -ForegroundColor Green
    } else {
        Write-Host "   ❌ Invalid choice" -ForegroundColor Red
    }
}

# Process the mapping
Write-Host "`n⏳ Processing replacements..." -ForegroundColor Yellow

foreach ($slot in $slotMapping.Keys) {
    $mp3File = $slotMapping[$slot]
    $oldFile = Get-ChildItem -Path (Join-Path $targetDir "$slot.wav") -ErrorAction SilentlyContinue
    $newFileName = "$slot.mp3"
    $newFilePath = Join-Path $targetDir $newFileName
    
    # Backup old file
    if ($oldFile) {
        $backupPath = Join-Path $backupDir $oldFile.Name
        Copy-Item -Path $oldFile.FullName -Destination $backupPath -Force
        Write-Host "  💾 Backed up: $($oldFile.Name)" -ForegroundColor Yellow
    }
    
    # Copy new file
    Copy-Item -Path $mp3File.FullName -Destination $newFilePath -Force
    Write-Host "  ✅ Installed: Slot #$slot ← $($mp3File.Name)" -ForegroundColor Green
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Summary:" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$installedFiles = Get-ChildItem -Path $targetDir -Filter "*.mp3" | Sort-Object Name
Write-Host "✅ Installed $($installedFiles.Count) MP3 file(s):" -ForegroundColor Green
foreach ($file in $installedFiles) {
    Write-Host "   ✓ $($file.Name) ($([math]::Round($file.Length/1KB, 1)) KB)" -ForegroundColor Gray
}

Write-Host "`n💾 Old files backed up to:" -ForegroundColor Yellow
Write-Host "   $backupDir" -ForegroundColor Gray

Write-Host "`n🔄 NEXT STEPS:" -ForegroundColor Cyan
Write-Host "1. Backend is already configured for smart loading (MP3 → WAV)" -ForegroundColor White
Write-Host "2. Just restart the Django backend:" -ForegroundColor Gray
Write-Host "   cd c:\music_app\server" -ForegroundColor DarkGray
Write-Host "   python manage.py runserver" -ForegroundColor DarkGray
Write-Host "3. Refresh browser and enjoy REAL MUSIC! 🎵" -ForegroundColor Green

Write-Host "`nPress any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

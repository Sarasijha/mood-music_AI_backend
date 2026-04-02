# Quick Song Setup Script for YouTube Audio Library
# This script helps you organize downloaded songs into your music app

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "🎵 YouTube Audio Library Song Setup" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Target directory
$targetDir = "c:\music_app\server\media\music"

# Ensure target directory exists
if (-not (Test-Path $targetDir)) {
    New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
    Write-Host "✅ Created directory: $targetDir" -ForegroundColor Green
}

Write-Host "📁 Music directory: $targetDir`n" -ForegroundColor Yellow

# Instructions
Write-Host "INSTRUCTIONS:" -ForegroundColor Cyan
Write-Host "1. Download songs from YouTube Audio Library" -ForegroundColor White
Write-Host "2. Note the download location (usually Downloads folder)" -ForegroundColor White
Write-Host "3. Enter the full path to each song below`n" -ForegroundColor White

# Collect 8 songs from user
$songs = @()
Write-Host "Enter full path for each song (or press ENTER to skip):`n" -ForegroundColor Yellow

for ($i = 1; $i -le 8; $i++) {
    $songPath = Read-Host "Song #$i full path"
    
    if ([string]::IsNullOrWhiteSpace($songPath)) {
        Write-Host "⊘ Skipped song #$i" -ForegroundColor Gray
        continue
    }
    
    # Remove quotes if present
    $songPath = $songPath.Trim('"').Trim("'")
    
    # Check if file exists
    if (-not (Test-Path $songPath)) {
        Write-Host "❌ File not found: $songPath" -ForegroundColor Red
        $i--  # Retry this slot
        continue
    }
    
    # Get filename without extension
    $fileName = [System.IO.Path]::GetFileNameWithoutExtension($songPath)
    $extension = [System.IO.Path]::GetExtension($songPath)
    
    # Validate it's an MP3
    if ($extension -ne ".mp3") {
        Write-Host "⚠️  Warning: File is not MP3 (extension: $extension)" -ForegroundColor Yellow
        $continue = Read-Host "Continue anyway? (y/n)"
        if ($continue -ne "y") {
            $i--
            continue
        }
    }
    
    # Create target filename
    $targetName = "$i.mp3"
    $targetPath = Join-Path $targetDir $targetName
    
    try {
        # Copy file
        Copy-Item -Path $songPath -Destination $targetPath -Force
        Write-Host "✅ Copied: $fileName → $targetName" -ForegroundColor Green
    }
    catch {
        Write-Host "❌ Error copying file: $_" -ForegroundColor Red
        $i--  # Retry
        continue
    }
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Summary:" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# List all MP3 files in target directory
$mp3Files = Get-ChildItem -Path $targetDir -Filter "*.mp3" | Sort-Object Name

if ($mp3Files.Count -eq 0) {
    Write-Host "⚠️  No MP3 files found in $targetDir" -ForegroundColor Yellow
} else {
    Write-Host "📊 Files in music directory:`n" -ForegroundColor Yellow
    foreach ($file in $mp3Files) {
        $sizeMB = [math]::Round($file.Length / 1MB, 2)
        Write-Host "  ✓ $($file.Name) ($sizeMB MB)" -ForegroundColor Green
    }
    
    Write-Host "`n✅ Total songs: $($mp3Files.Count)/8" -ForegroundColor Cyan
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "NEXT STEPS:" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "1. Restart your Django backend:" -ForegroundColor White
Write-Host "   cd c:\music_app\server" -ForegroundColor Gray
Write-Host "   python manage.py runserver`n" -ForegroundColor Gray

Write-Host "2. Test in browser:" -ForegroundColor White
Write-Host "   http://localhost:5173" -ForegroundColor Gray
Write-Host "   → Login → Click mood → Press play ▶️`n" -ForegroundColor Gray

Write-Host "3. You should hear your songs! 🎵`n" -ForegroundColor Green

Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

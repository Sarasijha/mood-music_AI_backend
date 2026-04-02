# Test Music API Script for PowerShell
# Tests all music-related endpoints

$baseUrl = "http://127.0.0.1:8000"

Write-Host "`n==================================" -ForegroundColor Cyan
Write-Host "🎵 Testing Music API Endpoints" -ForegroundColor Cyan
Write-Host "==================================`n" -ForegroundColor Cyan

# Test 1: List all moods
Write-Host "1️⃣  Testing: List All Moods" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/music/moods/" -Method Get
    Write-Host "✅ SUCCESS!" -ForegroundColor Green
    Write-Host "   Available moods: $($response.moods.Count)" -ForegroundColor Green
    $response.moods | ForEach-Object {
        Write-Host "   - $($_.key): $($_.title) ($($_.song_count) songs)" -ForegroundColor White
    }
} catch {
    Write-Host "❌ FAILED: $_" -ForegroundColor Red
    Write-Host "   Make sure Django backend is running!" -ForegroundColor Red
}

Write-Host ""

# Test 2: Get specific mood playlist (Happy)
Write-Host "2️⃣  Testing: Happy Playlist" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/music/mood/happy/" -Method Get
    Write-Host "✅ SUCCESS!" -ForegroundColor Green
    Write-Host "   Playlist: $($response.playlist.title)" -ForegroundColor Cyan
    Write-Host "   Songs: $($response.playlist.songs.Count)" -ForegroundColor Green
    Write-Host "`n   First 3 songs:" -ForegroundColor White
    $response.playlist.songs[0..2] | ForEach-Object {
        Write-Host "   • $($_.title) - $($_.artist) ($($_.duration))" -ForegroundColor Gray
    }
} catch {
    Write-Host "❌ FAILED: $_" -ForegroundColor Red
}

Write-Host ""

# Test 3: Get another mood (Energetic)
Write-Host "3️⃣  Testing: Energetic Playlist" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/music/mood/energetic/" -Method Get
    Write-Host "✅ SUCCESS!" -ForegroundColor Green
    Write-Host "   Playlist: $($response.playlist.title)" -ForegroundColor Cyan
    Write-Host "   Color: $($response.playlist.color}" -ForegroundColor White
} catch {
    Write-Host "❌ FAILED: $_" -ForegroundColor Red
}

Write-Host ""

# Test 4: Invalid mood (should return 404)
Write-Host "4️⃣  Testing: Invalid Mood (expecting 404)" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/music/mood/invalid_mood/" -Method Get
    Write-Host "⚠️  Unexpected success" -ForegroundColor Yellow
} catch {
    if ($_.Exception.Response.StatusCode -eq 404) {
        Write-Host "✅ CORRECTLY RETURNED 404" -ForegroundColor Green
        $errorBody = $_.ErrorDetails.Message | ConvertFrom-Json
        Write-Host "   Error message: $($errorBody.error)" -ForegroundColor Gray
    } else {
        Write-Host "❌ WRONG ERROR: $_" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "==================================" -ForegroundColor Cyan
Write-Host "Testing Complete!" -ForegroundColor Cyan
Write-Host "==================================`n" -ForegroundColor Cyan

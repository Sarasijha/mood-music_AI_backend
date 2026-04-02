# Quick PowerShell Test Script for Django API
# Run this in PowerShell after starting the Django server

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  MOOD MUSIC API - QUICK TEST" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$BASE_URL = "http://localhost:8000"

# Test 1: Signup
Write-Host "[TEST 1] User Signup..." -ForegroundColor Yellow
try {
    $signupBody = @{
        name = "PowerShell User"
        email = "powershell@test.com"
        password = "testpass123"
        confirm_password = "testpass123"
    } | ConvertTo-Json

    $signupResponse = Invoke-WebRequest -Uri "$BASE_URL/api/auth/signup/" -Method POST -Body $signupBody -ContentType 'application/json' -UseBasicParsing
    
    Write-Host "  Status: $($signupResponse.StatusCode) - SUCCESS!`n" -ForegroundColor Green
} catch {
    Write-Host "  FAILED: $($_.Exception.Message)`n" -ForegroundColor Red
}

# Test 2: Login
Write-Host "[TEST 2] User Login..." -ForegroundColor Yellow
try {
    $loginBody = @{
        email = "powershell@test.com"
        password = "testpass123"
    } | ConvertTo-Json

    $loginResponse = Invoke-WebRequest -Uri "$BASE_URL/api/auth/login/" -Method POST -Body $loginBody -ContentType 'application/json' -UseBasicParsing
    $tokenData = $loginResponse.Content | ConvertFrom-Json
    $accessToken = $tokenData.access
    
    Write-Host "  Status: $($loginResponse.StatusCode) - SUCCESS!" -ForegroundColor Green
    Write-Host "  Token: $($accessToken.Substring(0, 50))..." -ForegroundColor Gray
    Write-Host "  User: $($tokenData.user.name)`n" -ForegroundColor Gray
} catch {
    Write-Host "  FAILED: $($_.Exception.Message)`n" -ForegroundColor Red
    $accessToken = $null
}

# Test 3: Get Profile (if we have a token)
if ($accessToken) {
    Write-Host "[TEST 3] Get User Profile..." -ForegroundColor Yellow
    try {
        $profileResponse = Invoke-WebRequest -Uri "$BASE_URL/api/auth/profile/" `
            -Method GET `
            -Headers @{Authorization="Bearer $accessToken"} `
            -UseBasicParsing
        
        Write-Host "  Status: $($profileResponse.StatusCode) - SUCCESS!" -ForegroundColor Green
        $profileData = $profileResponse.Content | ConvertFrom-Json
        Write-Host "  Email: $($profileData.email)" -ForegroundColor Gray
        Write-Host "  Name: $($profileData.name)`n" -ForegroundColor Gray
    } catch {
        Write-Host "  FAILED: $($_.Exception.Message)`n" -ForegroundColor Red
    }
} else {
    Write-Host "[TEST 3] Skipped (no access token)`n" -ForegroundColor Gray
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ALL TESTS COMPLETED!" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

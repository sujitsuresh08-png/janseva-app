Write-Host "Starting Mobile App..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Installing AsyncStorage..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\project"
npm install @react-native-async-storage/async-storage

Write-Host ""
Write-Host "Step 2: Starting Mobile App..." -ForegroundColor Yellow
$env:EXPO_NO_TELEMETRY = "1"
npm run dev

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

$ErrorActionPreference = "Stop"

$AppDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ServerScript = Join-Path $AppDir "cot_refresh_server.py"
$Url = "http://127.0.0.1:8765/index.html"
$ApiUrl = "http://127.0.0.1:8765/api/data"
$LogDir = Join-Path $AppDir "tmp"
$OutLog = Join-Path $LogDir "cot_terminal_server.out.log"
$ErrLog = Join-Path $LogDir "cot_terminal_server.err.log"
$Python = "C:\Users\patri\miniconda3\python.exe"

New-Item -ItemType Directory -Force -Path $LogDir | Out-Null

if (-not (Test-Path $Python)) {
  $Python = (Get-Command python.exe -ErrorAction Stop).Source
}

$PortOpen = Get-NetTCPConnection -LocalPort 8765 -ErrorAction SilentlyContinue

if (-not $PortOpen) {
  Start-Process `
    -FilePath $Python `
    -ArgumentList "-u `"$ServerScript`"" `
    -WorkingDirectory $AppDir `
    -WindowStyle Hidden `
    -RedirectStandardOutput $OutLog `
    -RedirectStandardError $ErrLog
}

$Ready = $false
for ($i = 0; $i -lt 20; $i++) {
  try {
    $Response = Invoke-WebRequest -Uri $ApiUrl -UseBasicParsing -TimeoutSec 2
    if ($Response.StatusCode -eq 200) {
      $Ready = $true
      break
    }
  } catch {
    Start-Sleep -Milliseconds 500
  }
}

if ($Ready) {
  Start-Process $Url
} else {
  $Message = "COT Terminal server did not start. Check logs:`n$OutLog`n$ErrLog"
  Add-Type -AssemblyName System.Windows.Forms
  [System.Windows.Forms.MessageBox]::Show($Message, "COT Terminal", "OK", "Error") | Out-Null
}

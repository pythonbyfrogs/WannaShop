# WannaShop Installer - Windows

$ErrorActionPreference = "Stop"

# Configuration
$InstallDir = Join-Path $env:LOCALAPPDATA "WannaShop"
$BinDir = Join-Path $env:LOCALAPPDATA "Programs\WannaShop\bin"

# Find project root (two levels above installer/windows)
$ProjectRoot = Split-Path `
    (Split-Path $PSScriptRoot -Parent) -Parent

Write-Host "========================="
Write-Host "   WannaShop Installer"
Write-Host "========================="

# Check Python
if (Get-Command py -ErrorAction SilentlyContinue) {
    $PythonCommand = "py"
    $PythonArgs = @("-3")
}
elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $PythonCommand = "python"
    $PythonArgs = @()
}
else {
    Write-Host "Error: Python 3 is not installed."
    exit 1
}

# Check project files
if (!(Test-Path (Join-Path $ProjectRoot "pyproject.toml"))) {
    Write-Host "Error: pyproject.toml not found."
    exit 1
}

# Create directories
New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null
New-Item -ItemType Directory -Force -Path $BinDir | Out-Null

# Copy project files, preserving existing user data
Write-Host "Copying WannaShop files..."

$RobocopyArgs = @(
    $ProjectRoot,
    $InstallDir,
    "/E",
    "/XD",
    (Join-Path $ProjectRoot ".git"),
    (Join-Path $ProjectRoot ".venv"),
    (Join-Path $ProjectRoot "installer"),
    (Join-Path $ProjectRoot "Data"),
    (Join-Path $ProjectRoot "Config")
)

& robocopy @RobocopyArgs

if ($LASTEXITCODE -ge 8) {
    throw "Failed to copy project files."
}

# Copy default Data and Config on first installation
foreach ($Folder in @("Data", "Config")) {
    $Source = Join-Path $ProjectRoot $Folder
    $Destination = Join-Path $InstallDir $Folder

    if (!(Test-Path $Destination) -and (Test-Path $Source)) {
        Copy-Item $Source -Destination $Destination -Recurse
    }
}

# Create virtual environment
Write-Host "Creating virtual environment..."

$VenvDir = Join-Path $InstallDir ".venv"

if (!(Test-Path $VenvDir)) {
    & $PythonCommand @PythonArgs -m venv $VenvDir

    if ($LASTEXITCODE -ne 0) {
        throw "Failed to create virtual environment."
    }
}

# Install project and dependencies
Write-Host "Installing dependencies..."

$VenvPython = Join-Path $VenvDir "Scripts\python.exe"

& $VenvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) {
    throw "Failed to update pip."
}

& $VenvPython -m pip install $InstallDir
if ($LASTEXITCODE -ne 0) {
    throw "Failed to install WannaShop."
}

# Create terminal launcher
Write-Host "Creating terminal command..."

$Launcher = Join-Path $BinDir "wannashop.cmd"

@"
@echo off
"$VenvDir\Scripts\wannashop.exe" %*
"@ | Set-Content -Path $Launcher -Encoding ASCII

# Add command directory to user PATH
$UserPath = [Environment]::GetEnvironmentVariable("Path", "User")

$PathEntries = @()
if ($UserPath) {
    $PathEntries = $UserPath -split ";"
}

if ($BinDir -notin $PathEntries) {
    $NewPath = (@($PathEntries) + $BinDir) -join ";"
    [Environment]::SetEnvironmentVariable("Path", $NewPath, "User")
}

# Update current session PATH
if ($env:Path -notlike "*$BinDir*") {
    $env:Path += ";$BinDir"
}

Write-Host "========================="
Write-Host " WannaShop installed!"
Write-Host "========================="

Write-Host "Installation: $InstallDir"
Write-Host "Run with: wannashop"

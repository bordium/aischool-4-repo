# Git Installation Script for Windows

Write-Host "Starting Git installation for Windows..."

# Check if running with Administrator privileges
$currentPrincipal = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
$isAdmin = $currentPrincipal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "Error: This script must be run as Administrator!" -ForegroundColor Red
    exit 1
}

# Check if Chocolatey is installed
$chocoInstalled = $null -ne (Get-Command choco -ErrorAction SilentlyContinue)

if ($chocoInstalled) {
    Write-Host "Installing Git using Chocolatey..."
    choco install git -y
    
} else {
    # Check if winget is available
    $wingetInstalled = $null -ne (Get-Command winget -ErrorAction SilentlyContinue)
    
    if ($wingetInstalled) {
        Write-Host "Installing Git using winget..."
        winget install --id Git.Git -e --source winget --silent
        
    } else {
        Write-Host "Error: Neither Chocolatey nor winget found. Please install one of them first." -ForegroundColor Red
        exit 1
    }
}

# Refresh environment variables
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

# Verify Git installation
if (Get-Command git -ErrorAction SilentlyContinue) {
    Write-Host "Git has been successfully installed!" -ForegroundColor Green
    Write-Host "Git version: $(git --version)"
} else {
    Write-Host "Error: Git installation failed. You may need to restart your terminal." -ForegroundColor Red
    exit 1
}

Write-Host "Git installation complete!"
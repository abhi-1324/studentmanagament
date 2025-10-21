param(
    [string]$RepoUrl = "https://github.com/abhi-1324/studentmanagament.git",
    [string]$Branch = "main"
)

# Determine script folder
$path = Split-Path -Path $MyInvocation.MyCommand.Definition -Parent
Write-Host "Running from: $path"
Write-Host "Using repository URL: $RepoUrl"

Write-Host "Initializing git (if needed)..."
git -C "$path" init

Write-Host "Staging files..."
git -C "$path" add .

# Create an initial commit if one doesn't exist
try {
    git -C "$path" rev-parse --verify HEAD > $null 2>&1
    $hasHead = $true
} catch {
    $hasHead = $false
}

if (-not $hasHead) {
    Write-Host "Creating initial commit..."
    git -C "$path" commit -m "Initial commit - Student Management System scaffold"
} else {
    Write-Host "Repository already has commits — committing any new changes (if present)..."
    $commitOutput = git -C "$path" commit -am "Update project" 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "No changes to commit."
    } else {
        Write-Host $commitOutput
    }
}

Write-Host "Setting branch to '$Branch'"
git -C "$path" branch -M $Branch

Write-Host "Configuring remote origin to: $RepoUrl"
try { git -C "$path" remote remove origin 2>$null } catch { }
git -C "$path" remote add origin $RepoUrl

Write-Host "Pushing to origin/$Branch (you may be prompted to authenticate)..."
$push = git -C "$path" push -u origin $Branch 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "Push failed with output:" -ForegroundColor Red
    Write-Host $push
    Write-Host "If authentication failed, use a Personal Access Token (PAT) when prompted as your password."
    Write-Host "If the remote has existing commits and the push is rejected, run:"
    Write-Host ('  git -C "' + $path + '" pull --rebase origin ' + $Branch)
    Write-Host "then resolve conflicts and run this script again."
} else {
    Write-Host "Push succeeded." -ForegroundColor Green
}

Write-Host "Done. Check your GitHub repository to confirm files are visible."
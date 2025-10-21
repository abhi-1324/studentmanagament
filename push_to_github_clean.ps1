param(
    [string]$RepoUrl = "https://github.com/abhi-1324/studentmanagament.git",
    [string]$Branch = "main"
)

$path = Split-Path -Path $MyInvocation.MyCommand.Definition -Parent
Write-Host "Running from: $path"
Write-Host "Remote: $RepoUrl"

# Initialize repo if needed
git -C "$path" init

# Stage all files
git -C "$path" add .

# Try to detect if repository has any commits
git -C "$path" rev-parse --verify HEAD > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "No HEAD found — creating initial commit..."
    git -C "$path" commit -m "Initial commit - Student Management System scaffold" 2>&1
} else {
    Write-Host "Repository has commits — committing changes if any..."
    $commitOut = git -C "$path" commit -am "Update project" 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "No changes to commit."
    } else {
        Write-Host $commitOut
    }
}

# Ensure branch
git -C "$path" branch -M $Branch

# Configure remote
try { git -C "$path" remote remove origin 2>$null } catch { }
git -C "$path" remote add origin $RepoUrl

# Push
Write-Host "Pushing to origin/$Branch (you may be prompted to authenticate)..."
$pushOut = git -C "$path" push -u origin $Branch 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "Push failed with output:" -ForegroundColor Red
    Write-Host $pushOut
    Write-Host "If authentication failed, use a Personal Access Token (PAT) when prompted as your password."
} else {
    Write-Host "Push succeeded." -ForegroundColor Green
}

Write-Host "Done."

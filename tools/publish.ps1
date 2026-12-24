param(
  [string]$Message = "chore: publish project updates"
)
$ErrorActionPreference = "Stop"
$Repo = "https://github.com/Abdomen17829/human-crafted-web-design.git"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  throw "Git is required. Install Git for Windows first."
}
if (-not (Test-Path ".git")) {
  git init
  git branch -M main
}
$remote = git remote get-url origin 2>$null
if (-not $remote) {
  git remote add origin $Repo
}
git add .
git diff --cached --quiet
if ($LASTEXITCODE -eq 0) {
  Write-Host "No changes to publish."
  exit 0
}
git commit -m $Message
git push -u origin main

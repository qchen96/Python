# make_conflict.ps1 - creates the practice repository "conflict-practice" with a merge conflict waiting for you.
# Usage (Windows PowerShell):   powershell -ExecutionPolicy Bypass -File make_conflict.ps1
# Then:  cd conflict-practice   and   git merge fix-title   (Git and GitHub for Your Career, Lab 3, Part B)
$ErrorActionPreference = "Stop"
if (Test-Path conflict-practice) {
    Write-Output "conflict-practice already exists here: delete it (or run this script in another folder) and try again."
    exit 1
}
# Write files as UTF-8 without a byte-order mark and with LF line endings, like an editor would.
function Write-Text($path, $text) {
    [System.IO.File]::WriteAllText((Join-Path (Get-Location) $path), $text, (New-Object System.Text.UTF8Encoding $false))
}
New-Item -ItemType Directory conflict-practice | Out-Null
Set-Location conflict-practice
git init --quiet --initial-branch=main
git config core.autocrlf false      # keep this practice repository quiet about line endings
Write-Text README.md "# Weather App`n`nShows the weather for a city.`n"
git add README.md
git commit --quiet -m "Add README"
git switch --quiet -c fix-title
Write-Text README.md "# Weather App for New York`n`nShows the weather for a city.`n"
git commit --quiet -am "Say which city in the title"
git switch --quiet main
Write-Text README.md "# Weather Dashboard`n`nShows the weather for a city.`n"
git commit --quiet -am "Rename the app to Weather Dashboard"
Write-Output "Ready. Two branches changed the same line of README.md:"
git log --oneline --graph --all
Write-Output ""
Write-Output "Next:  cd conflict-practice   then   git merge fix-title"
Set-Location ..

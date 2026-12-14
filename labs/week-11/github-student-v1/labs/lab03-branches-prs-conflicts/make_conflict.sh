#!/usr/bin/env bash
# make_conflict.sh - creates the practice repository "conflict-practice" with a merge conflict waiting for you.
# Usage (Git Bash on Windows, Terminal on macOS, bash on Ubuntu):   bash make_conflict.sh
# Then:  cd conflict-practice   and   git merge fix-title   (Git and GitHub for Your Career, Lab 3, Part B)
set -e
if [ -e conflict-practice ]; then
  echo "conflict-practice already exists here: delete it (or run this script in another folder) and try again."
  exit 1
fi
mkdir conflict-practice
cd conflict-practice
git init --quiet --initial-branch=main
git config core.autocrlf false      # keep this practice repository quiet about line endings
printf '# Weather App\n\nShows the weather for a city.\n' > README.md
git add README.md
git commit --quiet -m "Add README"
git switch --quiet -c fix-title
printf '# Weather App for New York\n\nShows the weather for a city.\n' > README.md
git commit --quiet -am "Say which city in the title"
git switch --quiet main
printf '# Weather Dashboard\n\nShows the weather for a city.\n' > README.md
git commit --quiet -am "Rename the app to Weather Dashboard"
echo "Ready. Two branches changed the same line of README.md:"
git log --oneline --graph --all
echo
echo "Next:  cd conflict-practice   then   git merge fix-title"

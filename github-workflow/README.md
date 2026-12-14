# Git and GitHub for Your Career: Student Package (Tutorial v1)

Everything you need for the six Git and GitHub labs, for computer science students who know some Python:
in a course or on your own.

**Unzip this folder in your home folder**, so that you have `C:\Users\you\github-student-v1` (Windows) or
`~/github-student-v1` (macOS, Ubuntu), and work inside it. **Not** in OneDrive, iCloud Drive or Dropbox: sync programs
and Git do not mix. The labs' commands assume this layout.

| Path | What it is |
|---|---|
| `GitHub_Tutorial_v1.pdf` | The tutorial and lab manual: read Chapters 1-3 first |
| `GitHub_Overview.pdf` | The overview lecture slides |
| `labs/lab01-setup` ... `labs/lab06-sprint-and-docs` | One folder per lab: README with the deliverable, helper scripts, examples, and the recorded output for Windows (Git Bash, PowerShell) and Ubuntu |
| `templates/` | `profile-README.md`, `project-README.md`, `python.gitignore`, `web.gitignore`, `java.gitignore`, `gitattributes`, `env.example`, `LICENSE-MIT.txt`, `pull_request_template.md`, `CHANGELOG.md`, `ISSUE_TEMPLATE/` |
| `sample-pages-site/` | A one-page portfolio site in plain HTML and CSS for GitHub Pages (Lab 5) |
| `videos/` | One short video per lab (1-4 minutes, no sound): the lab's commands as they ran in the test, step by step, and the github.com steps as screenshots |

| Lab | Chapter | You build |
|---|---|---|
| 1 | 4 | Git installed and configured; a GitHub account with two-factor authentication; HTTPS or SSH sign-in |
| 2 | 5 | `git-practice`: commits, `.gitignore`, README, push and pull |
| 3 | 7 | A branch and a pull request, a merge conflict resolved by hand, an issue closed by a commit, release v1.0 |
| 4 | 9 | A Python project (Weather Stats, in `labs/lab04-publish-a-project/starter-project/`, or your own) published with a portfolio README, a demo GIF, a licence and no secrets, data or generated files |
| 5 | 11 | Your profile README and your site at `https://your-username.github.io` |
| 6 | 13 | One agile sprint on `weather-stats` (milestone, user stories, board, pull requests), a user guide in two reviewed editions, a revert, release 1.1 and hotfix 1.1.1 |

## Install Git

| Windows 11 | macOS | Ubuntu |
|---|---|---|
| `winget install --id Git.Git -e --source winget`, then use **Git Bash** | `git --version` (installs Apple's developer tools), or `brew install git` | `sudo apt update && sudo apt install -y git` |

Then follow Lab 1 (Chapter 4 of the tutorial).

The `templates/` files whose names start without a dot are meant to be copied with a dot, for example
`cp templates/python.gitignore my-project/.gitignore` (files starting with a dot are hidden on macOS and Linux).

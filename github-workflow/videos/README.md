# Lab videos

One short video per lab of *Git and GitHub for Your Career*, Tutorial v1: 1280 x 720, H.264, no sound.

Each video is a **terminal replay of the recorded test run** in Git Bash on Windows 11 (the same run as the
`sample_output_windows.txt` files and the WHAT YOU SHOULD SEE boxes): every command is typed on screen and its
real output appears, with a caption bar naming the tutorial step. The steps a student does **on github.com** are
shown with screenshots (cyan caption bar), recorded with the same commands in a throwaway demo organization,
`git-tutorial-demo`; the signed-in account's name shows as *your-username*. Lab 1's account steps (sign-up,
two-factor authentication, SSH key) are marked **IN THE BROWSER** cards, because they show a personal account.
The test student is Alex Rivera; use your own name and user name. Commit IDs on your computer differ.

| Video | Lab | Length | Size |
|---|---|---|---|
| `lab01-setup.mp4` | Lab 1: Set up Git and your GitHub account (Chapter 4) | 1:01 | 0.8 MB |
| `lab02-first-repo.mp4` | Lab 2: Your first repository (Chapter 5) | 1:54 | 2.3 MB |
| `lab03-branches-prs-conflicts.mp4` | Lab 3: Branches, a pull request, a conflict, a release (Chapter 7) | 2:32 | 2.8 MB |
| `lab04-publish-a-project.mp4` | Lab 4: Publish a Python project (Chapter 9) | 2:22 | 2.5 MB |
| `lab05-profile-and-pages.mp4` | Lab 5: Your profile README and a portfolio site (Chapter 11) | 1:43 | 2.2 MB |
| `lab06-sprint-and-docs.mp4` | Lab 6: A sprint, a technical document, a hotfix (Chapter 13) | 5:48 | 7.8 MB |

## lab01-setup.mp4

- 0:03 Check that Git is installed
- 0:05 Tell Git who you are: your name and your GitHub no-reply e-mail
- 0:12 Defaults: branch main, merge on pull, VS Code as the editor
- 0:21 Check your configuration
- 0:24 In the browser: Create your account and turn on two-factor authentication
- 0:30 HTTPS sign-in: Git Credential Manager comes with Git for Windows
- 0:34 Or SSH: create a key pair
- 0:43 In the browser: Add your SSH public key
- 0:49 Test SSH. Here: 'Permission denied', because this test key is on no account; yours greets you
- 0:52 Check GitHub's host-key fingerprint
- 0:54 Can Git reach github.com? Read a public repository

## lab02-first-repo.mp4

- 0:03 Step 1 · Create a folder and a repository
- 0:10 Step 2 · Two files: README.md and hello.py
- 0:20 Step 3 · Stage them and commit
- 0:28 Step 4 · A .gitignore: run.log no longer shows in git status
- 0:42 Step 5 · Change a file, look at the diff, commit
- 0:54 Step 6 · Undo an unwanted change with git restore
- 1:03 On github.com: Create the repository git-practice
- 1:16 Steps 7-8 · Connect the GitHub repository and push
- 1:25 On github.com: Edit README.md on GitHub
- 1:43 Step 9 · Bring the commit made on GitHub down with git pull

## lab03-branches-prs-conflicts.mp4

- 0:03 Part A · A branch for one change, pushed to GitHub
- 0:16 On github.com: Open and merge pull request #1
- 0:47 Part A · Update main, delete the branch, look at the graph
- 1:01 Part B · Build the practice repository and merge: CONFLICT
- 1:13 Part B · Read the conflict markers
- 1:16 Part B · Resolve: edit, delete the markers, add, commit
- 1:28 Part B · Changed your mind mid-merge? git merge --abort
- 1:37 On github.com: Open issue #2
- 1:50 Part C · A commit that closes issue #2; tag v1.0 and push the tag
- 2:11 On github.com: Publish release v1.0

## lab04-publish-a-project.mp4

- 0:03 Step 1 · Copy the starter project and run it once
- 0:19 Step 2 · .gitignore first, a fake secret in .env, then git init
- 0:30 Step 2 · Ignored (!!): the secret, the data and the generated output
- 0:37 Steps 3-4 · A portfolio README and a demo GIF
- 0:49 Step 5 · A licence and line-ending rules
- 0:56 Step 6 · Check before you commit: the files, secrets, large files
- 1:09 Step 7 · Commit
- 1:17 On github.com: Create the repository weather-stats
- 1:21 Step 8 · Push and tag v1.0
- 1:34 On github.com: About box, topics and release v1.0
- 2:01 Section 9.2 · A committed secret stays in the history (in a copy, fake key)

## lab05-profile-and-pages.mp4

- 0:03 Part A · The profile README: a repository named like your user name
- 0:18 On github.com: Create the profile repository
- 0:23 Part A · Push it: it appears at the top of your profile
- 0:30 Part B · Your site, starting from the sample
- 0:38 Part B · check_site.py before you push
- 0:44 Part B · A case mistake: works on Windows, breaks on GitHub Pages
- 0:48 Part B · Commit the site
- 0:59 On github.com: Create the site repository
- 1:08 Part B · Push the site
- 1:15 Part B · Preview the site on your computer
- 1:22 On github.com: Turn on GitHub Pages; pin repositories

## lab06-sprint-and-docs.mp4

- 0:03 Part A · Issue templates: every story and bug report gets the same structure
- 0:18 On github.com: Plan Sprint 1: milestone, user stories, board
- 0:54 Part B · A branch named after issue #1; apply the change; test it
- 1:08 Part B · Commit with (#1) in the message; push the branch
- 1:16 On github.com: Pull request #3 closes issue #1
- 1:34 Part B · Update main; delete the branch
- 1:41 Part C · The user guide, edition 1.0, on its own branch
- 1:57 On github.com: Pull request #4: the guide, edition 1.0
- 2:01 Part C · After pull request #4 (Closes #2): tag the edition docs-v1.0
- 2:15 Part C · Revise on a branch; git diff --word-diff shows it word by word
- 2:34 On github.com: Review the revision: rich diff and a suggestion
- 2:56 Part C · Pull the reviewed revision
- 3:04 Part D · The guide's history: log, diff --stat, blame, an old edition
- 3:18 Part D · A published mistake, undone with git revert
- 3:36 On github.com: The guide's history on GitHub
- 3:50 Part D · One file as in edition 1.0, then back; tag docs-v1.1
- 4:06 Part E · A changelog; tag v1.1 at the end of the sprint
- 4:24 On github.com: Release 1.1, close the sprint, a bug report
- 4:38 Part E · Hotfix for bug #6: fix and test, guide and changelog, one branch
- 5:05 On github.com: Pull request #7 fixes #6
- 5:14 Part E · After pull request #7 (Fixes #6): tag v1.1.1
- 5:36 On github.com: Release 1.1.1; the board at the end

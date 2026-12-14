# Lab 2: Your First Repository

*Git and GitHub for Your Career*, Tutorial v1 · Chapter 5 · about 45 min

## Purpose

Create `git-practice`, commit, add a `.gitignore`, look at diffs, undo a change, push to GitHub, edit on GitHub and pull it back.

## Steps

Follow Chapter 5 of the tutorial (`GitHub_Tutorial_v1.pdf`): every step has its commands for Git Bash (Windows), Terminal (macOS) and Ubuntu, PowerShell where it differs, the output you should see, and a pitfalls table.
Work inside the unzipped student folder (`C:\Users\you\github-student-v1` or `~/github-student-v1`), **not** in OneDrive or iCloud.

## Files

| File | What it is |
|---|---|
| `sample_output_windows.txt` | The recorded output of this lab in Git Bash on Windows 11 (Git 2.53) |
| `sample_output_powershell.txt` | The PowerShell-specific steps, in Windows PowerShell 5.1 |
| `sample_output_ubuntu.txt` | The same lab on Ubuntu 24.04 (Git 2.43) |

Commit IDs, sizes and times differ on your computer; everything else should match. The test used a made-up student, Alex Rivera (`alexrivera-cs`): use your own name and user name.

## Video

[`../../videos/lab02-first-repo.mp4`](../../videos/lab02-first-repo.mp4) (1:54): a terminal replay of this lab's recorded test run, with a caption for every step; the github.com steps are shown with screenshots recorded in a demo organization. Chapters:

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

## Deliverable

- [ ] The URL of your public repository `git-practice`
- [ ] A screenshot of `git log --oneline` with your four commits, one made on GitHub
- [ ] A screenshot of the repository page: rendered README, no `run.log`
- [ ] Two sentences: what the staging area is for; what `git pull` does that `git push` does not

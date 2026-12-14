# Lab 6: Run a Sprint and Revise a Technical Document

*Git and GitHub for Your Career*, Tutorial v1 · Chapter 13 · about 90-120 min

## Purpose

Run one agile sprint on `weather-stats` (milestone, user stories from issue templates, a project board, a branch and a pull request per issue), write a user guide and revise it through a reviewed pull request, read its history, undo a published mistake with `git revert`, release 1.1 with a changelog, then fix a reported bug as patch release 1.1.1. On Windows, use Git Bash.

## Steps

Follow Chapter 13 of the tutorial (`GitHub_Tutorial_v1.pdf`): every step has its commands for Git Bash (Windows), Terminal (macOS) and Ubuntu, PowerShell where it differs, the output you should see, and a pitfalls table.
Work inside the unzipped student folder (`C:\Users\you\github-student-v1` or `~/github-student-v1`), **not** in OneDrive or iCloud.

## Files

| File | What it is |
|---|---|
| `sort-option.patch` | The code change of story #1 (`--sort`), made with `git diff`: `git apply` it, or type it in |
| `city-case-fix.patch` | The hotfix of bug #6 (city names in any case), with its test |
| `user-guide-v1.md` | Edition 1.0 of the user guide: copy it to `docs/USER_GUIDE.md` |
| `user-guide-v2.md` | Edition 1.1: the revision you review in a pull request |
| `changelog-example.md` | What `CHANGELOG.md` looks like after release 1.1.1 |
| `sample_output_windows.txt` | The recorded output of this lab in Git Bash on Windows 11 (Git 2.53) |
| `sample_output_ubuntu.txt` | The same lab on Ubuntu 24.04 (Git 2.43) |

Commit IDs, sizes and times differ on your computer; everything else should match. The test used a made-up student, Alex Rivera (`alexrivera-cs`): use your own name and user name.

## Video

[`../../videos/lab06-sprint-and-docs.mp4`](../../videos/lab06-sprint-and-docs.mp4) (5:48): a terminal replay of this lab's recorded test run, with a caption for every step; the github.com steps are shown with screenshots recorded in a demo organization. Chapters:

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

## Deliverable

- [ ] The URL of milestone *Sprint 1* (closed, 2 of 2) and a screenshot of the board with both issues in *Done*
- [ ] The URLs of the pull request that closed #1 and of the revision pull request with the committed suggestion
- [ ] Screenshots of `git diff --word-diff`, `git blame` and `git log --oneline -3` after the revert
- [ ] The URLs of releases 1.1 and 1.1.1, and of `CHANGELOG.md`
- [ ] Three sentences: when `git revert` and when `git reset`, and why tags suit document editions

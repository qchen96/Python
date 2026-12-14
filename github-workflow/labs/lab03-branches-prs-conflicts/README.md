# Lab 3: Branches, a Pull Request, a Merge Conflict and a Release

*Git and GitHub for Your Career*, Tutorial v1 · Chapter 7 · about 60 min

## Purpose

Merge a branch through a pull request, resolve a merge conflict by hand, close an issue from a commit, and publish release v1.0.

## Steps

Follow Chapter 7 of the tutorial (`GitHub_Tutorial_v1.pdf`): every step has its commands for Git Bash (Windows), Terminal (macOS) and Ubuntu, PowerShell where it differs, the output you should see, and a pitfalls table.
Work inside the unzipped student folder (`C:\Users\you\github-student-v1` or `~/github-student-v1`), **not** in OneDrive or iCloud.

## Files

| File | What it is |
|---|---|
| `make_conflict.sh` | Git Bash, macOS, Ubuntu: in `~/github-student-v1` run `bash labs/lab03-branches-prs-conflicts/make_conflict.sh` |
| `make_conflict.ps1` | PowerShell: `powershell -ExecutionPolicy Bypass -File labs\lab03-branches-prs-conflicts\make_conflict.ps1` |
| `sample_output_windows.txt` | The recorded output of this lab in Git Bash on Windows 11 (Git 2.53) |
| `sample_output_powershell.txt` | The PowerShell-specific steps, in Windows PowerShell 5.1 |
| `sample_output_ubuntu.txt` | The same lab on Ubuntu 24.04 (Git 2.43) |

Commit IDs, sizes and times differ on your computer; everything else should match. The test used a made-up student, Alex Rivera (`alexrivera-cs`): use your own name and user name.

## Video

[`../../videos/lab03-branches-prs-conflicts.mp4`](../../videos/lab03-branches-prs-conflicts.mp4) (2:32): a terminal replay of this lab's recorded test run, with a caption for every step; the github.com steps are shown with screenshots recorded in a demo organization. Chapters:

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

## Deliverable

- [ ] The URL of the merged pull request #1
- [ ] A screenshot of `git log --oneline --graph` in `conflict-practice` after resolving, and the final README.md
- [ ] The URL of the closed issue #2
- [ ] The URL of release v1.0
- [ ] Three sentences: what the conflict markers mean and how you decided what to keep

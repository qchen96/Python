# Lab 1: Set Up Git and Your GitHub Account

*Git and GitHub for Your Career*, Tutorial v1 · Chapter 4 · about 45 min

## Purpose

Install Git, configure your name, e-mail and defaults, create a professional GitHub account with two-factor authentication, and make sure Git can sign in (HTTPS with Git Credential Manager, the GitHub CLI, or an SSH key).

## Steps

Follow Chapter 4 of the tutorial (`GitHub_Tutorial_v1.pdf`): every step has its commands for Git Bash (Windows), Terminal (macOS) and Ubuntu, PowerShell where it differs, the output you should see, and a pitfalls table.
Work inside the unzipped student folder (`C:\Users\you\github-student-v1` or `~/github-student-v1`), **not** in OneDrive or iCloud.

## Files

| File | What it is |
|---|---|
| `sample_output_windows.txt` | The recorded output of this lab in Git Bash on Windows 11 (Git 2.53) |
| `sample_output_ubuntu.txt` | The same lab on Ubuntu 24.04 (Git 2.43) |

Commit IDs, sizes and times differ on your computer; everything else should match. The test used a made-up student, Alex Rivera (`alexrivera-cs`): use your own name and user name.

## Video

[`../../videos/lab01-setup.mp4`](../../videos/lab01-setup.mp4) (1:01): a terminal replay of this lab's recorded test run, with a caption for every step; the account steps on github.com appear as marked IN THE BROWSER cards. Chapters:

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

## Deliverable

- [ ] A screenshot of `git --version` and `git config --global --list` (your name and a GitHub e-mail)
- [ ] Your GitHub profile URL with real name, photo or avatar, and bio
- [ ] A screenshot showing two-factor authentication enabled
- [ ] `credential.helper` = `manager` (or `gh auth status`), or `ssh -T git@github.com` greeting you
- [ ] One sentence: which sign-in method you chose and why

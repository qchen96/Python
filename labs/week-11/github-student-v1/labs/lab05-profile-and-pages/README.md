# Lab 5: Your Profile README and a Portfolio Site

*Git and GitHub for Your Career*, Tutorial v1 · Chapter 11 · about 60-90 min

## Purpose

Create your profile README repository, turn `sample-pages-site/` into your own site at `https://your-username.github.io`, check it, publish it with GitHub Pages, and pin your best repositories.

## Steps

Follow Chapter 11 of the tutorial (`GitHub_Tutorial_v1.pdf`): every step has its commands for Git Bash (Windows), Terminal (macOS) and Ubuntu, PowerShell where it differs, the output you should see, and a pitfalls table.
Work inside the unzipped student folder (`C:\Users\you\github-student-v1` or `~/github-student-v1`), **not** in OneDrive or iCloud.

## Files

| File | What it is |
|---|---|
| `check_site.py` | Checks a static site before you push: broken links and images, upper/lower-case mismatches, missing alt text, big images, sample text left over. In your site folder: `python ../labs/lab05-profile-and-pages/check_site.py` |
| `sample_output_windows.txt` | The recorded output of this lab in Git Bash on Windows 11 (Git 2.53) |
| `sample_output_ubuntu.txt` | The same lab on Ubuntu 24.04 (Git 2.43) |

Commit IDs, sizes and times differ on your computer; everything else should match. The test used a made-up student, Alex Rivera (`alexrivera-cs`): use your own name and user name.

## Video

[`../../videos/lab05-profile-and-pages.mp4`](../../videos/lab05-profile-and-pages.mp4) (1:43): a terminal replay of this lab's recorded test run, with a caption for every step; the github.com steps are shown with screenshots recorded in a demo organization. Chapters:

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

## Deliverable

- [ ] Your profile URL: profile README, photo, bio, pinned repositories
- [ ] Your site URL, personalized (no sample text)
- [ ] The output of `check_site.py` on your final site (no errors, no sample-text warnings)
- [ ] A screenshot of your site in a phone-sized view
- [ ] Your résumé header with both links

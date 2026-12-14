# Lab 4: Publish a Python Project

*Git and GitHub for Your Career*, Tutorial v1 · Chapter 9 · about 60-90 min

## Purpose

Publish Weather Stats, the small standard-library Python project in `starter-project/`, with a `.gitignore` that keeps the secret (`.env`), the data (`data/`) and the generated output (`output/`) out, a portfolio README, a demo GIF, a licence and a v1.0 release. You can publish a Python project of your own the same way; if it was coursework, check the course policy before making it public.

## Steps

Follow Chapter 9 of the tutorial (`GitHub_Tutorial_v1.pdf`): every step has its commands for Git Bash (Windows), Terminal (macOS) and Ubuntu, PowerShell where it differs, the output you should see, and a pitfalls table.
Work inside the unzipped student folder (`C:\Users\you\github-student-v1` or `~/github-student-v1`), **not** in OneDrive or iCloud.

## Files

| File | What it is |
|---|---|
| `starter-project/` | Weather Stats: `get_data.py` (creates `data/`), `weather_stats.py` (writes `output/`), `test_weather_stats.py`, `requirements.txt` (empty: standard library only) |
| `example-README.md` | A filled-in portfolio README for Weather Stats, made from `templates/project-README.md` |
| `example-demo.gif` | The demo GIF made in the test run with ffmpeg (48 KB) |
| `sample_output_windows.txt` | The recorded output of this lab in Git Bash on Windows 11 (Git 2.53) |
| `sample_output_ubuntu.txt` | The same lab on Ubuntu 24.04 (Git 2.43) |

Commit IDs, sizes and times differ on your computer; everything else should match. The test used a made-up student, Alex Rivera (`alexrivera-cs`): use your own name and user name.

## Video

[`../../videos/lab04-publish-a-project.mp4`](../../videos/lab04-publish-a-project.mp4) (2:22): a terminal replay of this lab's recorded test run, with a caption for every step; the github.com steps are shown with screenshots recorded in a demo organization. Chapters:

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

## Deliverable

- [ ] The repository URL (`weather-stats`, or your own project)
- [ ] A screenshot of the repository page: README with GIF or screenshot, results, credits; About box with topics
- [ ] Screenshots of `git status --short --ignored` and of the `git grep` secret check
- [ ] The URL of the v1.0 release
- [ ] A paragraph: what you changed yourself, and how the README credits the starter code and the data

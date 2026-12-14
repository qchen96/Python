# Unit 6: Reusing What Was Learned

CS612 · *Hands-on Machine Learning*, Tutorial v13 · about one week of work

| | |
|---|---|
| Reading | Chapter 13; Section 14.3 of `CS612_MachineLearning_Tutorial_v13.pdf` |
| Labs and projects | lab13-transfer-learning, projectC-movie-night |
| Time | 3–4 h + 215 MB download |

## Deliverables

1. Lab 13: both outputs; accuracies for 50, 200, 1,000 images per class
2. Project C: output with your own ratings; RMSE without regularisation

Collect them in one document for the unit and submit it on the course site.

## In this folder

- `CS612_ML13_U6_Reusing_What_Was_Learned.pdf`: the unit's slides
- `labs/lab13-transfer-learning.zip`: unzip it; its README has the commands for all three platforms
- `labs/projectC-movie-night.zip`: unzip it; its README has the commands for all three platforms
- `videos/CS612_ML13_lab13-transfer-learning.mp4`: the lab running, with narration and captions (`.srt`)
- `videos/CS612_ML13_projectC-movie-night.mp4`: the lab running, with narration and captions (`.srt`)

## Commands for this unit

| Item | Windows 11 | macOS | Ubuntu 26 VM |
|---|---|---|---|
| Lab 13 download | `start early (170 MB)` | `start early; 48 s on MPS afterwards` | `start early; slow server` |
| Project C | `python movie_night.py` | `same` | `same` |

## Setting up (once, before Unit 1)

| | Windows 11 (PowerShell) | macOS (Terminal, Apple Silicon) | Ubuntu 26.04 VM in VirtualBox (bash) |
|---|---|---|---|
| Python | `winget install Python.Python.3.14` or python.org | python.org `.pkg` or `brew install python@3.14` (or the offline bundle) | `sudo apt install python3-venv python3-full curl` (or the offline bundle) |
| Environment | `py -m venv $HOME\ml-projects\ml-env` | `python3.14 -m venv ~/ml-projects/ml-env` (not `python3`) | `python3 -m venv ~/ml-projects/ml-env` |
| Activate | `& $HOME\ml-projects\ml-env\Scripts\Activate.ps1` | `source ~/ml-projects/ml-env/bin/activate` | `source ~/ml-projects/ml-env/bin/activate` |
| Each lab | unzip, `cd` into it, `pip install -r requirements.txt` | same | same |
| Variables | `$env:EPOCHS=1; python ...` | `EPOCHS=1 python ...` | `EPOCHS=1 python ...` |
| Web calls | `curl.exe` | `curl` | `curl` (forward ports 8000/8888 to use the host browser) |

Full details and pitfalls: the tutorial chapter *Running the Labs on Windows 11, macOS or Ubuntu 26*.


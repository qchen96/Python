# Unit 8: Containers (Optional)

CS612 · *Hands-on Machine Learning*, Tutorial v13 · about one week of work

| | |
|---|---|
| Reading | Chapter 16 of `CS612_MachineLearning_Tutorial_v13.pdf` |
| Labs and projects | lab16-container |
| Time | 2–3 h |

## Deliverables

1. Lab 16: verify_container.py inside the container; persistence_check.txt on the host; three answers

Collect them in one document for the unit and submit it on the course site.

## In this folder

- `CS612_ML13_U8_Containers.pdf`: the unit's slides
- `labs/lab16-container.zip`: unzip it; its README has the commands for all three platforms
- `videos/CS612_ML13_lab16-container.mp4`: the lab running, with narration and captions (`.srt`)

## Commands for this unit

| Item | Windows 11 | macOS | Ubuntu 26 VM |
|---|---|---|---|
| Docker | `Docker Desktop (WSL 2)` | `Docker Desktop (Apple Silicon)` | `sudo apt install docker.io docker-compose-v2` |
| Run | `docker compose up -d` | `same` | `same` |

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


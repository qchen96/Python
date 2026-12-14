# Unit 1: Get Set Up

CS612 · *Hands-on Machine Learning*, Tutorial v13 · about one week of work

| | |
|---|---|
| Reading | Platforms chapter; Chapters 1–5 of `CS612_MachineLearning_Tutorial_v13.pdf` |
| Labs and projects | lab05-verify-environment |
| Time | Install 30–60 min; Lab 5: 5 min |

## Deliverables

1. Lab 5: verify_env.py ending with ALL CHECKS PASSED
2. Lab 5: screenshot of verify_env.ipynb with the kernel name and the chart

Collect them in one document for the unit and submit it on the course site.

## In this folder

- `CS612_ML13_U1_Get_Set_Up.pdf`: the unit's slides
- `labs/lab05-verify-environment.zip`: unzip it; its README has the commands for all three platforms
- `videos/CS612_ML13_lab05-verify-environment.mp4`: the lab running, with narration and captions (`.srt`)

## Commands for this unit

| Step | Windows 11 | macOS | Ubuntu 26 VM |
|---|---|---|---|
| Create env | `py -m venv $HOME\ml-projects\ml-env` | `python3.14 -m venv ~/ml-projects/ml-env` | `python3 -m venv ~/ml-projects/ml-env` |
| Activate | `& ...\ml-env\Scripts\Activate.ps1` | `source ~/ml-projects/ml-env/bin/activate` | `source ~/ml-projects/ml-env/bin/activate` |
| Install | `pip install -r requirements.txt` | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Verify | `python verify_env.py` | `python verify_env.py (device: mps)` | `python verify_env.py` |
| JupyterLab | `jupyter lab` | `jupyter lab` | `jupyter lab --ip=0.0.0.0 + port forward 8888` |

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


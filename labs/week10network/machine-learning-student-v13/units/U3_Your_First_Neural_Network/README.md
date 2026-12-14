# Unit 3: Your First Neural Network

CS612 · *Hands-on Machine Learning*, Tutorial v13 · about one week of work

| | |
|---|---|
| Reading | Chapters 8 and 10 of `CS612_MachineLearning_Tutorial_v13.pdf` |
| Labs and projects | lab08-mnist-mlp, lab10-hyperparameters |
| Time | 3–4 h incl. 30 min training |

## Deliverables

1. Lab 8: first run, resumed run, one Try-this, the 96%→98% paragraph
2. Lab 10: three plots, summary table, your learning rate choice

Collect them in one document for the unit and submit it on the course site.

## In this folder

- `CS612_ML13_U3_Your_First_Neural_Network.pdf`: the unit's slides
- `labs/lab08-mnist-mlp.zip`: unzip it; its README has the commands for all three platforms
- `labs/lab10-hyperparameters.zip`: unzip it; its README has the commands for all three platforms
- `videos/CS612_ML13_lab08-mnist-mlp.mp4`: the lab running, with narration and captions (`.srt`)
- `videos/CS612_ML13_lab10-hyperparameters.mp4`: the lab running, with narration and captions (`.srt`)

## Commands for this unit

| Lab | Windows 11 | macOS | Ubuntu 26 VM |
|---|---|---|---|
| 8 MNIST MLP | `not inside a OneDrive folder` | `runs on MPS` | `5–10 min` |
| 10 Quick run | `$env:EPOCHS=1; python hyperparams.py` | `EPOCHS=1 python hyperparams.py` | `EPOCHS=1 python hyperparams.py` |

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


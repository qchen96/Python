# Unit 2: Seeing Machine Learning

CS612 · *Hands-on Machine Learning*, Tutorial v13 · about one week of work

| | |
|---|---|
| Reading | Chapters 6–7 of `CS612_MachineLearning_Tutorial_v13.pdf` |
| Labs and projects | lab06-weka, lab07-neurons-and-training |
| Time | 3–4 h |

## Deliverables

1. Lab 6: Explorer screenshots (6.1, 6.3, 6.5), one results table, the k-means paragraph
2. Lab 7: the plot with GELU; training_loop output with one change, two sentences

Collect them in one document for the unit and submit it on the course site.

## In this folder

- `CS612_ML13_U2_Seeing_Machine_Learning.pdf`: the unit's slides
- `labs/lab06-weka.zip`: unzip it; its README has the commands for all three platforms
- `labs/lab07-neurons-and-training.zip`: unzip it; its README has the commands for all three platforms
- `videos/CS612_ML13_lab06-weka.mp4`: the lab running, with narration and captions (`.srt`)
- `videos/CS612_ML13_lab07-neurons-and-training.mp4`: the lab running, with narration and captions (`.srt`)

## Commands for this unit

| Lab | Windows 11 | macOS | Ubuntu 26 VM |
|---|---|---|---|
| 6 Weka | `Weka Windows installer; weka_check.ps1` | `Weka macOS build; bash weka_check.sh` | `Section 6.9.1; bash weka_check.sh` |
| 7 Neurons | `python activations.py / training_loop.py` | `same` | `same` |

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


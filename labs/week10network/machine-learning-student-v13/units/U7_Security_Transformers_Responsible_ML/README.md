# Unit 7: Security Analytics, Transformers and Responsible ML

CS612 · *Hands-on Machine Learning*, Tutorial v13 · about one week of work

| | |
|---|---|
| Reading | Sections 14.4–14.5; Chapter 15 of `CS612_MachineLearning_Tutorial_v13.pdf` |
| Labs and projects | projectD-log-detective, projectE-tiny-gpt |
| Time | 4–5 h incl. 10–25 min training |

## Deliverables

1. Project D: output on the generated log and on a real log
2. Project E: training output, three temperatures, one experiment
3. One Make-it-yours extension of any project

Collect them in one document for the unit and submit it on the course site.

## In this folder

- `CS612_ML13_U7_Security_Transformers_Responsible_ML.pdf`: the unit's slides
- `labs/projectD-log-detective.zip`: unzip it; its README has the commands for all three platforms
- `labs/projectE-tiny-gpt.zip`: unzip it; its README has the commands for all three platforms
- `videos/CS612_ML13_projectD-log-detective.mp4`: the lab running, with narration and captions (`.srt`)
- `videos/CS612_ML13_projectE-tiny-gpt.mp4`: the lab running, with narration and captions (`.srt`)

## Commands for this unit

| Item | Windows 11 | macOS | Ubuntu 26 VM |
|---|---|---|---|
| Real log (D) | `scp user@server:/var/log/nginx/access.log .` | `same` | `same` |
| Quick GPT (E) | `$env:STEPS=500; python tiny_gpt.py` | `STEPS=500 python tiny_gpt.py` | `STEPS=500 python tiny_gpt.py` |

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


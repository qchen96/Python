# Unit 5: Models on the Web

CS612 · *Hands-on Machine Learning*, Tutorial v13 · about one week of work

| | |
|---|---|
| Reading | Chapters 11–12; Section 14.1 of `CS612_MachineLearning_Tutorial_v13.pdf` |
| Labs and projects | lab11-save-load-serve, lab12-mnist-cnn, projectA-digit-sketchpad |
| Time | 4–5 h |

## Deliverables

1. Lab 11: outputs, /docs screenshot, your photographed digit
2. Lab 12: output, filters, mistakes, Try this 1
3. Project A: test_app.py output, three drawings and one failure, one extension

Collect them in one document for the unit and submit it on the course site.

## In this folder

- `CS612_ML13_U5_Models_on_the_Web.pdf`: the unit's slides
- `labs/lab11-save-load-serve.zip`: unzip it; its README has the commands for all three platforms
- `labs/lab12-mnist-cnn.zip`: unzip it; its README has the commands for all three platforms
- `labs/projectA-digit-sketchpad.zip`: unzip it; its README has the commands for all three platforms
- `videos/CS612_ML13_lab11-save-load-serve.mp4`: the lab running, with narration and captions (`.srt`)
- `videos/CS612_ML13_lab12-mnist-cnn.mp4`: the lab running, with narration and captions (`.srt`)
- `videos/CS612_ML13_projectA-digit-sketchpad.mp4`: the lab running, with narration and captions (`.srt`)

## Commands for this unit

| Item | Windows 11 | macOS | Ubuntu 26 VM |
|---|---|---|---|
| Start server | `uvicorn predict_api:app --port 8000` | `same` | `add --host 0.0.0.0 + forward 8000` |
| Call it | `curl.exe -F "file=@..." (curl is an alias!)` | `curl -F "file=@..."` | `curl -F "file=@..."` |
| Sketchpad | `browser at 127.0.0.1:8000` | `same` | `Firefox in the VM or forwarded port` |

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


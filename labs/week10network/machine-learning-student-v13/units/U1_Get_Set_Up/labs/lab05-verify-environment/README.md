# Lab 5: Verify Your ML Environment

CS612 Internet Computing · *Hands-on Machine Learning*, Tutorial v13 · Chapter 5 (Section 5.5)

## What it does

Checks every library of the tutorial and its version, the compute device, a tensor operation, a pandas table and a Matplotlib plot, and whether MNIST is downloaded. Ends with ALL CHECKS PASSED or tells you exactly what to install.

## Setup on your platform

Unzip this folder somewhere outside OneDrive or iCloud (for example `~/ml-projects`), then:

| | Windows 11 (PowerShell) | macOS (Terminal, Apple Silicon) | Ubuntu 26.04 VM (bash) |
|---|---|---|---|
| Create the environment (once) | `py -m venv $HOME\ml-projects\ml-env` | `python3.14 -m venv ~/ml-projects/ml-env` | `python3 -m venv ~/ml-projects/ml-env` |
| Activate it | `& $HOME\ml-projects\ml-env\Scripts\Activate.ps1` | `source ~/ml-projects/ml-env/bin/activate` | `source ~/ml-projects/ml-env/bin/activate` |
| Install | `pip install -r requirements.txt` | `pip install -r requirements.txt` | `pip install -r requirements.txt` |

## Run it

macOS and Ubuntu (bash or zsh):

```bash
python verify_env.py
```

Windows 11 (PowerShell):

```powershell
python verify_env.py
```

Time: under a minute.

Data folders: the scripts use `~/machine-learning-bundle/data` (and `.../projects/deep-learning` for models) if `~/machine-learning-bundle` exists, as in the tutorial; otherwise `data/` and `models/` next to the script. The environment variables `ML_DATA` and `ML_MODELS` override both.

Platform pitfalls: on Windows use `curl.exe` (not `curl`) and `$env:NAME=value` for variables; if `Activate.ps1` is blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once. On macOS, create the environment with `python3.14` (plain `python3` may be conda's or Xcode's); PyTorch needs Apple Silicon; if a download fails with CERTIFICATE_VERIFY_FAILED, run `export SSL_CERT_FILE="$(python -m certifi)"` in ml-env (the offline bundle sets this up; *Install Certificates.command* needs an admin account); start web servers with `--host 127.0.0.1` on a Mac. In the Ubuntu VM, forward ports 8888/8000 in VirtualBox to use the host's browser, and `sudo apt install -y curl` (not installed on a fresh Ubuntu 26.04; Java for Lab 6: `default-jre`). Run times are those of the Windows test PC: an Apple Silicon Mac is often faster, a VM with 2 virtual CPUs up to a few times slower. Details: the tutorial chapter *Running the Labs on Windows 11, macOS or Ubuntu 26*.

## What you should see

The complete output of the test run is in `sample_output.txt`, `sample_output_macos.txt`. Result on the test machine: ALL CHECKS PASSED (Python 3.14.7, torch 2.15.0+cpu, all 12 packages found). On the test Mac (M3 Max, macOS 26.6.2): ALL CHECKS PASSED, device mps, in 4 s (sample_output_macos.txt).

The test machine: Windows 11, Intel Core i9-14900KF, 64 GB, CPU only, Python 3.14.7, PyTorch 2.15.0, scikit-learn 1.9.1, pandas 3.1.1 (6 November 2026). On the course Ubuntu VM, paths, timings and the last digits of losses differ; the shape of the output does not.

## Files

- `README.md`
- `requirements.txt`
- `sample_output.txt`
- `sample_output_macos.txt`
- `verify_env.py`

## More

The tutorial (Chapter 5 (Section 5.5)) explains every line, and has *Try this* experiments and the deliverable for this lab. A video of this lab running is in the `videos/` folder of its unit.

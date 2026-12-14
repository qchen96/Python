# CS612 Hands-on Machine Learning: Student Package (Tutorial v13)

Everything you need to do the labs and projects of the machine-learning unit, in one download.

## What is in this folder

| Path | What it is |
|---|---|
| `CS612_MachineLearning_Tutorial_v13_Student.pdf` | The tutorial and lab manual (read it first: *Course Plan* and *Running the Labs on Windows 11, macOS or Ubuntu 26*) |
| `CS612_ML13_Overview.pdf` | The overview lecture: the units, labs, projects, platforms and bundles in 25 slides |
| `units/U1_...` to `units/U8_...` | One folder per weekly unit: `README.md` (reading, labs, deliverables, commands), the slides as PDF, `labs/*.zip`, `videos/*.mp4` |

| Unit | Title | Labs and projects |
|---|---|---|
| 1 | Get Set Up | lab05-verify-environment |
| 2 | Seeing Machine Learning | lab06-weka, lab07-neurons-and-training |
| 3 | Your First Neural Network | lab08-mnist-mlp, lab10-hyperparameters |
| 4 | Classical ML: Tables and Text | lab09-house-prices, projectB-spam-shield |
| 5 | Models on the Web | lab11-save-load-serve, lab12-mnist-cnn, projectA-digit-sketchpad |
| 6 | Reusing What Was Learned | lab13-transfer-learning, projectC-movie-night |
| 7 | Security Analytics, Transformers and Responsible ML | projectD-log-detective, projectE-tiny-gpt |
| 8 | Containers (Optional) | lab16-container |

Each lab zip contains the code, a Jupyter notebook, a script that downloads or generates its data, `requirements.txt`, a README with the commands for Windows 11, macOS and Ubuntu, and the output you should see. The data itself is downloaded by those scripts (MNIST 50 MB, CIFAR-10 170 MB, the others small), so you need an Internet connection the first time you run each lab.

## Fastest setup: the offline bundle (optional, separate download)

Your instructor shares the offline bundle as one zip per platform, by a view-only OneDrive/SharePoint link or on a USB
drive (not on D2L): `machine-learning-bundle-windows.zip` (0.63 GB), `machine-learning-bundle-macos.zip` (1.03 GB) or
`machine-learning-bundle-ubuntu.zip` (0.71 GB).

**[Download the offline bundle for your computer (Pace sign-in, view only)](https://paceuniversity-my.sharepoint.com/:f:/g/personal/ltao_pace_edu/IgC_s4Yi9wTpQ7Uc17dmHpSTAY-MY7aq06cFaBvHAmimhtU?e=aIUIaV)**

Download only the zip for your computer. Unzip yours in your home folder, so that it becomes
`~/machine-learning-bundle`, and run its install script (`install_windows.ps1`, `install_macos.sh` or
`install_ubuntu.sh`). It installs every package and all the data without any download, then checks everything and
ends with ALL GOOD; then skip to *Start Unit 1*. **On a MacBook**, you can instead double-click `macos/1 Install CS612 ML.command` (its `README.md` explains
Apple Silicon and Intel Macs). Otherwise, set up online as follows.

## Pick your platform and set up once

You need **Python 3.12 or newer**, about **10 GB** of free disk space and **8 GB** of RAM.

### Windows 11 (PowerShell)

```powershell
winget install Python.Python.3.14                  # or install Python 3.14 from python.org ("Add python.exe to PATH")
py -m venv $HOME\ml-projects\ml-env
& $HOME\ml-projects\ml-env\Scripts\Activate.ps1      # if blocked: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
python -m pip install --upgrade pip
```

Windows pitfalls: type `curl.exe`, not `curl`; set variables with `$env:EPOCHS=1`; keep your work outside OneDrive; on Windows-on-ARM (Snapdragon) laptops use Python 3.13.

### macOS (Terminal; Apple Silicon for PyTorch)

```bash
# install Python 3.14: the python.org .pkg (admin password) or: brew install python@3.14
python3.14 -m venv ~/ml-projects/ml-env          # python3.14, not python3 (that may be conda's or Xcode's)
source ~/ml-projects/ml-env/bin/activate
python -m pip install --upgrade pip certifi
echo 'export SSL_CERT_FILE="$(python -m certifi)"' >> ~/ml-projects/ml-env/bin/activate   # HTTPS downloads
source ~/ml-projects/ml-env/bin/activate
```

macOS pitfalls: PyTorch 2.15 supports Apple Silicon with macOS 14 or newer only (on an Intel Mac use the Docker image of Unit 8 or the Ubuntu VM for the PyTorch labs); `brew install python` gives 3.15, so use `brew install python@3.14`; *Install Certificates.command* needs an admin account, the `SSL_CERT_FILE` line above does not; Lab 6 (Weka) needs Java (Weka's macOS `.dmg` includes it); start web servers with `--host 127.0.0.1`. The labs run on the Apple GPU (`mps`), often several times faster than the tutorial's times, with slightly different last digits.

### Ubuntu 26.04 VM in VirtualBox (bash)

Give the VM 4 cores, 8 GB of RAM (16 recommended) and a 60 GB disk, then follow the tutorial's Chapter 4:

```bash
sudo apt update && sudo apt install -y python3-dev python3-venv python3-full build-essential unzip curl
python3 -m venv ~/ml-projects/ml-env
source ~/ml-projects/ml-env/bin/activate
python -m pip install --upgrade pip
```

Ubuntu pitfalls: always activate `ml-env` before `pip` (else *externally-managed-environment*); to use the host's browser, forward ports 8888 and 8000 in VirtualBox and start servers with `--ip=0.0.0.0` / `--host 0.0.0.0`; give the VM 4 or more cores (a healthy VM with 2 virtual CPUs runs the labs at about the READMEs' times to a few times slower; if it stalls, restart it); `sudo apt install -y default-jre curl` (OpenJDK 25) for Lab 6 (Weka needs Java) and the `curl` calls of Lab 11 and Project A. **Java or curl missing on any platform?** See the tutorial chapter *Running the Labs on Windows 11, macOS or Ubuntu 26*, section *Java and curl: check, and install if missing*.

## Start Unit 1

```bash
cd units/U1_Get_Set_Up/labs
# unzip lab05-verify-environment.zip (Explorer, Finder, or: unzip lab05-verify-environment.zip)
cd lab05-verify-environment
pip install -r requirements.txt
python verify_env.py                               # ends with: ALL CHECKS PASSED
```

Then open `units/U1_Get_Set_Up/README.md` for the rest of the week. Each later unit works the same way: read, unzip its labs, `pip install -r requirements.txt`, run, and hand in the deliverables listed in the unit README.

## What was tested

Every lab and project was run on a Windows 11 PC (Python 3.14.7, PyTorch 2.15.0, CPU only) on 6 November 2026, in Git Bash and natively in PowerShell, including from freshly unzipped folders; the Unit 8 Docker image was built and run there too. The same labs were run on macOS 26.6.2 on an Apple M3 Max MacBook Pro (standard user, 6 November 2026; retested after the fixes: 15 of 15 zips with Java installed): offline bundle install in 94 s, 14 of 15 lab zips passed (Lab 6 needs Java, which that Mac did not have), Docker image built and run; the problems found there are fixed in this package. In an Ubuntu 26.04 VM with 2 virtual CPUs and no network, the offline bundle installed in 37 s and, after `sudo apt install -y default-jre curl docker.io docker-compose-v2`, all 15 zips passed, Lab 16 with Docker included. If something does not work on your platform, report it with the full error message.

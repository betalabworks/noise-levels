# Audio

## Prerequisites
1. `python`
2. `git`
3. `wget`
4. `unzip`

## Installation

To use this [python](https://python.org) script, you must first download [this repository](https://github.com/betalabworks/noise-levels).

### 1. Open a `Terminal`

### 2. Download Source

#### (Option 1) Git

```bash
git clone https://github.com/betalabworks/noise-levels
cd noise-levels
```

#### (Option 2) ZIP

```bash
wget https://github.com/betalabworks/noise-levels/archive/refs/heads/main.zip
unzip main.zip
cd noise-levels-main
```

### 3. Install Python Dependencies

```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
```

## Usage

Still in the terminal, and inside of the `noise-levels` directory, run the following command:

```bash
python measure.py
```
The script will then prompt you to provide how long you would like the program to run for (in seconds).

```bash
Seconds to measure:
```

After completing, the script will do two things:
1. Create a `.csv` file inside of `/data`
2. Show a plot of the noise level
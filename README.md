# Audio

## Prerequisites
1. `python`
2. `git`
3. `wget`
4. `unzip`

## Installation

To use this [python](https://python.org) script, you must first download [this repository](https://github.com/betalabworks/noise-levels).

### Download Source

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

### Install Python Dependencies

```bash
source env/bin/activate
pip install requirements.txt
```

## Usage

```bash
python measure.py
```
The script will then prompt you to provide how long you would like the program to run for (in seconds).
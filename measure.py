import sounddevice as sd
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import time
import math

SAMPLE_RATE = 44100
BLOCK_SIZE = 2048
METER_WIDTH = 30  # bar length in characters

def plot(times, dbs):
    plt.plot(np.array(times),np.array(dbs))
    plt.show()
    
def save(times, dbs):
    df = pd.DataFrame({"times":times, "decibels":dbs})
    df.to_csv(f"data/{time.time()}.csv")
    print(df)


def dbfs(block):
    if block.ndim > 1:
        block = np.mean(block, axis=1)
    rms = np.sqrt(np.mean(block**2))
    if rms <= 1e-12:
        return -120.0
    return 20 * math.log10(rms)


def render_meter(db):
    clamped = max(-60, min(0, db))
    fill = int(((clamped + 60) / 60) * METER_WIDTH)
    bar = "#" * fill + "-" * (METER_WIDTH - fill)
    return f"[{bar}] {db:5.1f} dB"

def main():
    duration = int(input("Seconds to measure: "))
    print("\nMeasuring noise level...\n")

    levels = []
    times = []
    start = time.time()
    current_time = start
   
    with sd.InputStream(samplerate=SAMPLE_RATE, blocksize=BLOCK_SIZE, channels=1, dtype="float32") as stream:
        while (current_time - start) < duration:
            block, _ = stream.read(BLOCK_SIZE)
            level = dbfs(block)
            levels.append(level)
            current_time = time.time()
            times.append(current_time)
            print(f"\r{render_meter(level)}", end="", flush=True)
    df = pd.DataFrame({"times":times, "decibels":levels})
    df.to_csv(f'data/{int(time.time())}.csv')
    plt.plot(df['times'], df['decibels'])
    plt.show()
    print("\n\nDone")

if __name__ == "__main__":
    main()
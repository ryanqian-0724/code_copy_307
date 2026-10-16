
import re
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

DATA_DIR = Path(__file__).parent
SAMPLE_INTERVAL_MS = 20


def read_pid_data(filename):
    text = (DATA_DIR / filename).read_text(encoding="utf-8")

    values = re.findall(
        r"output\s+is\s*(-?(?:\d+(?:\.\d*)?|\.\d+))",
        text,
        flags=re.IGNORECASE,
    )

    if not values:
        raise ValueError(f"No output values found in {filename}")

    return np.array([float(value) for value in values])


def plot_pid(filename, title, output_image):
    output = read_pid_data(filename)
    time_ms = np.arange(len(output)) * SAMPLE_INTERVAL_MS

    plt.figure(figsize=(12, 6))
    plt.plot(time_ms, output, linewidth=1.5)

    plt.title(title)
    plt.xlabel("Time (ms)")
    plt.ylabel("Output (%)")
    plt.axhline(0, color="black", linewidth=0.7, alpha=0.5)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    path = DATA_DIR / output_image
    plt.savefig(path, dpi=160)
    print(f"Saved: {path}")

    plt.show()


def main():
    plot_pid(
        "bad_pid.txt",
        "Bad PID Output",
        "bad_pid_graph.png",
    )

    plot_pid(
        "tune_pid.txt",
        "Tuned PID Output",
        "tune_pid_graph.png",
    )


if __name__ == "__main__":
    main()

"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""
# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.
import numpy as np

def generate_data(seed):
    """
    Generate synthetic temperature sensor readings.

    Parameters
    ----------
    seed : int
        Random number generator seed for reproducibility.

    Returns
    -------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius, shape (200,).
    timestamps : numpy.ndarray
        Measurement timestamps in seconds, shape (200,).
    """
    rng = np.random.default_rng(seed=seed)

    sensor_a = rng.normal(loc=25.0, scale=3.0, size=200)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=200)
    timestamps = rng.uniform(low=0.0, high=10.0, size=200)

    return sensor_a, sensor_b, timestamps

import matplotlib.pyplot as plt

def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """
    Plot scatter of sensor readings.

    Parameters
    ----------
    sensor_a : np.ndarray
    sensor_b : np.ndarray
    timestamps : np.ndarray
    ax : matplotlib.axes.Axes

    Returns
    -------
    None
    """
    sc = ax.scatter(sensor_a, sensor_b, c=timestamps, cmap='viridis')
    ax.set_xlabel("Sensor A (°C)")
    ax.set_ylabel("Sensor B (°C)")
    ax.set_title("Sensor A vs B")

def plot_histogram(sensor_a, sensor_b, ax):
    """
    Plot histogram of sensor readings.

    Parameters
    ----------
    sensor_a : np.ndarray
    sensor_b : np.ndarray
    ax : matplotlib.axes.Axes

    Returns
    -------
    None
    """
    ax.hist(sensor_a, bins=20, alpha=0.5, label='Sensor A')
    ax.hist(sensor_b, bins=20, alpha=0.5, label='Sensor B')
    ax.legend()
    ax.set_title("Histogram")

def plot_boxplot(sensor_a, sensor_b, ax):
    """
    Plot boxplot of sensor readings.

    Parameters
    ----------
    sensor_a : np.ndarray
    sensor_b : np.ndarray
    ax : matplotlib.axes.Axes

    Returns
    -------
    None
    """
    ax.boxplot([sensor_a, sensor_b], labels=["A", "B"])
    ax.set_title("Boxplot")

def main():
    sensor_a, sensor_b, timestamps = generate_data(seed=42)

    fig, axes = plt.subplots(1, 3, figsize=(12, 4))

    plot_scatter(sensor_a, sensor_b, timestamps, axes[0])
    plot_histogram(sensor_a, sensor_b, axes[1])
    plot_boxplot(sensor_a, sensor_b, axes[2])

    plt.tight_layout()
    plt.savefig("sensor_analysis.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()
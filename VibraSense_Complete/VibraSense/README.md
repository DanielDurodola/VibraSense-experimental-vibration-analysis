# VibraSense V1.0
## Experimental characterization of a low-cost recycled-rubber vibration isolation prototype
**Durodola Daniel Olasunkanmi — Department of Physics, University of Lagos, Nigeria**  
Experiment: 14 December 2026

### Abstract
This exploratory study compares smartphone-measured acceleration on a two-board platform with and without four recycled rubber pads, under fan-off and fan-on conditions. Twelve recordings (three per condition) were analyzed using mean-removed vector RMS, FFT and Welch power spectral density. Under fan excitation, mean vector RMS increased from 0.01432 to 0.02644 m/s² with pads, an 84.7% increase (+5.33 dB response ratio). The prototype did not demonstrate vibration isolation under the tested conditions. The result motivates investigation of stiffness, damping, resonance and experimental controls.

### Apparatus and procedure
Two wooden boards each measured 20 × 6.7 × 1.5 cm. Four pads cut from recycled footwear each measured 3 × 2.5 × 1 cm. The nominal total pad area was 30 cm². An iPhone SE (2nd generation) was secured to the upper board using rubber bands. A fan was positioned approximately 28 cm away at the reported medium setting. Phyphox recorded acceleration including gravity at approximately 100 Hz. Three trials were collected per combination of fan state and pad presence. Trial labels follow the experimenter's upload labels; actual export order is preserved in the manifest and was not fully alternating. A byte-identical duplicate of E001 was excluded.

### Analysis
Each original CSV is preserved. Timestamps were checked for monotonicity and values for finiteness. Acceleration was linearly interpolated to a uniform grid using the median sampling interval, then each axis mean was removed. Vector RMS is sqrt(mean(ax² + ay² + az²)) for the centered signals. Welch PSD uses 1024-sample Hann segments (SciPy defaults, 50% overlap); the three axis PSDs are summed. Dominant frequencies are the largest PSD peaks within 1–40 Hz. Example FFT amplitudes use a Hann window and coherent-gain correction. Group statistics use trial means and sample standard deviations, not individual samples as independent replicates.

### Results
| Fan | Pads | Mean vector RMS (m/s²) | Sample SD (m/s²) | n |
|---|---|---:|---:|---:|
| OFF | Absent | 0.012475 | 0.002143 | 3 |
| OFF | Present | 0.014721 | 0.004027 | 3 |
| ON | Absent | 0.014316 | 0.002045 | 3 |
| ON | Present | 0.026440 | 0.004165 | 3 |

![RMS comparison](figures/rms.png)

![Welch PSD](figures/psd.png)

![Example FFT](figures/fft.png)

![Time-domain comparison](figures/time_series.png)

### Discussion and limitations
With the fan on, pad-present trials had dominant PSD peaks near 10.8–12.6 Hz, compared with 18.2–19.3 Hz without pads. This shift and increased RMS are consistent with a changed mechanical response but do not establish resonance as the cause. Fan RPM, input acceleration, material stiffness, damping and mass were not measured. A charging cable is visible in the setup photo; consistency of its use across trials is unconfirmed. Airflow, support vibration, phone tilt and sensor noise may contribute. Mean removal does not eliminate time-varying gravity projections. Sequential single-sensor measurements cannot establish true mechanical transmissibility. Only three repeats per condition were collected; results are descriptive and not a general claim about rubber isolation. Future work should use simultaneous base and platform sensors, controlled excitation frequencies and measured mass and stiffness.

### Reproduce
Install Python dependencies with `pip install -r requirements.txt`, then run `python analyze.py` from the repository. The script regenerates combined data, metrics and figures. Original trial CSVs and device/time metadata are in `data/raw/`; `data/manifest.csv` maps trial IDs to exports and their SHA-256 hashes. Original setup photographs are in `documentation/`. Review photos and metadata before public sharing.

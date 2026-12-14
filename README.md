## VibraSense V1.0

## Experimental Characterization of Low-Cost Passive Vibration Isolation Using Recycled Elastomeric Materials and Smartphone-Based Accelerometry

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25211368.svg)](https://doi.org/10.5281/zenodo.25211368)

![Research](https://img.shields.io/badge/Research-Experimental_Physics-blue)
![Python](https://img.shields.io/badge/Python-Scientific_Computing-yellow)
![Trials](https://img.shields.io/badge/Experimental_Trials-12-green)
![Signal Processing](https://img.shields.io/badge/Signal_Processing-FFT_%7C_PSD-purple)
![Version](https://img.shields.io/badge/Version-1.0.0-blue)
![Status](https://img.shields.io/badge/Status-Exploratory_Research-orange)

**Author:** Durodola Daniel Olasunkanmi  
**Affiliation:** Department of Physics, University of Lagos, Nigeria  
**Experimental Date:** December 14, 2026  

**Research Areas:** Experimental Physics, Scientific Instrumentation, Mechanical Vibrations, Computational Physics and Digital Signal Processing.


**Research Archive:** [Zenodo](https://doi.org/10.5281/zenodo.25211368)  
**DOI:** [10.5281/zenodo.25211368](https://doi.org/10.5281/zenodo.25211368)  
**Publication Type:** Research Preprint  
**Publisher:** Zenodo  
**Research Version:** v1.0.0  
**Publication Year:** 2026
---

## 1. Abstract

VibraSense V1.0 is an independently designed and fabricated experimental platform developed to investigate the effectiveness of recycled elastomeric materials in passive vibration isolation.

The prototype integrates a modular wooden structure, recycled rubber supports and smartphone-based triaxial accelerometry to characterize mechanical vibration responses under ambient and externally excited conditions.

A total of 12 experimental trials comprising 75,228 acceleration samples were acquired and analyzed using Python, incorporating root mean square (RMS) acceleration, Fast Fourier Transform (FFT), Welch Power Spectral Density (PSD) estimation and statistical analysis.

Under external fan excitation, the introduction of rubber supports increased the mean vector RMS acceleration by approximately 84.7%, corresponding to a response ratio of +5.33 dB.

The results highlight the frequency-dependent nature of mechanical vibration isolation and motivate further investigation into stiffness, damping and possible resonance effects.

---

## 2. Experimental Prototype

<p align="center">
  <img src="documentation/67B75339-929A-486C-9F15-7AEAFF8C625C.jpeg" width="750">
</p>

<p align="center">
  <em>Figure 1. VibraSense V1.0 experimental apparatus.</em>
</p>

The prototype consists of two wooden platforms separated by four removable rubber pads fabricated from recycled footwear material.

A smartphone secured to the upper platform serves as the acceleration measurement instrument, while an electric fan provides external excitation.

The modular design enables direct comparison between compliant and non-compliant mechanical support configurations.

### Design Objectives

- Develop an accessible, low-cost experimental apparatus.
- Investigate passive vibration isolation experimentally.
- Acquire original triaxial acceleration measurements.
- Characterize mechanical responses using computational signal processing.
- Establish a reproducible framework for future experimental investigations.

---

## 3. Theoretical Framework

### 3.1 Mechanical Vibration Model

An idealized mechanical system can be represented using the mass–spring–damper equation:

$$
m\ddot{x}+c\dot{x}+kx=F(t)
$$

where:

| Symbol | Physical quantity |
|---|---|
| $m$ | Effective mass |
| $c$ | Damping coefficient |
| $k$ | Effective stiffness |
| $x$ | Displacement |
| $F(t)$ | External excitation force |

The undamped natural frequency is given by:

$$
f_n=\frac{1}{2\pi}\sqrt{\frac{k}{m}}
$$

The damping ratio is expressed as:

$$
\zeta=\frac{c}{2\sqrt{km}}
$$

Introducing compliant materials modifies the mechanical boundary conditions of the system and may alter its effective stiffness, damping and frequency response.

Vibration attenuation is therefore not guaranteed simply by introducing rubber supports.

---

## 4. Prototype Fabrication

<p align="center">
  <img src="documentation/IMG_E76D37FB-E871-40F9-B48C-C8C8B1B46CAB.jpeg" width="300">
  <img src="documentation/IMG_EA9869DD-E7FB-45FC-9767-883853544FFD.jpeg" width="300">
</p>

<p align="center">
  <img src="documentation/F039A4C5-87BA-4C3E-AE6E-A6EC533C56CB.jpeg" width="300">
  <img src="documentation/0BD4970A-3D01-4155-ABF4-5C6674AA2CD9.jpeg" width="300">
</p>

<p align="center">
  <em>Figure 2. Material preparation, structural fabrication and prototype assembly.</em>
</p>

### Apparatus Specifications

| Parameter | Specification |
|---|---|
| Wooden boards | 2 |
| Board dimensions | 20 × 6.7 × 1.5 cm |
| Rubber supports | 4 |
| Rubber pad dimensions | 3 × 2.5 × 1 cm |
| Nominal rubber contact area | 30 cm² |
| Platform height with rubber | 4 cm |
| External excitation source | Electric fan |
| Excitation distance | 28 cm |
| Fan speed | Medium |
| Measurement instrument | iPhone SE (2nd Generation) |
| Acquisition software | Phyphox |
| Sampling frequency | Approximately 100 Hz |

---

## 5. Experimental Methodology

A two-factor experimental design was implemented to investigate the influence of rubber supports and external excitation on the measured acceleration response.

Three repeated measurements were acquired for each experimental configuration.

| Configuration | Rubber pads | Fan | Trials |
|---|---|---|---|
| C1 | Present | OFF | E001–E003 |
| C2 | Absent | OFF | E004–E006 |
| C3 | Absent | ON | E007, E009, E011 |
| C4 | Present | ON | E008, E010, E012 |

### Dataset Overview

| Parameter | Value |
|---|---:|
| Experimental configurations | 4 |
| Total experimental trials | 12 |
| Acceleration samples | 75,228 |
| Individual axis measurements | 225,684 |
| Recording duration | Approximately 12.6 minutes |
| Sampling frequency | Approximately 100 Hz |
| Measured axes | X, Y, Z |

All experimental recordings were exported in CSV format and retained for computational analysis and reproducibility.

---

## 6. Computational Analysis Pipeline

```mermaid
flowchart TD
    A[Experimental Prototype] --> B[Triaxial Accelerometry]
    B --> C[Raw CSV Dataset]
    C --> D[Data Validation and Preprocessing]
    D --> E[Mean Removal]
    E --> F[RMS Analysis]
    E --> G[FFT Analysis]
    E --> H[Welch PSD Analysis]
    F --> I[Statistical Comparison]
    G --> I
    H --> I
    I --> J[Scientific Interpretation]
```

The computational analysis was implemented using Python, NumPy, Pandas, SciPy and Matplotlib.

---

## 7. Time-Domain Analysis

The acceleration signals were mean-centered to reduce constant gravitational contributions and sensor offsets.

$$
a_i'(t)=a_i(t)-\overline{a_i}
$$

where $i$ represents the X, Y or Z acceleration axis.

<p align="center">
  <img src="figures/time_series.png" width="900">
</p>

<p align="center">
  <em>Figure 3. Time-domain acceleration comparison across experimental configurations.</em>
</p>

The time-domain analysis reveals differences in acceleration fluctuations associated with the mechanical support configurations.

---

## 8. Root Mean Square Acceleration

The combined triaxial vector RMS acceleration was calculated using:

$$
a_{\mathrm{RMS}}=
\sqrt{\frac{1}{N}\sum_{j=1}^{N}
\left(a_{x,j}'^2+a_{y,j}'^2+a_{z,j}'^2\right)}
$$

### Experimental Results

| Experimental condition | Mean RMS (m/s²) |
|---|---:|
| Rubber absent, fan OFF | 0.012475 |
| Rubber present, fan OFF | 0.014721 |
| Rubber absent, fan ON | 0.014316 |
| Rubber present, fan ON | 0.026440 |

<p align="center">
  <img src="figures/rms.png" width="900">
</p>

<p align="center">
  <em>Figure 4. Comparative vector RMS acceleration across experimental configurations.</em>
</p>

The highest mean RMS acceleration was observed when the rubber supports were present under external fan excitation.

---

## 9. Fast Fourier Transform Analysis

The Fast Fourier Transform was employed to investigate the frequency components of the measured acceleration signals.

The discrete Fourier transform is defined as:

$$
X[k]=\sum_{n=0}^{N-1}x[n]e^{-i2\pi kn/N}
$$

<p align="center">
  <img src="figures/fft.png" width="900">
</p>

<p align="center">
  <em>Figure 5. FFT-based frequency-domain characterization of experimental acceleration signals.</em>
</p>

The frequency-domain analysis provides insight into dominant oscillatory components and changes in the spectral response associated with the introduction of compliant supports.

---

## 10. Welch Power Spectral Density Analysis

Welch's method was employed to estimate the distribution of acceleration signal power across frequency.

### Spectral Analysis Parameters

| Parameter | Value |
|---|---|
| Window function | Hann |
| Segment length | 1024 samples |
| Segment overlap | 50% |
| Frequency resolution | Approximately 0.098 Hz |
| Dominant frequency search range | 1–40 Hz |

<p align="center">
  <img src="figures/psd.png" width="900">
</p>

<p align="center">
  <em>Figure 6. Welch power spectral density comparison across experimental configurations.</em>
</p>

Under external excitation, the mean dominant spectral frequency shifted from approximately 18.71 Hz without rubber supports to 11.82 Hz with rubber supports.

This indicates a change in the measured dynamic response of the platform.

---

## 11. Principal Experimental Findings

The comparative acceleration response ratio was calculated as:

$$
R=\frac{a_{\mathrm{RMS,pads}}}
{a_{\mathrm{RMS,no\ pads}}}
$$

$$
R=\frac{0.026440}{0.014316}
\approx1.847
$$

The percentage change in acceleration amplitude is:

$$
\Delta a=(R-1)\times100
$$

$$
\boxed{\Delta a\approx84.7\%}
$$

The logarithmic response ratio is:

$$
L=20\log_{10}(R)
$$

$$
\boxed{L\approx+5.33\ \mathrm{dB}}
$$

### Summary of Results

| Metric | Experimental result |
|---|---:|
| Acceleration response ratio | 1.847 |
| Vibration amplitude increase | 84.7% |
| Logarithmic response ratio | +5.33 dB |
| Dominant frequency without rubber | 18.71 Hz |
| Dominant frequency with rubber | 11.82 Hz |

**The tested rubber support configuration amplified rather than attenuated the measured vibration response under the investigated excitation conditions.**

---

## 12. Scientific Discussion

The experimental findings demonstrate that introducing compliant materials into a mechanical system does not necessarily result in effective vibration isolation.

The observed amplification and frequency redistribution may be associated with:

- Changes in effective mechanical stiffness.
- Frequency-dependent vibration response.
- Possible resonance effects.
- Material damping characteristics.
- Mechanical and aerodynamic coupling.

Although resonance provides a plausible physical explanation, additional controlled experiments are required to establish its contribution conclusively.

The results provide a scientific foundation for improving subsequent prototype designs rather than assuming that passive isolation materials will always reduce vibration.

---

## 13. Experimental Limitations

- Only one accelerometer was employed.
- Input and output vibrations were not measured simultaneously.
- The actual fan rotational frequency was not independently measured.
- Rubber stiffness and damping coefficients were not characterized.
- Smartphone sensor noise and orientation variations may influence measurements.
- Mechanical and aerodynamic excitation were not independently separated.
- Only three experimental repetitions were acquired per configuration.
- Charging cable interference was not independently evaluated.
- The acquisition sequence was not fully randomized.

The reported acceleration response ratio should therefore not be interpreted as directly measured mechanical transmissibility.

The findings represent exploratory experimental observations under the specific conditions investigated.

---

## 14. Repository Structure

```text
VibraSense/
│
├── README.md
├── analyze.py
├── requirements.txt
│
├── data/
│   ├── combined.csv
│   ├── manifest.csv
│   └── raw/
│       └── Original experimental CSV files
│
├── figures/
│   ├── time_series.png
│   ├── rms.png
│   ├── fft.png
│   └── psd.png
│
├── results/
│   ├── trial_metrics.csv
│   └── group_summary.csv
│
└── documentation/
    └── Prototype fabrication and experimental photographs
```

---

## 15. Reproducibility

### Software Requirements

- Python
- NumPy
- Pandas
- SciPy
- Matplotlib

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Execute the computational analysis:

```bash
python analyze.py
```

The repository contains original experimental measurements, computational source code, derived statistical results and scientific visualizations.

---

## 16. Future Research — VibraSense V2.0

Future developments will focus on:

- Dual-accelerometer measurement architecture.
- Simultaneous input and output vibration measurements.
- Controlled frequency excitation.
- Experimental transmissibility characterization.
- Independent stiffness and damping measurements.
- Comparison of different isolation materials.
- Numerical mass–spring–damper modelling.
- Increased experimental repetitions.

---

## 17. Conclusion

VibraSense V1.0 demonstrates the integration of independent prototype fabrication, experimental instrumentation and computational signal processing.

The investigation revealed an approximately 84.7% increase in measured vibration amplitude following the introduction of recycled rubber supports under external fan excitation.

Although the tested configuration did not achieve vibration attenuation, the findings provide valuable insight into the relationship between mechanical compliance and vibration response.

The project establishes a reproducible foundation for continued research in experimental physics, mechanical vibrations and accessible scientific instrumentation.

---

## Citation

If you use the experimental datasets, computational methodology, scientific figures or findings from VibraSense, please cite:

Durodola, D. O. (2026). *VibraSense: Experimental Characterization of Low-Cost Passive Vibration Isolation Using Recycled Elastomeric Materials and Smartphone-Based Accelerometry*. Zenodo.

**DOI:** https://doi.org/10.5281/zenodo.25211368

### BibTeX

```bibtex
@misc{durodola2026vibrasense,
  author    = {Durodola, Daniel Olasunkanmi},
  title     = {VibraSense: Experimental Characterization of Low-Cost Passive Vibration Isolation Using Recycled Elastomeric Materials and Smartphone-Based Accelerometry},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25211368},
  url       = {https://doi.org/10.5281/zenodo.25211368}
}
## 4. Data and code availability

Place this immediately after the citation section.

```markdown
## Data and Code Availability

The VibraSense research preprint is publicly archived on Zenodo to promote scientific transparency, accessibility and reproducibility.

The supporting experimental datasets, computational source code, statistical results and scientific visualizations are available through this GitHub repository.

**Permanent Research Archive:** [Zenodo](https://doi.org/10.5281/zenodo.25211368)

**DOI:** 10.5281/zenodo.25211368

This work is an independent experimental research preprint and has not undergone formal peer review.

## 18. References

1. Cooley, J. W., & Tukey, J. W. (1965). An algorithm for the machine calculation of complex Fourier series. Mathematics of Computation, 19(90), 297–301.

2. Welch, P. D. (1967). The use of fast Fourier transform for the estimation of power spectra. IEEE Transactions on Audio and Electroacoustics, 15(2), 70–73.

3. Staacks, S., et al. (2018). Advanced tools for smartphone-based experiments: Phyphox. Physics Education, 53(4), 045009.

4. Virtanen, P., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. Nature Methods, 17, 261–272.

5. Inman, D. J. Engineering Vibration. Pearson.

---

## 19. Author

### Durodola Daniel Olasunkanmi

Department of Physics  
University of Lagos, Nigeria

**Research Interests**

- Experimental Particle Physics
- Computational Physics
- Scientific Instrumentation
- Numerical Modelling
- Digital Signal Processing
- Scientific Computing

---

**VibraSense — Exploring mechanical phenomena through accessible experimentation, computational analysis and scientific reproducibility.**

*Designed, fabricated and experimentally investigated in Nigeria.*
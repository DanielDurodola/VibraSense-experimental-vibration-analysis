VibraSense V1.0

Experimental Characterization of Low-Cost Passive Vibration Isolation Using Recycled Elastomeric Materials and Smartphone-Based Accelerometry

Principal Investigator: Durodola Daniel Olasunkanmi
Affiliation: Department of Physics, University of Lagos, Nigeria
Experimental Date: 14 December 2026
Research Areas: Experimental Physics, Scientific Instrumentation, Mechanical Vibrations, Computational Physics and Digital Signal Processing

⸻

1. Abstract

Mechanical vibrations constitute a significant challenge in precision scientific instrumentation, experimental measurement systems and engineering applications. The development of accessible and inexpensive vibration isolation systems is therefore of interest, particularly in resource-constrained research environments.

VibraSense V1.0 presents an experimental investigation into the mechanical vibration response of a low-cost modular platform constructed using wooden structural components and recycled elastomeric materials.

A smartphone-based triaxial accelerometer was employed to acquire acceleration measurements under four experimental configurations, incorporating the presence and absence of recycled rubber isolation pads under both ambient and externally excited conditions.

A total of 12 experimental trials comprising 75,228 acceleration samples were collected and computationally analyzed using Python. The analytical methodology incorporated time-domain signal characterization, root mean square acceleration, Fast Fourier Transform (FFT), Welch Power Spectral Density (PSD) estimation and descriptive statistical analysis.

Under external fan excitation, the introduction of recycled rubber pads increased the mean vector RMS acceleration from 0.014316 m/s² to 0.026440 m/s², corresponding to an approximately 84.7% increase in measured vibration amplitude and a response ratio of +5.33 dB.

The results suggest that introducing compliant materials into a mechanical system does not necessarily guarantee effective vibration isolation. The observed frequency redistribution and vibration amplification motivate further investigation into stiffness, damping and resonance phenomena.

This study establishes an accessible experimental framework for investigating mechanical vibrations using low-cost materials, smartphone sensors and reproducible computational methods.

Keywords: Mechanical vibrations, passive vibration isolation, accelerometry, FFT, Welch PSD, resonance, experimental physics, scientific instrumentation, recycled elastomers.

⸻

2. Experimental Prototype

<p align="center">
<img src="documentation/67B75339-929A-486C-9F15-7AEAFF8C625C.jpeg" width="850">
</p>
<p align="center">
<em>Figure 1. Completed VibraSense V1.0 prototype during experimental acceleration acquisition.</em>
</p>

VibraSense was independently constructed as a modular experimental platform capable of supporting a smartphone-based acceleration measurement system.

The apparatus consists of two wooden boards separated by four removable recycled rubber pads. The modular configuration permits direct comparison between compliant and non-compliant mechanical support conditions.

The design prioritizes:

* Low construction cost.
* Accessibility of experimental materials.
* Ease of fabrication and modification.
* Reproducibility.
* Compatibility with smartphone-based scientific instrumentation.
* Sustainable utilization of recycled materials.

⸻

3. Scientific Motivation

Mechanical vibrations can introduce disturbances into sensitive scientific instruments, reducing measurement stability, precision and experimental reproducibility.

Applications in which vibration control is particularly important include:

* Particle physics detector instrumentation.
* Optical interferometry.
* Precision microscopy.
* Semiconductor manufacturing.
* Aerospace instrumentation.
* Structural health monitoring.
* Seismic measurement systems.
* Laboratory measurement equipment.

Conventional vibration isolation systems frequently employ springs, elastomeric materials, pneumatic mechanisms and active feedback systems.

However, the effectiveness of passive vibration isolation depends on the mechanical properties of the system and the frequency characteristics of the excitation.

VibraSense investigates these principles using an accessible experimental apparatus and computational signal analysis.

⸻

4. Research Questions

The investigation addresses the following scientific questions:

1. How does the introduction of recycled rubber pads influence the measured acceleration response of a mechanical platform?
2. Does the compliant support configuration attenuate or amplify externally induced vibrations?
3. How does the vibration frequency distribution change between experimental configurations?
4. Can smartphone-based accelerometry provide useful measurements for comparative vibration characterization?
5. What experimental limitations must be addressed to develop a more reliable low-cost vibration isolation system?

⸻

5. Theoretical Framework

5.1 Mechanical Vibrations

A mechanical vibration can be described as oscillatory motion about an equilibrium position.

For an idealized harmonic system:

$$
x(t)=A\cos(\omega t+\phi)
$$

where:

* $A$ represents displacement amplitude.
* $\omega$ represents angular frequency.
* $\phi$ represents the phase constant.
* $t$ represents time.

The corresponding acceleration is:

$$
a(t)=-A\omega^2\cos(\omega t+\phi)
$$

This relationship demonstrates that acceleration measurements provide information about the oscillatory response of a mechanical system.

5.2 Mass–Spring–Damper Model

An idealized mechanically excited system may be represented using the equation:

$$
m\ddot{x}+c\dot{x}+kx=F(t)
$$

where:

Symbol	Physical quantity
$m$	Effective mass
$c$	Damping coefficient
$k$	Effective stiffness
$x$	Displacement
$F(t)$	External excitation force

The undamped natural angular frequency is:

$$
\omega_n=\sqrt{\frac{k}{m}}
$$

Therefore:

$$
f_n=\frac{1}{2\pi}\sqrt{\frac{k}{m}}
$$

The damping ratio is expressed as:

$$
\zeta=\frac{c}{2\sqrt{km}}
$$

Introducing compliant rubber materials changes the mechanical boundary conditions of the platform and may alter its effective stiffness, damping and frequency response.

5.3 Resonance and Vibration Isolation

When an excitation frequency approaches a mechanical system’s natural frequency, increased oscillatory amplitudes may occur.

This phenomenon is known as resonance.

Consequently, the introduction of compliant materials may produce vibration attenuation at certain frequencies while amplifying vibrations at others.

The mass–spring–damper model provides a theoretical motivation for interpreting the experimental observations. However, the mechanical parameters required to establish resonance quantitatively were not independently measured in this investigation.

⸻

6. Prototype Fabrication

6.1 Material Selection

<p align="center">
<img src="documentation/IMG_E76D37FB-E871-40F9-B48C-C8C8B1B46CAB.jpeg" width="550">
</p>
<p align="center">
<em>Figure 2. Wooden material selected for prototype fabrication.</em>
</p>

6.2 Structural Component Preparation

<p align="center">
<img src="documentation/IMG_EA9869DD-E7FB-45FC-9767-883853544FFD.jpeg" width="550">
</p>
<p align="center">
<em>Figure 3. Prepared wooden platform components.</em>
</p>

Two wooden boards of approximately identical dimensions were prepared to serve as the upper measurement platform and lower supporting base.

6.3 Elastomeric Support Configuration

<p align="center">
<img src="documentation/F039A4C5-87BA-4C3E-AE6E-A6EC533C56CB.jpeg" width="550">
</p>
<p align="center">
<em>Figure 4. Recycled rubber pads positioned at the platform corners.</em>
</p>

Four elastomeric pads were fabricated from recycled footwear material and positioned between the wooden components.

The removable configuration enabled repeated comparison between pad-present and pad-absent conditions.

6.4 Mechanical Assembly

<p align="center">
<img src="documentation/0BD4970A-3D01-4155-ABF4-5C6674AA2CD9.jpeg" width="550">
</p>
<p align="center">
<em>Figure 5. Assembled modular vibration characterization platform.</em>
</p>

⸻

7. Experimental Apparatus Specifications

Parameter	Specification
Number of wooden boards	2
Board length	20 cm
Board width	6.7 cm
Board thickness	1.5 cm
Number of rubber pads	4
Pad length	3 cm
Pad width	2.5 cm
Pad thickness	1 cm
Total nominal pad contact area	30 cm²
Board surface area	134 cm²
Nominal contact area coverage	22.39%
Platform height with pads	4 cm
Platform height without pads	3 cm
External excitation source	Electric fan
Fan distance	28 cm
Fan speed setting	Medium
Measurement instrument	iPhone SE, second generation
Acquisition software	Phyphox
Measurement mode	Acceleration with g
Nominal sampling frequency	Approximately 100 Hz

The geometric calculations assume rectangular components and neglect deformation of the elastomeric materials under loading.

<p align="center">
<img src="documentation/IMG_BFF51630-B398-4A7C-86BA-97BE8813A376.jpeg" width="500">
</p>
<p align="center">
<em>Figure 6. Original handwritten experimental apparatus measurements.</em>
</p>

⸻

8. Experimental Methodology

8.1 Experimental Design

A two-factor experimental design was implemented using:

* Presence or absence of rubber pads.
* Presence or absence of external fan excitation.

Three experimental recordings were acquired for each configuration.

Configuration	Rubber pads	Fan	Trials
C1	Present	OFF	E001, E002, E003
C2	Absent	OFF	E004, E005, E006
C3	Absent	ON	E007, E009, E011
C4	Present	ON	E008, E010, E012

8.2 Data Acquisition

The smartphone was secured to the upper wooden platform using elastic bands.

Triaxial acceleration measurements were acquired along the X, Y and Z sensor axes using Phyphox.

Each experimental trial consisted of approximately 60 seconds of continuous acceleration acquisition.

The experimental dataset comprises:

Dataset characteristic	Value
Experimental configurations	4
Repetitions per configuration	3
Total unique experimental trials	12
Total acceleration samples	75,228
Individual acceleration-axis measurements	225,684
Sampling frequency	Approximately 99.8 Hz
Total recording duration	Approximately 12.6 minutes

The original measurements were exported in CSV format and retained for reproducibility.

⸻

9. Computational Analysis Pipeline

The experimental data were processed using Python-based scientific computing tools.

flowchart TD
    A[Physical Prototype] --> B[Smartphone Accelerometry]
    B --> C[Raw Experimental CSV Files]
    C --> D[Data Validation]
    D --> E[Timestamp Analysis]
    E --> F[Uniform Resampling]
    F --> G[Mean Removal]
    G --> H[Time Domain Analysis]
    G --> I[FFT Analysis]
    G --> J[Welch PSD Estimation]
    H --> K[Statistical Comparison]
    I --> K
    J --> K
    K --> L[Scientific Interpretation]

The computational workflow incorporates:

* Timestamp validation.
* Missing and non-finite value checks.
* Sampling frequency estimation.
* Uniform time-grid interpolation.
* Acceleration-axis mean removal.
* Vector RMS calculation.
* Frequency-domain transformation.
* Power spectral density estimation.
* Dominant frequency identification.
* Trial-level statistical comparison.

⸻

10. Time-Domain Signal Analysis

The measured acceleration signal contains gravitational contributions, sensor offsets and dynamic acceleration components.

To reduce constant offsets, each acceleration axis was mean-centered:

$$
a_i’(t)=a_i(t)-\overline{a_i}
$$

where $i$ represents the X, Y or Z acceleration axis.

This procedure removes the constant component of each recorded signal but does not eliminate time-varying gravitational projections caused by changes in sensor orientation.

<p align="center">
<img src="figures/time_series.png" width="900">
</p>
<p align="center">
<em>Figure 7. Time-domain acceleration comparison between experimental configurations.</em>
</p>

The time-domain representation provides insight into the temporal variation of the measured mechanical response.

Differences in acceleration amplitude between configurations provide an initial indication of how the compliant support materials influence platform motion.

⸻

11. Root Mean Square Acceleration Analysis

Root mean square acceleration provides a quantitative measure of the amplitude of acceleration fluctuations.

For an individual acceleration axis:

$$
a_{\mathrm{RMS}}=
\sqrt{\frac{1}{N}\sum_{j=1}^{N}(a_j’)^2}
$$

The combined triaxial vector RMS acceleration is defined as:

$$
a_{\mathrm{vector,RMS}}=
\sqrt{\frac{1}{N}\sum_{j=1}^{N}
\left[(a_{x,j}’)^2+(a_{y,j}’)^2+(a_{z,j}’)^2\right]}
$$

11.1 Experimental Results

Configuration	Mean RMS (m/s²)	Standard deviation (m/s²)
Rubber absent, fan OFF	0.012475	0.002143
Rubber present, fan OFF	0.014721	0.004027
Rubber absent, fan ON	0.014316	0.002045
Rubber present, fan ON	0.026440	0.004165

<p align="center">
<img src="figures/rms.png" width="900">
</p>
<p align="center">
<em>Figure 8. Comparative vector RMS acceleration across the four experimental configurations.</em>
</p>

The highest mean vector RMS acceleration was observed when the rubber pads were present under external fan excitation.

The results indicate that the compliant support configuration increased the measured vibration response under the investigated conditions.

⸻

12. Fast Fourier Transform Analysis

While time-domain analysis describes the temporal behavior of a signal, frequency-domain analysis reveals its constituent oscillatory components.

The discrete Fourier transform is expressed as:

$$
X[k]=\sum_{n=0}^{N-1}x[n]e^{-i2\pi kn/N}
$$

The Fast Fourier Transform provides a computationally efficient implementation of this transformation.

A Hann window was applied to the example FFT signals to reduce spectral leakage, with coherent-gain correction used for amplitude estimation.

<p align="center">
<img src="figures/fft.png" width="900">
</p>
<p align="center">
<em>Figure 9. FFT-based frequency-domain characterization of experimental acceleration signals.</em>
</p>

Frequency-domain analysis provides information about:

* Dominant oscillatory components.
* Redistribution of vibration amplitude across frequencies.
* Potential mechanically excited frequency bands.
* Differences between compliant and non-compliant support configurations.

The observed spectral differences motivate further investigation into the dynamic mechanical properties of the experimental platform.

⸻

13. Welch Power Spectral Density Estimation

Power spectral density describes the distribution of signal mean-square amplitude across frequency.

Welch’s method estimates the power spectral density by dividing a signal into overlapping segments, applying a window function, computing individual periodograms and averaging the resulting spectral estimates.

The implemented analysis employed:

Parameter	Specification
Window function	Hann
Segment length	1,024 samples
Segment overlap	50%
Sampling frequency	Approximately 99.8 Hz
Approximate frequency resolution	0.0975 Hz
Dominant-frequency search range	1–40 Hz

The three acceleration-axis power spectral densities were summed to characterize the combined spectral response.

<p align="center">
<img src="figures/psd.png" width="900">
</p>
<p align="center">
<em>Figure 10. Welch power spectral density comparison across experimental configurations.</em>
</p>

13.1 Dominant Frequency Characterization

Under external fan excitation:

Trial	Rubber pads	Dominant frequency
E007	Absent	19.30 Hz
E009	Absent	18.61 Hz
E011	Absent	18.23 Hz
E008	Present	10.82 Hz
E010	Present	12.08 Hz
E012	Present	12.57 Hz

The dominant spectral peaks shifted toward lower frequencies when the compliant rubber supports were introduced.

The mean dominant frequency decreased from approximately 18.71 Hz without rubber pads to 11.82 Hz with rubber pads.

This observation is consistent with a change in the mechanical response of the platform. However, these spectral peaks cannot independently establish the system’s natural frequency.

⸻

14. Vibration Response Quantification

A comparative vibration response ratio was calculated using the mean vector RMS acceleration under fan-on conditions.

$$
R=\frac{a_{\mathrm{RMS,pads}}}{a_{\mathrm{RMS,no\ pads}}}
$$

Substituting the experimental results:

$$
R=\frac{0.026440}{0.014316}
$$

$$
R\approx1.847
$$

The corresponding percentage change is:

$$
\Delta a=(R-1)\times100
$$

$$
\boxed{\Delta a\approx84.7%}
$$

The logarithmic acceleration response ratio is:

$$
L=20\log_{10}(R)
$$

$$
\boxed{L\approx+5.33\ \mathrm{dB}}
$$

Principal Experimental Findings

Metric	Experimental result
Fan-on RMS without rubber	0.014316 m/s²
Fan-on RMS with rubber	0.026440 m/s²
Acceleration response ratio	1.847
Relative amplitude increase	84.7%
Logarithmic response ratio	+5.33 dB
Mean dominant frequency without rubber	18.71 Hz
Mean dominant frequency with rubber	11.82 Hz

These results demonstrate that the tested compliant configuration exhibited vibration amplification rather than attenuation under the investigated experimental conditions.

The calculated response ratio represents a comparison between sequential experimental configurations and should not be interpreted as directly measured mechanical transmissibility.

⸻

15. Individual Experimental Trial Results

Trial	Rubber	Fan	Vector RMS (m/s²)	Dominant frequency (Hz)
E001	Present	OFF	0.018935	29.55
E002	Present	OFF	0.014318	35.30
E003	Present	OFF	0.010911	4.78
E004	Absent	OFF	0.014851	17.65
E005	Absent	OFF	0.011883	1.56
E006	Absent	OFF	0.010689	6.53
E007	Absent	ON	0.014408	19.30
E008	Present	ON	0.031247	10.82
E009	Absent	ON	0.016313	18.61
E010	Present	ON	0.024162	12.08
E011	Absent	ON	0.012227	18.23
E012	Present	ON	0.023911	12.57

All individual experimental measurements and derived metrics are available within the repository.

⸻

16. Scientific Discussion

The initial motivation behind VibraSense was to investigate whether recycled elastomeric materials could provide effective low-cost vibration isolation.

Contrary to the anticipated attenuation, the experimental results revealed increased acceleration fluctuations when the rubber pads were introduced under external excitation.

Several physical mechanisms could contribute to this observation:

16.1 Effective Stiffness Modification

The introduction of compliant supports changes the mechanical coupling between the upper platform and the supporting surface.

A reduction in effective stiffness may shift characteristic mechanical frequencies toward lower values.

16.2 Possible Resonance Effects

The observed amplification may be associated with excitation near a characteristic mechanical frequency of the compliant platform.

However, controlled frequency sweeps and independent input measurements would be required to establish this mechanism.

16.3 Material Damping Characteristics

The recycled footwear material may possess mechanical properties that differ significantly from purpose-designed vibration isolation elastomers.

Its stiffness, damping coefficient, viscoelastic behavior and deformation under loading were not independently characterized.

16.4 Experimental Coupling

Airflow, vibration transmitted through the supporting surface, charging cable interactions and changes in mechanical contact may influence the measured response.

The results therefore represent the combined behavior of the tested experimental configuration.

Importantly, the absence of successful vibration attenuation does not invalidate the investigation. Experimental outcomes that differ from initial expectations provide valuable information for improving theoretical assumptions and subsequent prototype designs.

⸻

17. Experimental Uncertainty and Limitations

Scientific transparency requires explicit consideration of the limitations associated with the experimental methodology.

The principal limitations include:

* Only one accelerometer was employed.
* Input and output acceleration were not measured simultaneously.
* The actual fan rotational frequency was not independently measured.
* The mechanical stiffness and damping coefficients of the rubber pads were unknown.
* The effective mass of the upper platform was not measured.
* Smartphone sensor noise and calibration uncertainty may influence the measurements.
* A charging cable was visible during experimental documentation; consistency of its use across all trials was not established.
* The fan may introduce both aerodynamic and mechanically transmitted disturbances.
* Only three independent recordings were collected per configuration.
* The actual acquisition order was not fully alternating.
* Time-varying gravitational contributions may remain after mean removal.

Consequently, the reported results should be interpreted as exploratory, descriptive findings rather than a universal characterization of elastomeric vibration isolation.

⸻

18. Reproducibility and Installation

Software Requirements

The computational analysis employs:

Library	Application
Python	Scientific programming
NumPy	Numerical computation
Pandas	Experimental data processing
SciPy	Signal processing and spectral estimation
Matplotlib	Scientific visualization

Installation

Clone or download this repository and navigate to its root directory.

Install the required dependencies:

pip install -r requirements.txt

Execute the analysis pipeline:

python analyze.py

The analysis script regenerates the combined dataset, experimental metrics, statistical summaries and scientific visualizations.

⸻

19. Repository Architecture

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
│       ├── E001.csv
│       ├── E002.csv
│       ├── E003.csv
│       ├── E004.csv
│       ├── E005.csv
│       ├── E006.csv
│       ├── E007.csv
│       ├── E008.csv
│       ├── E009.csv
│       ├── E010.csv
│       ├── E011.csv
│       └── E012.csv
│
├── figures/
│   ├── rms.png
│   ├── fft.png
│   ├── psd.png
│   └── time_series.png
│
├── results/
│   ├── trial_metrics.csv
│   └── group_summary.csv
│
└── documentation/
    └── Original experimental photographs

The data manifest provides traceability between experimental identifiers and original exported files, including SHA-256 file hashes.

⸻

20. Future Research Directions — VibraSense V2.0

The next iteration of VibraSense will investigate potential improvements to the experimental platform and measurement methodology.

Proposed developments include:

* Dual-accelerometer measurement architecture.
* Simultaneous input and output vibration acquisition.
* Controlled frequency excitation.
* Experimental determination of mechanical transmissibility.
* Independent stiffness and damping characterization.
* Natural frequency identification.
* Comparison of different elastomeric materials.
* Investigation of rubber thickness and contact area.
* Variable platform loading.
* Numerical modelling of mass–spring–damper systems.
* Increased experimental repetitions.
* Development of a more standardized experimental enclosure.

The long-term objective is to develop a reproducible, accessible platform for investigating fundamental vibration isolation principles and low-cost scientific instrumentation.

⸻

21. Conclusion

VibraSense V1.0 demonstrates the integration of physical prototype fabrication, experimental instrumentation and computational signal processing within an accessible scientific research framework.

A total of 12 experimental trials and 75,228 acceleration samples were acquired and analyzed using time-domain and frequency-domain computational techniques.

The experimental findings revealed an approximately 84.7% increase in mean vector RMS acceleration following the introduction of recycled rubber supports under external fan excitation.

Additionally, the dominant spectral response shifted toward lower frequencies in the compliant configuration.

Although the tested prototype did not demonstrate successful vibration isolation, the results provide valuable experimental insight into the relationship between mechanical compliance and vibration response.

Further investigations involving controlled excitation, simultaneous acceleration measurements and independent material characterization are required to determine the physical mechanisms responsible for the observed behavior.

This project establishes a foundation for continued experimental research in mechanical vibrations, low-cost instrumentation and computational physics.

⸻

22. References and Technical Resources

1. Cooley, J. W., & Tukey, J. W. (1965). An algorithm for the machine calculation of complex Fourier series. Mathematics of Computation, 19(90), 297–301.
2. Welch, P. D. (1967). The use of fast Fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms. IEEE Transactions on Audio and Electroacoustics, 15(2), 70–73.
3. Staacks, S., Hütz, S., Heinke, H., & Stampfer, C. (2018). Advanced tools for smartphone-based experiments: Phyphox. Physics Education, 53(4), 045009.
4. Virtanen, P., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. Nature Methods, 17, 261–272.
5. Harris, C. R., et al. (2020). Array programming with NumPy. Nature, 585, 357–362.
6. Inman, D. J. Engineering Vibration. Pearson.

⸻

23. Research Status

Research milestone	Status
Conceptual development	Completed
Physical prototype fabrication	Completed
Experimental apparatus characterization	Completed
Original experimental data acquisition	Completed
Computational signal processing	Completed
Statistical characterization	Completed
Scientific visualization	Completed
Reproducible research repository	Completed
Independent experimental validation	Future work
VibraSense V2.0 development	Proposed

⸻

24. Author

Durodola Daniel Olasunkanmi

Undergraduate Physics Researcher
Department of Physics
University of Lagos, Nigeria

Research Interests

* Experimental Particle Physics
* Scientific Instrumentation
* Computational Physics
* Numerical Modelling
* Scientific Computing
* Digital Signal Processing
* Experimental Data Analysis

⸻

VibraSense — Investigating mechanical phenomena through accessible experimentation, computational analysis and scientific reproducibility.

Designed, fabricated and experimentally investigated in Nigeria.
## About

I am an undergraduate researcher in Mechanical Engineering at Hanyang University, preparing for graduate studies with a focus on fluid mechanics, computational fluid dynamics (CFD), and thermofluid engineering.

**Research Interests**: Fluid Mechanics & Multiphase Flow · Computational Fluid Dynamics (CFD) · Simulation-Based Flow System Design · Thermal Energy Systems & Thermofluid Engineering

[Email](mailto:jyb0730@hanyang.ac.kr) | [GitHub](https://github.com/yeongbeenjang)

---

## Education

**B.S. in Mechanical Engineering**, Hanyang University, South Korea<br>*Mar. 2021 – Present*


## Research Interests

- **Fluid Mechanics & Multiphase Flow**: analysis of complex flow phenomena involving multiple phases
- **Computational Fluid Dynamics (CFD)**: flow analysis using numerical simulation methods
- **Simulation-Based Flow System Design**: applying CFD to the design and optimization of fluid systems
- **Thermal Energy Systems & Thermofluid Engineering**: coupling thermal and fluid behavior in energy system design

## Research Experience

**Undergraduate Researcher**, Optical Nanoprocessing Laboratory, Hanyang University
<br>*Advisor: Prof. Suk-Joon Hong*
<br>*Jan. 2024 – Sep. 2024, Aug. 2026 – Dec. 2026*

- Developed a LabVIEW-based measurement interface for bio-integrated devices
- Fabricated and analyzed PEDOT:PSS-based samples
- Modelled laser heating of silver nanoparticle films in OpenFOAM and checked it against an exact solution: **[Laser Sintering Heat Model - 2026 Summer](/projects/laser-sintering/)**

## Personal Projects

**[Warped Chip Cooling - 2026 Fall](/projects/chip-cooling/)**
<br>Course: Methods for Design Practice (self-initiated extension)
<br>*Python, neural network*

- Built a finite-volume solver and a fast surrogate that flags chip designs above 105 °C
- Traced why the first model missed 50 of 69 overheating designs and cut that to 2 on held-out tests
- Scanned 16,000 designs for the lowest safe water flow: a better thermal interface helped more than doubling the flow

**[Cavity Flow Surrogate - 2026 Fall](https://yeongbeenjang.github.io/cavity-flow-surrogate/)**
<br>*Python, neural network · [code](https://github.com/yeongbeenjang/cavity-flow-surrogate)*

- Trained a small network on 40 CFD cases and tested it on 10 held-out cases, running live in the browser
- Showed where it fails: velocity error grows from about 0.02 at Re 300 to 0.14-0.19 at Re 1000
- Checked the training CFD on finer grids: at Re 300 its grid error is larger than the network's own error

**[W/Cu Thermal Expansion Mismatch - 2026 Fall](/projects/wcu-joint/)**
<br>Course: Mechanical Fusion Fabrication Process Design
<br>*Term report and class talk · page in Korean*

- Showed by hand calculation that the copper layer in a fusion divertor joint yields during manufacturing, at about 9.5 times its elastic strain limit
- Proposed copper sintering at 280 °C, which would cut the mismatch strain by about 40%, and set out its limits and the tests it needs

**[Stenosed Vessel Flow - 2024 Spring (Revised 2025)](/projects/stenosis/)**
<br>Course: Fluid Mechanics 2
<br>*ANSYS Fluent*

- Compared two constrictions at the same flow rate: peak wall shear stress rose 5.2 times and pressure drop 7.5 times
- Rechecked the original simulation files and corrected the errors in the first report

## Contact

Feel free to reach out via email if you'd like to discuss research collaboration or graduate study opportunities.

---
*Last updated: 2026.12*

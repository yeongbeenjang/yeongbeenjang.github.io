---
layout: project
title: "Laser Sintering Heat Model - 2026 Summer"
permalink: /projects/laser-sintering/
---

[← Back to home](/)

# Laser Sintering Heat Model - 2026 Summer

**Moving-laser heating of a silver nanoparticle film**

*OpenFOAM · individual project at the Optical Nanoprocessing Laboratory (ONL), Hanyang University · presented at the August 2026 group meeting, checks added in December 2026*

Laser sintering joins silver nanoparticles into a conductive line without melting the whole film. Too little heat leaves the particles apart, and too much damages the line. I built a heat conduction model of a scanning laser to see how power and scan speed set the peak temperature.

At 55 mW, raising the scan speed from 100 to 1000 mm/s lowered the **peak temperature from 555 K to 393 K**. The six constant-property runs agree with an exact solution of the same problem to **within 2 K at the peak**.

![Centreline temperature at three scan speeds](/assets/laser/speed.png)
*Centreline temperature at the end of the scan, 55 mW. The laser moves to the right and stops at x = 250 µm. OpenFOAM values were read off my original plots.*

## Setup

| Item | Value |
|---|---|
| Film | 400 × 300 µm, 1 µm thick, uniform through the thickness |
| Laser | Gaussian, 30 µm radius (1/e²), 100 µm scan |
| Absorptivity | 0.3 (assumed) |
| Conductivity | 21.45 W/m·K, about 5% of solid silver (assumed) |
| Specific heat | 235 J/kg·K |
| Thermal diffusivity | 8.70 × 10⁻⁶ m²/s |
| Boundaries | no heat loss from any face, 298 K at the start |
| Mesh | 200 × 150 cells, 2 µm |

## Results

| Speed (mm/s) | Power (mW) | OpenFOAM peak (K) | Exact peak (K) |
|---|---|---|---|
| 100 | 55 | 554.9 | 555.3 |
| 500 | 55 | 437.4 | 437.9 |
| 1000 | 55 | 392.7 | 393.1 |
| 100 | 27 | 424 | 424.4 |
| 100 | 80 | 672 | 672.3 |
| 100 | 155 | 1021.6 | 1023.0 |

**The peak trails the laser.** It sits about 5 µm behind the beam centre at 100 mm/s and 15 µm behind at 1000 mm/s.

**Power scales the temperature rise directly.** The rise is 4.67 K per mW at 100 mm/s. With constant properties the equation is linear, so this is expected.

![Centreline temperature at three laser powers](/assets/laser/power.png)
*Three powers at 100 mm/s. The 573 K line is a sintering threshold taken from the literature range for silver nanoparticles.*

## Adding melting

The 155 mW case passes 773 K, the melting point I assumed for the nanoparticles. I repeated it with a temperature-dependent conductivity and the latent heat of melting (105 J/g) spread over 723 to 823 K. The peak fell from 1021.6 K to 993.7 K.

That run changed two things at once. I separated them with a small finite-volume code:

| Case | Peak (K) | Change (K) |
|---|---|---|
| Constant properties | 1022 | |
| Conductivity falls with temperature | 1069 | +47 |
| Latent heat only | 958 | -65 |
| Both | 992 | -30 |

Latent heat removes about twice as much as the combined result suggests, because the lower conductivity hides part of it.

## What I corrected since August

| August 2026 | Now |
|---|---|
| Compared the CFD with the Rosenthal solution | Rosenthal assumes a point source and a steady state. At 100 mm/s the steady state takes about 3.5 ms to form and the scan lasts 1 ms, so the two should not match. The exact solution above uses the same beam, time and walls |
| The 28 K drop came from latent heat | It is the sum of two opposite effects, shown in the table above |
| Labelled the three powers under-sintered, optimal and over-sintered | The model gives temperature only. It does not compute neck growth or density, so I removed the labels |

## Limits

- The film loses no heat to the substrate. In 1 ms heat can spread roughly 20 µm into paper, and that layer stores several times more heat than a 1 µm film. Real temperatures should be much lower than these.
- The density behind the diffusivity is that of solid silver, while the conductivity is that of a porous film. The two should come from the same porosity.
- Absorptivity and conductivity are assumed and set the temperature almost directly.
- There is no comparison with an experiment yet.

## Next steps

1. Add the substrate and see how far the peak drops.
2. Use one porosity for density, specific heat and conductivity.
3. Compare the heated width with a measured line width.

The exact solution, the finite-volume code and the data points are in the [site repository](https://github.com/yeongbeenjang/yeongbeenjang.github.io/tree/main/tools).

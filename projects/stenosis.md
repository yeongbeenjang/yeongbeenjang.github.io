---
layout: project
title: "Stenosed Vessel Flow - 2024 Spring (Revised 2025)"
permalink: /projects/stenosis/
---

[← Back to home](/)

# Stenosed Vessel Flow - 2024 Spring (Revised 2025)

**How a tighter constriction raises wall shear stress and pressure loss**

Course: Fluid Mechanics 2<br>
*ANSYS Fluent 2024 R1 (Student) · individual project*

How much do wall shear stress and pressure loss rise when a narrowing gets tighter at the same flow rate? I compared two idealised, aorta-sized vessels that differ only in the constriction.

At the same flow rate, reducing the throat from 10 mm to 6 mm raised **peak wall shear stress 5.2 times** and the **inlet-to-outlet pressure drop 7.5 times**.

![Axial velocity on the mid-plane of both vessels](/assets/stenosis/velocity.png)
*Axial velocity on the mid-plane. Orange lines mark zero axial velocity; the fluid between them and the wall flows backwards. The two colour scales differ.*

## Setup

| Item | Value |
|---|---|
| Vessel | 20 mm diameter, 100 mm long, smooth axisymmetric constriction, rigid wall |
| Throat | Case A: 10 mm (75% area reduction). Case B: 6 mm (91%) |
| Mesh | 442,476 cells (A) and 460,430 cells (B), 0.5 mm target size |
| Blood | density 1060 kg/m³, Carreau viscosity |
| Carreau constants | μ₀ = 0.056 Pa·s, μ∞ = 0.0035 Pa·s, λ = 3.313 s, n = 0.3568 |
| Solver | laminar, transient, time step 0.005 s, about 1 s of flow |
| Inlet | uniform velocity, 0.1 m/s when the results were saved (1.9 L/min) |
| Outlet | constant pressure, 13,332 Pa (100 mmHg) |

With the high-shear viscosity μ∞, the Reynolds number is about 610 at the inlet, 1,210 in throat A and 2,030 in throat B.

## Results

| Quantity at t ≈ 1 s | Case A | Case B | B / A |
|---|---|---|---|
| Peak velocity (m/s) | 0.49 | 1.32 | 2.7 |
| Mean throat velocity (m/s) | 0.40 | 1.12 | 2.8 |
| Peak wall shear stress (Pa) | 3.53 | 18.4 | 5.2 |
| Pressure drop, inlet to outlet (Pa) | 107 | 805 | 7.5 |
| Pressure drop, inlet to throat (Pa) | 121 | 902 | 7.5 |

![Wall shear stress and pressure along the vessel](/assets/stenosis/profiles.png)
*Circumferential average of wall shear stress, and section-averaged static pressure.*

**Shear peaks before the narrowest point.** The maximum lies 5 to 8 mm upstream of the throat. The flow is still accelerating there, which keeps the near-wall layer thin. The fully developed pipe formula 8μV/D gives only 1.1 Pa (A) and 5.3 Pa (B) at the throat, less than a third of the computed peaks. It does not apply to this flow.

**Most of the pressure is not recovered.** Past the throat the flow leaves the wall and continues as a jet. Pressure rises by only 14 Pa in case A and 97 Pa in case B between throat and outlet.

**The jet reaches the outlet.** The centreline velocity is still 0.46 m/s (A) and 1.23 m/s (B) near the outlet, with reversed flow around it. The fast core at the outlet is therefore a jet, not a developed pipe profile.

## Checks

| Check | Case A | Case B |
|---|---|---|
| Mass flow, inlet against outlet | differs by 0.0001% | differs by 0.0001% |
| Inlet-to-throat pressure drop, CFD | 121 Pa | 902 Pa |
| Same drop from Bernoulli on the centreline | 119 Pa | 893 Pa |
| Largest change in axial velocity over the last time step | 0.0005 m/s | 0.0003 m/s |

The Bernoulli check uses centreline velocities from the same simulation, so it tests consistency and not accuracy. There is no grid study and no comparison with measurements yet.

## What I corrected from the 2024 report

I re-read the original case and data files and recomputed every number on this page from them. The peak velocities and stresses in the report were reproduced. Several statements were not supported by the files.

| 2024 report | What the files show |
|---|---|
| Two heartbeats were simulated with a pulsatile inlet | The inlet expression multiplied time by 0.0160226. Adding that number gives a smooth pulse that starts and ends at 0.1 m/s and peaks at 0.5 m/s, so this was very likely a typing error. The inlet never exceeded 0.1 m/s |
| Transient analysis was not performed | It was: 200 time steps of 0.005 s for B, 201 for A |
| Viscosity was applied with a UDF | Fluent's built-in Carreau model was used. No UDF library is loaded |
| Shear stress rose 3 to 4 times | The ratio of the reported peaks is 5.2 |
| Hand calculation: 333 Pa wall shear stress | It used the systolic-diastolic difference as the pressure drop along the vessel, and a radius of 12.5 mm where the model has 10 mm. I removed it |
| High velocity at the outlet centre is the laminar pipe profile | It is the jet from the throat, with reversed flow around it |

![Inlet velocity as run and as likely intended](/assets/stenosis/inlet.png)
*Inlet velocity as run, and with the time offset added instead of multiplied.*

These results therefore describe a low, constant inflow. They do not represent peak systole.

## Limits

- Reversed flow crosses the outlet, so the outlet is too close to the constriction. This can affect the jet and the pressure recovery.
- The laminar assumption is uncertain downstream of throat B, where a jet at Re ≈ 2,000 may become unstable.
- The wall is rigid and the geometry is idealised. The model has no valve, so it should not be read as a patient case.

## Next steps

1. Correct the inlet expression and rerun both cases, saving several times within each pulse.
2. Extend the outlet by at least 10 vessel diameters and check that the pressure drop stops changing.
3. Repeat case B on three grids and report the change in peak wall shear stress.
4. Test a straight pipe against the Hagen-Poiseuille solution.

The recomputation scripts are in the [site repository](https://github.com/yeongbeenjang/yeongbeenjang.github.io/tree/main/tools).

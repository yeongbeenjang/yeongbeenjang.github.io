---
layout: project
title: "Warped Chip Cooling - 2026 Fall"
permalink: /projects/chip-cooling/
---

[← Back to home](/)

# Warped Chip Cooling - 2026 Fall

**Finding overheating in a warped, water-cooled chip with a fast surrogate**

Course: Methods for Design Practice (self-initiated extension)<br>
*Python, finite volume, neural network · individual project, December 2026*

The course covers surrogate-based design: replace a slow simulation with a fast model, then use it to make design decisions. I chose the cooling of a warped chip as my own problem and asked one question: **can a fast model tell a safe design from one that overheats?**

A warped chip leaves an uneven layer of thermal interface material (TIM) under its cold plate. If a hotspot sits where that layer is thick, the junction can pass its temperature limit while the average still looks fine. I therefore judged the model on the overheating it fails to flag.

On 700 test designs the final model missed **2 of 69 overheating designs**, and none with a 0.5 K safety margin. My first model missed 50. One temperature map takes 7 ms instead of 0.45 s, which made a scan of 16,000 cooling designs practical.

*The topic grew out of a team project in the same course. The solver, data and models here are new and share no code with it.*

![TIM thickness and three temperature maps of one overheating design](/assets/chip/example.png)
*The test design that the first model missed by the most. The solver gives a peak of 113.3 °C. The first model predicts 100.7 °C and calls it safe, the final model predicts 113.4 °C.*

## Setup

| Item | Value |
|---|---|
| Die | 25.6 × 25.6 mm silicon, 0.78 mm thick, conductivity falls with temperature |
| Heat | 80 W/cm² background, one Gaussian hotspot with a peak of 120 to 300 W/cm² |
| Warp | 0 to 40 µm dome, up to 10 µm tilt in each direction |
| TIM | 40 µm at the thinnest point, 1.5 to 6 W/m·K |
| Cold plate | copper microchannels, 150 µm wide and 1 mm deep, laminar flow |
| Water | 0.3 to 2.0 L/min, 25 °C at the inlet |
| Limit | 105 °C at the junction (assumed) |
| Solver grid | 64 × 64 cells, 4 layers through the silicon |

The water heats up along the channels, so the same hotspot runs hotter near the outlet.

**Solver checks.** Heat into the die equals heat into the water. The code reproduces an exact conduction solution with second-order convergence. Doubling the grid to 128 × 128 on eight overheating designs changed the peak by at most 0.09 K.

## Why the first model failed

The first model compressed whole temperature maps with a principal component analysis (PCA) and let a network predict the coefficients. It looked fine on average, with a map error of 0.6 K, but it nearly always underpredicted the peak.

The peak error was the same on training and validation data, 2.4 and 2.5 K, so more data would not have helped. The PCA alone reached 0.6 K when given exact coefficients. The weak step was the network: the hotspot moves, and fixed map shapes need dozens of accurate coefficients to follow it.

## What changed

The final model predicts one cell at a time. Each cell is described by its distance from the hotspot, the thermal resistance above it and the water temperature there. A simple heat balance gives a first estimate, and the network learns how much of the hotspot spreads sideways.

I also added 800 training designs near the limit, because only about 3% of the original samples overheat. On validation data the new description brought most of the gain: the near-limit peak error was 0.22 K without the extra designs and 0.21 K with them.

## Results

| Test designs | First model | Final model |
|---|---|---|
| General set (400), mean peak error | 2.50 K | 0.18 K |
| Near the limit (300), mean peak error | 4.67 K | 0.23 K |
| Largest peak error, both sets | 16.1 K | 1.9 K |
| Overheating missed | 50 of 69 | 2 of 69 |
| Missed with a safety margin | 0 of 69 (10.8 K margin) | 0 of 69 (0.5 K margin) |
| Safe designs rejected with that margin | 88 of 631 | 5 of 631 |

![Predicted against solved peak temperature for both models](/assets/chip/parity.png)
*Each dot is one test design. Dots in the lower right box overheat in the solver but look safe to the model.*

The margins come from validation data and cover 99% of the underpredictions there. A margin lowers the risk of a miss but does not remove it. I set the models and margins before opening the test sets.

## Using it: how much water flow is enough?

I gave 400 chips the strongest hotspot in the range, 300 W/cm², with random warp, tilt and hotspot position. The final model then scanned ten flow rates and four TIM conductivities. That is 16,000 temperature maps, about 2 minutes of computing on one core instead of about 2 hours with the solver.

![Share of chips rejected and pumping power against water flow](/assets/chip/flow.png)
*Left: chips whose predicted peak passes the limit minus the margin. Right: ideal pumping power for the channels alone.*

| TIM conductivity | Rejected at 1 L/min (0.29 W) | Rejected at 2 L/min (1.17 W) | Lowest scanned flow with at most 5% rejected |
|---|---|---|---|
| 2 W/m·K | 99% | 73% | none up to 2 L/min |
| 2.5 W/m·K | 22% | 10% | none up to 2 L/min |
| 3 W/m·K | 3.5% | 0.5% | 1 L/min |
| 4 W/m·K | 0% | 0% | 0.5 L/min (0.07 W) |

**A better TIM does more than a bigger pump.** Doubling the flow from 1 to 2 L/min takes four times the pumping power and lowers the peak by about 2.8 K. Raising the TIM conductivity from 2.5 to 3 W/m·K at 1 L/min lowers it by about 4.9 K. The entrance effect narrows this gap (see Limits).

**Check with the solver.** For 80 chips that flow can save, the model proposed the lowest safe flow. The solver confirmed 79 of them. The last one passed the limit by 0.2 K. The proposed flow was typically 5 to 8% above the true minimum, which is the price of the margin.

## Limits

- Everything is compared with my own solver. There is no experiment.
- The model is valid only inside the ranges above, with one hotspot of fixed width.
- The heat transfer coefficient assumes fully developed laminar flow, but the thermal entrance region covers most of the channel at these flow rates. With a textbook entrance estimate the median peak at 1 L/min falls by 2.6 K, and doubling the flow lowers it by 4.1 K instead of 2.7 K (24 chips). The better TIM still does more, but by a smaller gap.
- Contact resistance and heat spreading in the cold plate base are not included. Pumping power leaves out manifolds, tubing and pump efficiency.

## Next steps

1. Put the entrance region into the solver and retrain, so the flow study no longer needs that correction.
2. Test designs with more than one hotspot.

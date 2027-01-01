---
layout: project
title: "W/Cu Thermal Expansion Mismatch - 2026 Fall"
permalink: /projects/wcu-joint/
lang: ko
---

[← Back to home](/)

# W/Cu Thermal Expansion Mismatch - 2026 Fall

**핵융합 다이버터 모노블록의 W/Cu 접합 기술: 제조 한계와 신뢰성 확보**

Course: Mechanical Fusion Fabrication Process Design (기계융합제조공정설계)<br>
*개인 텀 리포트와 수업 발표, 2026년 11월*

*In English: a term report and class talk on the thermal expansion mismatch between tungsten and copper in fusion divertor monoblocks. A hand calculation shows that the copper interlayer yields during manufacturing, before any plasma load. I proposed low-temperature copper sintering to reduce the mismatch strain and listed what would have to be tested.*

방열을 위해 택한 구리가 오히려 접합 문제의 원인이 된다는 점이 흥미로웠다. 냉각 설계도 결국 제조가 가능해야 의미가 있으므로 제조 측면에서 이 문제를 살펴보았다.

- 열팽창 불일치 변형률은 **약 0.52%로, 무산소동 탄성 한계의 약 9.5배**이다. 중간층은 제조가 끝난 시점에 이미 소성변형을 겪은 상태이다.
- 280 °C 저온 구리 소결 접합을 제안하였다. 변형률 불일치는 0.32%로 약 40% 작아진다 (본인 계산).

## 발표 자료

*전체 19쪽에서 논문 그림을 옮겨 쓴 쪽은 빼고 골랐다. 누르면 크게 볼 수 있다.*

<style>
.slides { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px 16px; margin: 0 0 24px; }
.slides figure { margin: 0; }
.slides img { width: 100%; border: 1px solid #d8d8d8; border-radius: 4px; box-sizing: border-box; }
.slides figcaption { margin-top: 6px; font-size: 13px; line-height: 1.4; }
</style>

<div class="slides">
<figure><a href="/assets/wcu/slide-01.png" target="_blank"><img src="/assets/wcu/slide-01.png" alt="Slide 1, Title" loading="lazy"></a><figcaption>Title</figcaption></figure>
<figure><a href="/assets/wcu/slide-05.png" target="_blank"><img src="/assets/wcu/slide-05.png" alt="Slide 5, 01. Background: Why join W and Cu?" loading="lazy"></a><figcaption>01. Background: Why join W and Cu?</figcaption></figure>
<figure><a href="/assets/wcu/slide-09.png" target="_blank"><img src="/assets/wcu/slide-09.png" alt="Slide 9, 02. Failure Mechanism: Cause ① Manufacturing" loading="lazy"></a><figcaption>02. Failure Mechanism: Cause ① Manufacturing</figcaption></figure>
<figure><a href="/assets/wcu/slide-10.png" target="_blank"><img src="/assets/wcu/slide-10.png" alt="Slide 10, 02. Failure Mechanism: Cause ① Thermal Mismatch Strain" loading="lazy"></a><figcaption>02. Failure Mechanism: Cause ① Thermal Mismatch Strain</figcaption></figure>
<figure><a href="/assets/wcu/slide-12.png" target="_blank"><img src="/assets/wcu/slide-12.png" alt="Slide 12, 03. Solutions: Joining process" loading="lazy"></a><figcaption>03. Solutions: Joining process</figcaption></figure>
<figure><a href="/assets/wcu/slide-17.png" target="_blank"><img src="/assets/wcu/slide-17.png" alt="Slide 17, 04. Proposal: Expected effect" loading="lazy"></a><figcaption>04. Proposal: Expected effect</figcaption></figure>
<figure><a href="/assets/wcu/slide-18.png" target="_blank"><img src="/assets/wcu/slide-18.png" alt="Slide 18, 04. Proposal: Limitation &amp; Next Step" loading="lazy"></a><figcaption>04. Proposal: Limitation &amp; Next Step</figcaption></figure>
<figure><a href="/assets/wcu/slide-19.png" target="_blank"><img src="/assets/wcu/slide-19.png" alt="Slide 19, Appendix: References" loading="lazy"></a><figcaption>Appendix: References</figcaption></figure>
</div>

**발표 후 추가한 검토 (2026년 12월)**

- 40% 감소는 W/Cu 접합 자체를 280 °C에서 할 때만 성립한다. 무산소동을 텅스텐 구멍에 먼저 주조하는 공정이라면 그때 생긴 불일치는 그대로 남는다.
- 휠 수 있는 구조에서는 같은 불일치가 휨으로 나타난다. 휜 칩의 냉각은 [Warped Chip Cooling](/projects/chip-cooling/)에서 따로 다뤘다.

*문헌 조사와 손계산으로 한 과제이며, 실험이나 유한요소해석은 하지 않았다.*

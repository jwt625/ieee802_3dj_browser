# Refined Test Points for 400 Gb/s CPC AI Use Cases

## Page 1

Refined Test Points for 400 Gb/s CPC AI Use Cases

Richard Mellitz, Brandon Gore, Adam Gregory, Steve Krooswyk

Affiliations: Samtec

IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment Meeting, 23 Oct 2025

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment

## Page 2

Agenda

❑Purpose
❑Test Point Terminology
❑S-parameter Package Requirements
❑New Test Point Recommendation
❑Summary

IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment 2

## Page 3

Purpose

Propose the refinement of test points for 400 Gb/s signaling in the
context of CPC (Co-Package-Connector) modeling for AI use cases. The
focus is on improving signal integrity modeling by redefining test point
locations to better represent package effects.

IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment 3

## Page 4

Terminology

 The following terminology has been used for the 200Gb/s backplane.
 • Tp0d →TP0→TP5 → Tp5d
 • Some of these test points may be not practically measurable but are
 convenient for cascading S-parameter models which are used when
 computing COM (channel operating margin).

 Device termination connector connector Device termination

 Tp5dTp0d Package Package

 PCB PCB Tp0
 Tp5

 Package Channel Package
 Tp0d Tp0 Tp5 Tp5d
 [S] [S] [S]

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment 4

## Page 5

Requirements for Cascaded Modeling for
400 Gb/s Package Interfaces

 ❑Objective: Ensure S-parameter models can be reliably cascaded
 across the full signal path.
 ❑Ideal Conditions:
 • VSWR (voltage standing wave ratio) should be below 2 up to the
 reference receive filter frequency.
 • Return loss should be better than 10 dB.
 ❑Risks:
 • VSWR above 3 can break cascade assumptions for cascaded modeling
 accuracy due to increased signal loss and bores site radiation—
 especially from isolated structures like vias.
 • This applies to measurements and simulation of packages as well.
 ❑Current Challenge:
 • Existing package models are reasonable up to 70 GHz, which supports
 200 Gb/s PAM4.
 • 400 Gb/s capacity requires models with low VSWR to at least 80 GHz
 to ensure the S-parameters can be cascaded accurately.
 ❑Recommendation:
 • Relocate test points Tp0 and Tp5 to regions with low reflection (VSWR
 < 2 dB) to enable effective cascade modeling at 400 Gb/s.

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment 5

## Page 6

New Test Point Recommendation for CPC
 Modeling to Support 400 Gb/s

 CPC CPC

TP0d TP5d

 Device Device
 termination termination

 Package Package

 TP0p TP5p

 ❑Tp0p and Tp5p are TEM-mode reference planes with Tp0d or Tp5d
 minimal modal discontinuities. Device
 COM Package model termination ❑Their placement avoids ephemeral features, making them
 suitable for generating S-parameters that support cascade
 package modeling.
 ❑This enables clear separation of package effects in 400
 Gb/s COM analysis. Tp0p or Tp5p

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment 6

## Page 7

Summary

❑Recommend that channel models span from Tp0p to Tp5p,
 representing the full signal path across the CPC interface.
❑Recommend that package models cover the regions from Tp0d to
 Tp0p and Tp5d to Tp5p, isolating the effects of the package.
❑This separation enables comprehensive modeling of package-
 induced signal integrity impacts for 400 Gb/s COM analysis.

IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment 7

## Page 8

Thank You!

IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI Assessment

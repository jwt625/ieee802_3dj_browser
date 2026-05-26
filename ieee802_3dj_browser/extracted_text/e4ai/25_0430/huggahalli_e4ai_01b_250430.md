# 448G Scenarios in Scale-up Optics

## Page 1

448G Scenarios in AI Scale-up Optics
IEEE New Ethernet Applications Ad Hoc

4/30/2025

Ram Huggahalli
Principal Hardware Engineer, Optical Technologies Pathfinding

Microsoft
Azure Hardware Systems and Infrastructure

## Page 2

Key Messages

• AI Scale-up bandwidth target range: 50-100+ Tbps per accelerator package
 • Such high bandwidths demand very low cost, low power and highly reliable interconnect solutions
 • Package complexity and bandwidth density are challenges with 224G at these targets

• Reach targets depends on what accelerators are connected to

• Possible scale-up optimization: XSR and VSR focused 448G
 • Combine with optical for reach
 • LR and other reach points remain interesting but are prone to complexity and cost (overlap optical solutions)

## Page 3

448G and Scale-up Challenges

Targets are general guidance for technology innovation – not product specific

 Metric Units Targets 400G

 Reach Meters > 20 400G optical delivers reach ✓

 Bandwidth per AI SoC Tbps / dir 100+ 400G directly helps increase bandwidth ✓

 Round-trip latency ns < 500 400G FEC will likely have greater latency ?

 ASIC Bandwidth Density Tbps / mm (Tx + Rx) > 4 400G helps but package design still complex ?
 Challenges
 Energy Efficiency pJ/b < 4 Unrealistic for 400G optical? ?

 BER Error bits / Total bits < 10-12 Pre FEC BER too high for memory expansion ?

 Ethernet TEF October 2024: AI Datacenters and their Diverse Network Requirements – Ram Huggahalli, Microsoft

 Anticipate optical technologies to be a critical part of a scale-up system

## Page 4

Optical Technology Spectrum & Problem Statement

 Fast and Narrow Slow and Wide Slower and Wide

 100/200/400G optical 32 to 128G optical 4 to 32G optical
 PAM4+ SerDes Primarily NRZ NRZ
 1 to 4 λs 4 to 16 λs (potentially more) 1 λs, 100s of fibers/module
 IEEE DR and FR4 standards No standard No standard
 External Modulation External Modulation Direct Modulation

 Future technologies Scale-up Baseline
 Interop expectations?Aligned to current standards Which combination of {Data Rate, λs, Fibers}?
 Which industry forums and when? Evolution to 448G Other attributes (reach, BER…)?

## Page 5

Where do we go beyond 224G?

 Optical Interconnect Bandwidth Density vs. Energy per Bit
 5.0
 4.5 Advanced Package OpticalTx+Rx) Integration
- 4.0 448G PAM4+ for Electrical and Optical
 USR Electricals
 3.5 XSR and VSR Electricals with Retimed Optics
 Slow-Wide for Electrical and Optical
 3.0(Tbps/mm
 2.5
 2.0 Standard Package Optical IntegrationDensity 224G PAM4 for Electrical and Optical
 1.5 XSR Electricals
 XSR and LR Electricals with Linear Optics
 Slow-Wide for Electrical 1.0Bandwidth 0.5
 0.0
 0.0 1.0 2.0 3.0 4.0 5.0 6.0 7.0 8.0 9.0 10.0

 Energy per Bit: pJ/b

## Page 6

AI Scale-up: Accelerator Interfaces

 Use cases can be simplified
 Memory
 Expansion / to ‘reach’ scenarios
 Host CPU Pooling Scale-up Scale-out

 HBM HBM HBM HBM

 … … … … … … …… Accelerator Compute and IO Die(s) Accelerator Compute and IO Die(s)

 HBM HBM HBM HBM

 Host CPU Memory Scale-up Scale-out
 Expansion / • Assume uniform approach at the XPU electrical interface
 Pooling • Product implementations may always create exceptions
 • For example, Host CPU interface may still be PCIe-aligned

## Page 7

Reach Scenarios

 Common electrical interface but several # Scenarios Baseline (224G) Future with 448G
 channel implementations possible

 Intra-Server Tray to 1 224G Electrical only 448G Electrical only adjacent accelerators

 HBM HBM 224G Electrical with 448G Electrical with Intra-Rack to accelerators, 2 backplane connectors and backplane connectors and switch or memory ASICs cables cables

 … … 224G Electrical with …… Intra-Rack to accelerators Accelerator Compute and IO Die(s) backplane connectors and 3 or switch ASICs with 448G Electrical and Optical cables. Retimers in switch retimers platforms or as AECs.

 HBM HBM Inter-Rack (multi-rack Scale-up currently limited to 448G Electrical and Optical 4 scale-up pods) reach achievable by Cu.

 5 Inter-Rack (scale-out) 224G Electrical and Optical 448G Electrical and Optical

## Page 8

Intra-Rack LR / MR Connectivity without Retimers

 Accelerator to Accelerator or Switch via Backplane

 448G 448G Accelerator ASIC Accelerator ASIC
 Interposer Interposer CPC
 Backplane Backplane Organic Substrate Organic Substrate
 NPC NPC Connector CPC Connector
 Main PCB / Board IO Board Main PCB / Board IO Board

 448G Accelerator ASIC 448G Accelerator ASIC
 Interposer Interposer CPC
 Backplane Backplane Organic Substrate Organic Substrate
 NPC NPC Connector CPC Connector
 Main PCB / Board IO Board Main PCB / Board IO Board

 Near-Packaged Copper Connectors Co-Packaged Copper Connectors

 Most challenging scenarios for 448G. Mitigating cost of backplane and retimers is important.
 These scenarios overlap with optical applications.

## Page 9

Intra-Server VSR Connectivity

 Direct Accelerator to Accelerator Accelerator to Off-Package Optical Modules (OBO or FPP)

 Accelerator ASIC 448G Accelerator ASIC 448G
 Accelerator ASIC Interposer Interposer
 Interposer
 Organic Substrate Organic Substrate
 NPC NPC Organic Substrate NPC NPC Optical Module
 Main PCB / Board Main PCB / Board
 Main PCB / Board IO Board

 Near-Packaged Copper Connectors Near-Packaged Copper Connectors

 448G
 448G
 Accelerator ASIC Accelerator ASIC Accelerator ASIC
 Interposer CPC CPC Interposer Interposer CPC
 Organic Substrate Organic Substrate Organic Substrate CPC Optical Module
 Main PCB / Board Main PCB / Board Main PCB / Board IO Board

 Co-Packaged Copper Connectors Co-Packaged Copper Connectors

## Page 10

Intra-Package XSR Connectivity and CPO

 448G
 Fast-Narrow or
 Slow-Wide
 Other accelerators optical options Accelerator ASIC
 Scale-up switches
 Interposer CPO
 Scale-out switches
 Organic Substrate

 Main PCB / Board

## Page 11

Conclusions / Discussion

 Electrical OpticalOption Possible Approach Interface Interface

 1 448G - VSR electrical. Accelerator-Accelerator direct connection.

 2 448G 448G XSR and VSR electrical focus. Avoids electrical retimers. Switch platform with all optical connections.

 3 448G Slow-Wide XSR and VSR electrical focus. Permits combinations of 1, 2 and 3. Same approach as #2.

 4 Slow-Wide 448G USR and XSR electrical focus. Minimizes ASIC-side IO power. Minimizes fiber count.

 USR and XSR electrical focus. Precludes #1 – optimized towards all optics. Interoperability requires 5 Slow-Wide Slow-Wide co-existence with #3. All ASIC electrical interfaces may not align to Slow-Wide electrical.

 • 448G electrical interface focus areas: XSR and VSR.
 • 448G optical interface pertinent for interoperability if there is no convergence on slow-wide approaches.
 • Encourage LR and MR explorations with 448G noting that optical options will become competitive at this
 reach and beyond.

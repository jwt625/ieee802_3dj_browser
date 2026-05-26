# Aug 2025 Progress Update – Moving Towards Multiple CFIs

## Page 1

IEEE 802.3 NEA
 “802.3 Ethernet for AI” Assessment –
 Aug 2025 Progress Update –
 Moving Towards 400 Gb/s based CFIs

 John D’Ambrosia, Futurewei, U.S. Subsidiary of Huawei
 Kent Lusted, Synopsys
 Mark Nowell, Cisco

 19 August 2025

19 August 2025 Overview - IEEE 802.3 "Ethernet for AI" Assessment 1

## Page 2

AI Datacenter Network Hierarchy

 2

## Page 3

Incubation (E4AI) topics so far

 We’ve had some excellent contributions so far:
 • Market projections
 • Market applications (End users, SDOs)
 • 400 Gb/s electrical feasibility (channels, connectors, analysis & COM)
 • 400 Gb/s optical feasibility and analysis
 • Coding proposals

 3

## Page 4

Progress Update –
Electrical & Optical 400 Gb/s
Signaling

19 August 2025 Overview - IEEE 802.3 "Ethernet for AI" Assessment 4

## Page 5

Current State of 400 G/lane Electrical

Channel contributions and analysis provided inputs on modulation options
for electrical links (C2C, C2M, CR)
 ●josephson_e4ai_01a_250430.pdf
 ●tracy_e4ai_01_250430.pdf
 ●shah_e4ai_01a_250430.pdf
 ●gore_e4ai_01a_250529.pdf
 ●cirit_e4ai_01a_250529.pdf
 ●carusone_e4ai_01a_250529.pdf
 ●graumann_e4ai_01a_250529.pdf

For the currently available channel and package models, popular
modulations are PAM6, PAM8 (in various flavors)
 ●Fewer contributions on PAM4 and bi-directional

 5

## Page 6

Familiar Themes in Electrical

Many contributions use co-packaged-copper (CPC) for electrical
interfaces
●C2M hosts with 300-400mm cables to connector
 ●Passive copper with ~1m cable
●C2C with 120-500mm cable
Connectors are a big performance lever
●Same familiar design or “new approach”
COM code is a common tool for analysis
 ●Parameter value discussion over email reflector. no
 agreement on values

 6

## Page 7

Less Familiar Electrical

Passive interconnect will have limited reach
 ●Consider ACC, AEC, AOC….

Optics could also be implemented as CPO, a different chip-to-optics
channel

Improve resiliency of multi-lane links with lane degrade

Some interest in “EEE” feature as a way to move power around at the
rack/pod level

 7

## Page 8

Current state 400 Gb/s optical signaling

Three focused optical presentations so far in E4AI ad hoc:
 ●yu_e4ai_01_250327
 ○raising multi-core fiber as a future channel to consider - led to ITU liaison
 ●johnson_e4ai_01a_250227
 ○Simulation analysis of different modulations PAM4/6/8
 ○SNR penalty of PAM6 vs PAM4 outweighs the potential advantages of lower
 baud rate of PAM6 such as CD penalty
 ● xu_e4ai_01a_250624
 ○experimental analysis of PAM4/6/8 modulation
 ○useful for demonstration of technical feasibility
 ○investigation of coding approaches to offset SNR penalty
 ○“should consider both of electrical and optical link working together to guarantee
 feasibility”

 8

## Page 9

Consideration of optical and electrical

As discussed, the early 400 Gb/s market is focused on optimizing for radix.
 ●P802.3dj architecture optimizes latency for the wider lane interfaces.
 ●Given latency sensitivity for scale-up applications, this should be
 assessed for 400Gb/s per lane specifications
 ○this is a logic/electrical/optical consideration to optimize
 ●Defining 400 Gb/s optical alone?
 ○Use 200 Gb/s electrical (this is the classic cadence)
 ○However, for the AI application this does not improve network radix
 ○Additional (inner) FEC to compensate for 400G optical then increases
 latency
 ●At this stage, encourage full link optimization to be a consideration, not
 optical or electrical in isolation

 9

## Page 10

E&O Summary and Contribution topics

Summary: More contributions encouraged. Optics, logic and electrical shouldn’t be assumed to
be decoupled at this point in the analysis.

Contributions sought:
 • Study group pre-work: Objectives, Market, Econ. & Tech Feasibility
 • PAM 4/6/8 modulation investigations (electrical, optical)
 • Technical feasibility demonstrations
 • Optical / logic / electrical coding/FEC optimizations. e.g. latency trade-offs (single-lane vs
 multi-lane)
 • Co-existence and impact of different modulations between optical & electrical
 • Implementation considerations:
 • Chip to optics channels (pluggable, CPO)
 • Co-packaged optics
 • Early application market needs for PHYs (shorter reaches, single lane (per fiber aka DR),
 passive/active copper cables)
 • Considerations for back-end networks vs. front-end network: e.g. FLR requirements

 10

## Page 11

Progress Update –
3.2 TbE

19 August 2025 Overview - IEEE 802.3 "Ethernet for AI" Assessment 11

## Page 12

Moving Forward towards 3.2 TbE

 ● AI Networks increasing bandwidth
 pressure 1 -
 ○ AI scaling with Ethernet fabrics
 - for 2010 - 2025 - Training
 compute requirements rising at
 4.7x/yr
 ○ Need “Capability to reach
 multilane to 3.2Tb/s
 (eventually)”

 Next Speeds Ethernet Trend Forecast 1. Liaison from OCP -
 based on Front-end (Ethernet) Networks https://www.ieee802.org/3/minutes/may25/incoming/OCP_E4AI_Vision_v02.pdf

 12

## Page 13

Introduction

• Future bandwidth requirements 1
 • Front-end - 1x
 • Backend Scale-out - 10x
 • Backend Scale-up - 100x

 1. Alan Weckel, 650 Group, “AI Networking: What
 do scaleup and scaleout really mean for
 networking demand,” 27 Mar 2025,
 https://www.ieee802.org/3/ad_hoc/E4AI/public/25 ● Source: Sameh Boujelbene, Dell’Oro AI Networks for AI _0327/weckel_e4ai_01_250327.pdf.
 Workloads Report, 2025
 ● Back-end includes scale-out only, excluding scale-up
 ● Back-end includes both Ethernet and InfiniBand

 19 August 2025 Overview - IEEE 802.3 "Ethernet for AI" Assessment 13

## Page 14

3.2 Tbps Port Shipments 1

 Scaleout

 • 2027-2030: 204.8 Tbps switch ASIC size –
 • 1.6T / 3.2T Leaf Port Speed / 3.2 Tbps Spine /
 Core Port Speed
 • A 3.2 Tb/s port can support lower rates of Ethernet
 or 3.2 TbE – this is an implementation choice!

1. Alan Weckel, 650 Group, “AI Networking: What do scaleup and scaleout really
 mean for networking demand,” 27 Mar 2025,
 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0327/weckel_e4ai_01_250
 327.pdf.

 14

## Page 15

Switch Port Speed Transition (100 Gb/s+)

● Source: Sameh Boujelbene, Dell’Oro AI Networks for AI Workloads Report, 2025
● Back-end includes scale-out only, excluding scale-up
● Back-end includes both Ethernet and InfiniBand

 15

## Page 16

Going Forward

 16

## Page 17

Review - Past Project Timeline Comparisons

General Observations
 • New MAC (Ethernet rates) projects
 • Longer duration: (SG / Baseline selection / TF Draft)
 • Targets more PMDs
 • Projects not developing new signaling took ½ the time in TF Draft development
 • PHY projects (except 802.3ck due to COVID) took significantly less time than new MAC rate projects
 • To enable rapid progress –
 • Focus on consensus building / market education
 • Drive prioritization of what has to happen first and what can happen later

 17

## Page 18

Moving Forward in IEEE 802.3

 NEA (E4AI Assessment) – Consensus / Incubation - Ongoing stakeholder input

 Effort #1 Baseline SG TF Draft(Kent & Mark) Adoption

 Effort #2 Baseline SG TF Draft (John) Adoption 4 – 8 mos

 * Each new project will potentially build on the previous project(s).
 802.3 has the “Ethernet for AI” NEA effort which will sustain Additional incubation across many of these distinct Task Force projects to
 Efforts encourage a fast-follow cadence.

 18

## Page 19

Summary - Bandwidth Solution Requirements

 • Back-end “Scale-up”: priority - high radix

 • Back-end “Scale-out”:
 • 3.2 TbE MAC interface and PHYs, as well lower Ethernet rate PHYs
 • Leverage 400 Gb/s signaling (copper/IMDD optical)
 • Leverage coherent signaling

 • Front-end - traditional Ethernet
 • Fill out next generation families based on 400 Gb/s signaling
 • 400 GbE / 800 GbE /1.6 TbE / 3.2 TbE
 • Others to be identified -
 • Longer optical reach beyond IMDD capabilities?
 • Different cabling options (LPO/ ½ retimed, etc) ?
 • MMF?

 19

## Page 20

Call for contributions

 The E4AI ad hoc gives us an opportunity to review contributions which will
 accelerate the development of CFIs and build consensus. To enable a
 quick Study Group, work done here will definitely help towards that goal.

 Some potential topics were shown on Slide 10 as well as elsewhere in this
 presentation. This was not intended to be a limiting list.

 20

## Page 21

THANKS

19 August 2025 Overview - IEEE 802.3 "Ethernet for AI" Assessment 21

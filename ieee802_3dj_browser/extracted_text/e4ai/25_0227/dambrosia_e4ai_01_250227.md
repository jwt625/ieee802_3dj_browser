# Going Forward

## Page 1

IEEE 802.3 NEA Ad hoc
 “802.3 Ethernet for AI” Assessment”

 Going Forward

 John D’Ambrosia
 Futurewei, U.S. Subsidiary of Huawei
 27 February 2025
 Electronic Meeting

27 Feb 2025 IEEE 802.3 NEA Ad hoc - E4AI Assessment 1

## Page 2

Introduction

• Proposal: Assessment of “802.3 Ethernet Interconnect for AI” with an emphasis on >200
 Gb/s signaling per lane
• Potential topics
 • Market Potential
 • AI Networks & Performance Requirements
 • What AI interconnects are target interconnects for Ethernet
 • Priorities
 • Exploring Technical Feasibility
 • Others…..
• Proposed Output
 • Records of meetings (Minutes & Presentations)
 • Consensus Presentation summarizing findings
• Reminder – Consensus is the limiting factor to how fast any effort
 will progress.

27 Feb 2025 IEEE 802.3 NEA Ad hoc - E4AI Assessment 2

## Page 3

What are AI Networks?

 • The key takeaway - there are
 three types of networks for AI:
 • Front-end / traditional
 Ethernet
 • Back-end networks
 • Scale-up
 • Scale-out
 • More detailed network
 topology diagrams might be
 helpful to identifying
 interconnect needs

 Source: Ultra Ethernet Consortium

27 Feb 2025 IEEE 802.3 NEA Ad hoc - E4AI Assessment 3

## Page 4

Bandwidth Requirements in AI Networks

 • Source: Dell’Oro AI Networks for AI Workloads Report
 • Includes both Ethernet and InfiniBand
 • Excludes Scale-up

27 Feb 2025 IEEE 802.3 NEA Ad hoc - E4AI Assessment 4

## Page 5

What are the Target Interconnects?

 Backplane SMF SMF SMF SMF SMF AUI Cu Cable (+cabled 500m 2km 10km 20km 40km (C2C / C2M) (CR) backplanes) (PSM / WDM) (PSM / WDM) (WDM/COH) (COH) (COH)

Front –End X X X X X X X X

Backend Scale-up ? ? ? ? ? ? ? ?

Backend Scale-out ? ? ? ? ? ? ? ?

• Front-end networks leverage IEEE 802.3 Ethernet.
 • Assumption- IEEE P802.3dj objectives are starting point
 • Additional needs?

• Backend network requirements? Similar to Front-End?

• Input needed

Identify latency performance requirements for each network

 27 Feb 2025 IEEE 802.3 NEA Ad hoc – E4AI Assessment 5

## Page 6

Another Perspective

 Backplane SMF SMF SMF SMF SMF AUI Cu Cable (+cabled 500m 2km 10km 20km 40km (C2C / C2M) (CR) backplanes) (PSM / WDM) (PSM / WDM) (WDM/COH) (COH) (COH)

Front –End X X ? ? ? ? ? ?

Backend Scale-up X X ? ? ? ? ? ?

Backend Scale-out X X ? ? ? ? ? ?

 “Inside the box “Box-to-box interconnect”
 interconnect”
• Front-end networks leverage IEEE 802.3 Ethernet. Additional needs?
• Assumed that all networks will need “inside the box interconnect”
• What are the box-to-box interconnect requirements for each network?
• Phased Approach?

• Identify latency performance requirements for each network

 27 Feb 2025 IEEE 802.3 NEA Ad hoc – E4AI Assessment 6

## Page 7

What lane rate / Ethernet rates are being targeted?

 • What is approach to target
 lane rate –
 • Supports prior Ethernet
 rates?
 • Supports interconnect
 capacity?
 • What Ethernet rates need to
 be supported?
 • Radix (and existing
 Ethernet rates) – 1, 2, 4
 lanes (400/800/1600G)
 • Fat pipe (new Ethernet
 rate) - - 8 lanes (3.2T)

27 Feb 2025 IEEE 802.3 NEA Ad hoc - E4AI Assessment 7

## Page 8

Considering the Issues (In My Opinion)

 Assumptions Based on P802.3dj Questions to ask going forward
Target Objectives IEEE 802.3 can handle projects with significant number of 1. What are the objectives of each AI network?
 objectives 2. Should IEEE 802.3 prioritize objectives based on
 nearest term needs?
Ethernet Interconnects The same kinds of interconnects can be made to work, Are new interconnect approaches necessary?
 adjusted for rate of signaling.
 Examples -
 • Pluggable modules can still work
 • Passive copper cables are viable
Signaling Rate For the past 10 years Ethernet has effectively doubled the Can doubling the effective data rate be done or should lane
 signaling lane rate with each generation - 400 Gb/s is the rates be optimized on a per lane capability basis?
 next data rate on that path
Interface / PHY widths x1, x2, x4, x8, x16 If lane rate is not doubled – is it ok to consider different
 interface widths?

Modulation Approach 1. Electrical interfaces / PHYs are based on the same One modulation approach for all target interconnects or
 modulation choose the optimal modulation approach for each target
 2. Electrical interfaces / PHYs and optical IMDD PHYs objective?
 based on the same modulation
FEC Scheme FEC schemes / codes optimized for groupings of interfaces 1. Different FEC schemes / codes for different groupings?
 / PHYs 2. Different FEC schemes / codes for similar PHY
 objectives for different AI Networks?

 27 Feb 2025 IEEE 802.3 NEA Ad hoc - E4AI Assessment 8

## Page 9

Going Forward

• Identify target objectives
 • “Inside the box” interconnect seems reasonable to assume?
 • What are the box-to-box interconnect needs and reaches?
• Agreement on target lane / Ethernet rates?
 • 400 Gb/s effective data throughput per lane?
 • Support for existing Ethernet rates?
 • Is 3.2 TbE (400G x 8 lanes) needed?

• Contributions are needed to address these issues.
 • Input from other organizations – OCP? UEC? UALink? OIF? SFF/SNIA?

• Available channel data would help begin analysis of modulation / FEC

27 Feb 2025 IEEE 802.3 NEA Ad hoc - E4AI Assessment 9

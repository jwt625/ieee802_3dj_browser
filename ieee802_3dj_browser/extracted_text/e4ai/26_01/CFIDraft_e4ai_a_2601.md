# DRAFT: 400 Gbps per lane Signaling PHYs and Interfaces: Call for Interest (CFI) Consensus Building

## Page 1

Draft: 400 Gbps per lane
 PHYs and Interfaces
 Call for Interest (CFI) Consensus Building

 Kent Lusted, Synopsys
 Mark Nowell, Cisco

 IEEE 802.3 NEA E4AI, January 2025 1

## Page 2

Contributors

• John D’Ambrosia, Futurewei, US Subsidiary of Huawei
• Adam Healey, Broadcom
• Halil Cirit, Meta
• Rob Stone, Meta
• Matt Brown, Qualcomm
• Adee Ran, Cisco
• Alan Weckel, 650 Group
• David Ofelt, HPE
• Jose Castro, Panduit
• Baron Fung, Dell’Oro Group
• Sameh Boujelbene, Dell’Oro Group

 2

## Page 3

Goal for Tonight

• To present the draft CFI presentation covering the “Market
 Need”, “Technical Feasibility”, and “Why Now?” of 400 Gb/s per
 lane PHYs and Interfaces
• To build consensus towards a March 2026 IEEE 802.3 Working
 Group request to form a study group
• We are NOT discussing specific implementations or objectives
 – these are just some of the reasons that we need a study
 group!
 • Feedback welcome on how to improve the CFI presentation deck

 IEEE 802.3 NEA E4AI, January 2025 3

## Page 4

Two Efforts Forming In the Pipeline

Focus of this
CFI

 >= 3.2 Tb Ethernet
 and PHYs not in
 Effort #1

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0819/dambrosia_e4ai_01_250819.pdf
 4 IEEE 802.3 NEA E4AI, January 2025

## Page 5

Objective

• Build consensus on starting a study group investigating a “400
 Gbps per lane Signaling PHYs and Interfaces” project
• We do not need to:
 • Fully explore the problem
 • Debate strengths and weaknesses of solutions
 • Choose a solution
 • Create a PAR or 5 Criteria or the SG objectives
 • Create a standard
• Anyone in the meeting may vote or speak

 IEEE 802.3 NEA E4AI, January 2025 5

## Page 6

Supporters

 IEEE 802.3 NEA E4AI, January 2025 6

## Page 7

Overview

To keep pace with the technology demands necessary to support the
projected growth in AI Infrastructure, 400 Gbps/lane data rate PHYs
need to be defined in IEEE 802.3

To explain this better and propose the formation of a new Study group
we plan to walk through the following material:

• Market Drivers
• Technical Feasibility
• Why Now? & Close
• Q&A (With panel)

 7

## Page 8

CFI Request

With the rapid adoption of Artificial Intelligence (AI) tools and technology,
there is a desire to use Ethernet in high-bandwidth, high-growth AI cluster
networks, as well as traditional front-end networks for server and switch
attachment. The Ethernet community must quickly respond to support the AI
network time-to-market requirements and use cases. A number of
technology improvements should be investigated to increase the per-lane
signaling rate of electrical and optical Ethernet interconnects for the radix-
optimized connectivity essential for communication between the high-
performance compute devices and intermediate network switch devices.
This call for interest is to initiate a Study Group to develop a Project
Authorization Request (PAR) and Criteria for Standards Development
(CSD) for Physical Layer specifications supporting existing Ethernet
rates using 400 Gbps-per-lane signaling for electrical interconnects as
well as optical interconnects with reaches of up to 500 meters.
https://ieee802.org/3/cfi/request_0326_1.html

 8

## Page 9

Market Need
Mark Nowell

 IEEE 802.3 NEA E4AI, January 2025 9

## Page 10

AI Explosion

 • The enormous growth of AI/ML is
 placing unprecedented demand on
 system interconnects and on
 scaling the bandwidth, specifically
 xPU-to-xPU (via switches) Source: Alan Weckel, EA’s TEF 2025, “Setting the stage for networking in an AI world”
 • Ethernet is uniquely positioned to be
 the building block of choice for AI/ML
 system interconnects
 • The scale of the deployments requires
 a robust ecosystem to support the
 volumes.
 • In networking, Ethernet wins due to its
 robust ecosystem and supply chain

 Source: Alan Weckel, EA’s TEF 2025, “Setting the stage for networking in an AI world”
“TEF 2025 presentations will be publicly available in early February 2026. Images in this IEEE 802.3 NEA, January 2025 10presentation are used with permission from the Ethernet Alliance and the respective
authors.”

## Page 11

Network Evolution
 Internet Other DC
 Storage
The network is evolving into distinct
 Leaf Leaf Border Leaf Border Leafnetworks with both common yet
unique needs

 Spine Spine Spine• Front-end is the classic data
 center switching network Front-end
 connecting servers, storage, Network
 Leaf Leaf Leaf Leaf internet, etc.
 Regular
 Servers• One of the “servers” can be a
 Scale out Switch Switch large AI cluster Cluster

 Switch Switch Switch Switch• An AI cluster is a set of compute
 Back-end resources (CPUs, GPUs, Node Node xPU Network accelerators) tied together by a Scale-Up Scale-Up
 Switch Switch ”back-end” network.
 • The entire cluster can be viewed as
 Source: David Ofelt, HPE a single server

 IEEE 802.3 NEA E4AI, January 2025 11

## Page 12

Looking Closer at the Backend Network

 Fat PipesFront-end Today’s Ethernet needed

 Switches Switches
Back-end Radix &
Scale-Out increased
 Switches Switches Switches Switches port
 Scale-up bandwidth switches

 Radix &
Back-end higher data
Scale-Up rate
 needed

 Accelerators
Based on AI Datacenters and their Diverse Network Requirements, Ram Huggahalli (Microsoft),
Ethernet Alliance TEF 2024, Oct 2024. IEEE 802.3 NEA E4AI, January 2025 12

## Page 13

Looking Forward

• AI back-end “scale-up” networks are driving
 higher signaling rates first
 • Followed by scale-out
 • Then front-end networks Projected relative growth of different
• Scale-up = high radix networks (relative to front-end)
 • Flat network, lots of one-lane and two-lane links Front-end 1x
• Copper excels due to low cost & power and high
 reliability, but the reach is limited and shrinking Back-end network (scale-out) 10x
• Optics have a growing footprint in scale-up Back-end network (scale-up) 100x
 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0327/weckel_e4ai_01_250327.pdf (and, of course, scale-out) to meet reach and
 cluster size requirements
 • Power optimized solutions, such as Co-packaged
 optics (CPO) implementations, are increasingly
 important

 IEEE 802.3 NEA E4AI, January 2025 13

## Page 14

Why Higher Data-Rate Physical Layers?

 • Compute devices and Switch
 devices are being driven to higher
 capacities
 • Beachfront density limits the
 number of lanes; thus, a higher
 rate per lane is required
 • Consistent with historical
 progression of Ethernet lane
 speeds for data center Source: Halil Cirit, EA’s TEF 2025, “Transitioning to 400G SerDes: Key Drivers and System Design Implications for Future AI
 Workloads” applications
 Wait for upcoming E4AI NEA session
 before finalizing graphic

“TEF 2025 presentations will be publicly available in early February 2026. Images in this IEEE 802.3 NEA E4AI, January 2025 14presentation are used with permission from the Ethernet Alliance and the respective
authors.”

## Page 15

Market Projections for 400 G/lane

 • Market analysis is predicting
 the market need for 400 Gb/s
 signaling starting in 2027

 • Driven by AI networks getting
 bigger and constraints at the
 Switch/GPU, the transition to
 400 G/lane technology is
 natural

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0327/weckel_e4ai_01_250327.pdf

 IEEE 802.3 NEA E4AI, January 2025 15

## Page 16

AI I/O Infrastructure: Both Electrical and
Optics

 Scale-out: Rack-to-rack• Current and future transitions None involve Copper, pluggables,
 and CPO Copper Fiber Scale-out: Inside-the-rack
 CPO• Copper dominates inside-the-
 rack connections today but
 shifts toward optics over time Scale-up: Rack-to-rack
• Rack-to-rack connections
 transition from pluggable to
 CPO Scale-up: Inside-the-rack
• Market requires both copper
 and optical PMDs @ 400G

 Source: https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0327/weckel_e4ai_01_250327.pdf
 Requirements for BOTH electrical and optical PMDs

 IEEE 802.3 NEA E4AI, January 2025 16

## Page 17

Many Consortia are Relying on Ethernet

 To support the breadth of AI applications, multiple organizations exist:

 Deliver an Ethernet based SUE and ESUN build on Ethernet by open, interoperable, high An open, high-bandwidth and introducing evolutionary performance, full- low latency interconnect enhancements that improve communications stack for connecting AI accelerators throughput, latency, and reliability to architecture (such as GPUs) and switches meet the demands of Scale-Up GPU
 connectivity.

 All are looking for IEEE 802.3 to define the
 Ethernet Physical Layer Specifications
 17

## Page 18

Summary: “Market need”

 • AI scale-up networks are the fastest growing segment and
 require 400 Gb/s lane rates
 • AI networks needs rapid development of the next physical
 layer data rate
 • Ecosystem dynamics are all pointing to Ethernet (and IEEE
 802.3 specifically) to provide the industry with these key
 building blocks
 • Initial market is for high radix solutions supporting both
 electrical and optical interfaces

 18

## Page 19

Technical Feasibility

 IEEE 802.3 NEA E4AI, January 2025 19

## Page 20

We have done this before…
1G → 10G → 25G → 50G → 100G → 200G

 20

## Page 21

Opening the Toolbox Again

 MAC

 RECONCILIATION
 Increase coding gain
 xMII Interleaving
 FEC schemes
 PCS / FEC
 Equalization
 PMA Encoding
 Modulation (e.g. M-PAM)
 PMD Higher performance components
 Lower loss packages
 Digital Signal Processing MDI

 MEDIUM In-box cables & co-packaging
 Lower loss cabling and fiber
 Enhanced & new connectors
 Improved impedance control

 IEEE 802.3 NEA E4AI, January 2025 21

## Page 22

SERDES Capability is the Enabler
 SERDES is a key enabler for every interface: optical (FPP, NPO,
 CPO), cable, connector, backplane, retimers, etc.

 In the past, we found new
 means to increase the per-
 lane signaling rate, including
 modulation, encoding, FEC

 Source: Adam Healey, EA’s TEF 2025, “Benefits and limitations of inner error-correcting codes for 400 Gb/s per lane electrical links”

“TEF 2025 presentations will be publicly available in early February 2026. Images in this IEEE 802.3 NEA E4AI, January 2025 22presentation are used with permission from the Ethernet Alliance and the respective
authors.”

## Page 23

SERDESSystem Architectures

 Traditional -
 • Broader mix of system PCB Traces
 architectures
 • PCB traces to front panel Co-Packaged
 Copper pluggable (FPP) CPC
 • Co-packaged copper to FPP
 • Near-Package Optics (NPO)
 Near Package EO • Co-Packaged Optics (CPO) Optics (NPO) In-Box Fiber
 • A variety of approaches
 depending on system
 Co-Packaged EO requirements & limitations Optics (CPO) In-Box Fiber
 • All need SERDES
 Newer Approaches

 IEEE 802.3 NEA E4AI, January 2025 23
June 2024 The Journey to 1.6 Terabit Ethernet

## Page 24

Copper Interconnect

• Numerous solutions for copper can be In-box cable (CPC)
 used to address the needs of the
 market Passive Cable
 • Passive:
 • Well known and well-established Retimer
 methodologies
 • AEC:
 • Comparable to a pluggable optical Active Electrical Cable (AEC)
 transceiver
 • ACC:
 • Not well specified across industry Redriver

 Type IC Reach Power
 Passive None
 Active Copper Cable (ACC)
 Active Electrical Cable (AEC) Retimer
 Active Copper Cable (ACC) Redriver

 IEEE 802.3 NEA E4AI, January 2025 24

## Page 25

Optics and Fiber

 Optics provides extended reach vs. copper, but with
 more overall power
 Single-lane optics and parallel single-mode provide
 the best support for high-radix scale-up (and some
 scale-out) networks
 • High bandwidth per fiber enables dense
 connectivity
 • Low dispersion from single-wavelength
 operation
 • Potential lower power through shared laser
 resources
 Source: Jose M Castro, EA’s TEF 2025, “Enabling Massive Scale-Out AI Networks with Ethernet and
 Optical Lane Breakouts” Minimal additional FEC beyond host FEC
 Aligned with industry directions (breakout,
 pluggables, CPO)
 Robust, mature ecosystem of components and
 technologies

“TEF 2025 presentations will be publicly available in early February 2026. Images in this IEEE 802.3 NEA E4AI, January 2025 25presentation are used with permission from the Ethernet Alliance and the respective
authors.”

## Page 26

FEC Schemes

 • Multiple FEC schemes are available
 for 400 G/lane

 https://www.ieee802.org/3/df/public/22_02/shrikhande_3df_01a_220203.pdf • Each type has distinct latency,
 coding-gain, and
 implementation-complexity tradeoffs
 that require detailed study
 • The diversity of options enables
 selecting the FEC scheme and
 associated architecture that best
 aligns with system-level
 performance, power, and
 interoperability requirements
 Source: Tony Chan Carusone, EA’s TEF 2025, “Channel-Aware Modulation and FEC Selection for
 400G+ Ethernet”
“TEF 2025 presentations will be publicly available in early February 2026. Images in this IEEE 802.3 NEA E4AI, January 2025 26presentation are used with permission from the Ethernet Alliance and the respective
authors.”

## Page 27

Work is Already Underway

 • Cable, Backplane and
 C2M, C2C channels

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0430/shah_e4ai_01a_250430.pdf • Active Cables
 • Connectors

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0430/tracy_e4ai_01_250430.pdf

 Source: Ashika Pandankeril Shaji, EA’s TEF 2025, “448G/lane Interconnects for AI:
 Channel Feasibility, Reach Extension, and Early Measurement Results”

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0327/kocsis_e4ai_01_250327.pdf

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0430/josephson_e4ai_01a_250430.pdf
“TEF 2025 presentations will be publicly available in early February 2026. Images in this IEEE 802.3 NEA E4AI, January 2025 27
presentation are used with permission from the Ethernet Alliance and the respective
authors.”

## Page 28

Underway… (2/3)

 • FEC
 Data here • Package
 • Encoding &
 Modulation
 • COM analysis

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_1023/he_e4ai_01_251023.pdf

 Source: Tony Chan Carusone, EA’s TEF 2025, “Channel-Aware Modulation and FEC
 Selection for 400G+ Ethernet” https://www.ieee802.org/3/ad_hoc/E4AI/public/25_1023/graumann_e4ai_01_251023.pdf 28
“TEF 2025 presentations will be publicly available in early February 2026. Images in this presentation are used with permission from
the Ethernet Alliance and the respective authors.”

## Page 29

Underway… (3/3)

 • Optics Analysis
 • Test & Measurement
 • Demos

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0529/calvin_e4ai_01a_250529.pdf

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0227/johnson_e4ai_01a_250227.pdf

 Source: Naim Ben-Hamida, EA’s TEF 2025, “Ethernet for AI: 448G technology for
 next gen networking”

 https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0819/fan_e4ai_01_250819.pdf IEEE 802.3 NEA E4AI, January 2025 29
“TEF 2025 presentations will be publicly available in early February 2026. Images in this presentation are used with permission from
the Ethernet Alliance and the respective authors.”

## Page 30

Summary: Technical Feasibility

 ●Technical feasibility is no longer the question — industry is
 already investing across SERDES, channels, connectors,
 modulation, FEC, packaging, etc.

●IEEE 802.3 must define the interoperable standard

●The work is already underway across industry
 ○IEEE 802.3 E4AI, EA TEF, SNIA, UEC, UALink, OCP ESUN, OIF
 (OIF 448G Framework Document)

 IEEE 802.3 NEA E4AI, January 2025 30

## Page 31

Why now?
Kent Lusted

 IEEE 802.3 NEA E4AI, January 2025 31

## Page 32

Growth & Bandwidth Needs

 ● AI scale-up networks need 400G/lane
 for xPU-XPU and flattest network
 ○ Scale-out and front-end networks will
 leverage this work
 ● XPU and Switch designs need higher
 Source: Alan Weckel, EA’s TEF 2025, “Setting the stage for networking in an AI world” speed interconnect to remain feasible
 ● Copper interfaces specs are needed to
 define SERDES capabilities and for low
 power
 ● Optics interface specs are needed to
 enable reach beyond copper at lowest
 power and cost

 Source: Baron Fung, EA’s TEF 2025, “XPUs and the Future of AI Connectivity”
 IEEE 802.3 NEA E4AI, January 2025 32
“TEF 2025 presentations will be publicly available in early February 2026. Images in this presentation are used with permission from
the Ethernet Alliance and the respective authors.”

## Page 33

Ethernet is the Choice

 ●Ethernet standards are the
 physical layer building blocks
 for AI networks
 ●Industry partners want to
 leverage Ethernet physical
 layer specs for broadly
 interoperable AI applications
 (scale-up and scale-out)
 Source: Sameh Boujelbene, Dell’Oro Group

“Ethernet is winning the race in AI back-end networks and was able to eclipse
InfiniBand in 2025.”, Sameh Boujelbene, Dell’Oro Group

 IEEE 802.3 NEA E4AI, January 2025 33

## Page 34

Why Now?

There is no current IEEE 802.3 standard effort for 400 Gbps/lane, yet hardware investment is already
underway
 • 400 Gbps/lane signaling is essential to support next-generation AI network architectures, including high-radix
 system designs and practical chip-package integration.
The industry increasingly depends on common, shared technology foundations that span multiple
applications, making standardized Ethernet PHYs even more valuable.
 • Timely standardization is key to preventing fragmentation and ensuring long-term multi-vendor interoperability
Ethernet’s widespread adoption provides immediate leverage of existing ecosystems, delivering
significant economies of scale for new signaling technologies
Continuing to extend Ethernet’s long-proven model of delivering scalable, interoperable physical-layer
solutions

 IEEE 802.3 NEA E4AI, January 2025 34

## Page 35

Summary

 • AI infrastructure demands capacity growth
 • Ethernet physical layer is the foundation for emerging networks (UALink,
 UEC, ESUN, etc)
 • Scale-up is the fastest growing and largest segment, followed by scale-
 out and front end
 • 400 Gbps/lane is essential to maintain practical switch and XPU designs
 • Evolution of known techniques plus advancing technology provide paths forward
 • Meeting time-to-market needs requires a focused Ethernet PHY project
 now
 • Additional PHY developments can follow in future efforts
 • Let’s form a Study Group in March 2026!!

 IEEE 802.3 NEA E4AI, January 2025 35

## Page 36

Supporters

 • Your name here

 IEEE 802.3 NEA E4AI, January 2025 36

## Page 37

Thank You!

 IEEE 802.3 NEA E4AI, January 2025 37

## Page 38

Straw Polls

Should a study group be formed to develop a PAR, CSD
responses, and objectives for “400 Gbps per lane Signaling
PHYs and Interfaces”?

If formed, will you participate in this Study Group?

Unique affiliations for those who indicated they’d participate (post
processed)

 IEEE 802.3 NEA E4AI, January 2025 38

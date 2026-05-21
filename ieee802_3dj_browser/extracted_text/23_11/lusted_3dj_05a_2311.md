# Proposal to adopt additional objectives to better support HPC/AI/ML applications – Part 1

## Page 1

Proposal to adopt additional
  objectives to better support
HPC/AI/ML applications - Part 1

                  Kent Lusted, Intel Corporation
                  David Ofelt, Juniper Networks

## Page 2

Supporters (of Part 1 and Part 2)


•  John Johnson, Broadcom                 •  Jamie Gaudette, Microsoft                 •  Craig Thompson, NVIDIA
•  Gary Nicholl, Cisco                         •  Cathy Huang, Intel                           •  Sam Sambasivan, AT&T
•   Jeff Maki, Juniper Networks              •  Sheng Zang, Broadcom                     •  David Chen, AOI
•   Zvi Rechtman, NVIDIA                     •  Vipul Bhatt, Coherent                       •   Eric Maniloff, Ciena
•  Eugene Opsasnick, Broadcom            •  Adee Ran, Cisco                              •  Hacene Chaouch, Arista
•   Karl Muth, Broadcom                     •  Howard Heck, Intel                          •  Frank Chang, Source Photonics
•  Peter Winzer, Nubis                       •  Jon Lewis, Dell Technologies                •  Matt Brown, Alphawave Semi
•  Brian Welch, Cisco                         •  Roberto Rodes, Coherent                   •  Nathan Tracy, TE Connectivity
•  Tony Chan Carusone, Alphawave Semi  •  Shimon Muller, Enfabrica                   •  Tom Palkert, Samtec/MACOM
•  Vasu Parthasarathy, Broadcom           •  David Piehler, Dell Technologies           •  Adam Healey, Broadcom
•  Michael Xin, CIG                           •  Samuel Kocsis, Amphenol                  •  Jason Chan, Arista
•  Scott Sommers, Molex                    •  Shawn Nicholl, AMD                        •  Jim Theodoras, HGGenuine
•  Massimo Sorbara, Global Foundries     •  Mark Sikkink, HPE                           •  Jim Weaver, Arista
•   Piers Dawe, NVIDIA                        •  David Malicoat, Malicoat Networking     •  Cathy Liu, Broadcom
•  Ernest Muhigana, Lumentum              Solutions                                     •  Chris Lyon, Amphenol
•   Phile Sun, Credo                           •  Karen Liu, Nubis                             •  Ted Sprague, Infinera
•  Paul Brooks, Viavi Solutions              •  Atul Srivastava, NEL                         •  Mike Li, Intel
•  Mabud Choudhury, OFS                   •  Chris Doerr, Aloe Semiconductor          •   Yi Sun, OFS
•  Drew Guckenberger, Maxlinear          •  Rick Rabinovich, Keysight                   •  Rich Mellitz, Samtec
•  Reza Eftekhar, Amazon Web Services    •  Sridhar Ramesh, Maxlinear                 •  Priyank Shukla, Synopsys
                                                  •  Chongjin XIE, Alibaba                       •   Jeff Rahn, Meta





                                                                                                                                             2

## Page 3

Outline


  • Market requirements
  • Current Task Force Status
  • Proposed Path Forward
  • Proposed Objectives
  • Next steps





                                                                                                                                     3

## Page 4

Market Requirements

• Multiple markets require 200 Gb/s-based technologies to be defined, to
 become available for early deployment and to interoperate
• The recent rise in importance of HPC/AI/ML clusters based on Ethernet
  technologies creates an additional prioritization of a few specific Physical
  Layer specification characteristics
     •  Distinct from the equally important traditional Ethernet networking applications
     •  For example, HPC/AI/ML workloads are known to be power and latency sensitive;
        creating an opportunity to define distinct Physical Layer specifications that are
        better aligned to that application
• Supporting network operational considerations is always a path to success
     • Clear definitions, naming, usage, ability to manage all factor in to solution
     • Stakeholders includes procurement, qualification, test & validation, network
     deployment, network debug




                                                                                                                                     4

## Page 5

HPC/AI/ML - At a High Level


  • Modern HPC/AI/ML is all about disaggregated, but high-throughput,
   tightly-coupled computing
        •  Interconnect must be very cost effective, very low power, and very high
      throughput
  • HPC/AI/ML machines (clusters) commonly reside inside data centers
  • Data center facilities are power limited
  • High machine density presents power problems
        •  Goal is to maximize completed work in the available power
  • Power (and cooling) are high cost





                                                                                                                                     5

## Page 6

HPC/AI/ML Relevance to P802.3dj


●Key value target for AI/ML deployments is to maximize throughput
   and reduce power
●Maximizing the throughput of the AI/ML deployment depends on
  many factors:
    ○Cluster quantity - facility limitations
    ○Cluster capacity - therefore higher bandwidth interconnect, switching
       capacity and GPU/NIC throughput is important
    ○Cluster performance and flexibility to workloads - architecture and latency
       are considerations
   ○Workload size and granularity





                                                                                                                                     6

## Page 7

Why Low(er) latency?

●The lower the latency, the easier it is to get higher performance
   with:
   ○Smaller workloads
    ○Irregular workloads
   ○Smaller units of computation
   ○Smaller unit of communication
   ○More frequent communication
   ○More independent compute resources
●Latency predictability (aka “long tail”) is also very important
   ○Can frequently hide latency with pipelining if things are predictable
●Note that low(er) latency needs to be balanced with all our other
   economic factors - power, cost, etc.
●IEEE P802.3dj should not specify latency



                                                                                                                                     7

## Page 8

An Example Modern Datacenter





   Front-end Fabric





   Back-end Fabric





                                                                                                                                     8

## Page 9

Example Compute Hierarchy





                                                                                                                                     9

## Page 10

Growing Importance of AI/ML on Ethernet





 Courtesy - Alan Weckel, 650 Group                                                 Courtesy - Alan Weckel, 650 Group





                                                                                                                                    10

## Page 11

Task Force Considerations





                                                                                                                                    11

## Page 12

Observations To Date


 ●  Consensus in supporting both FECo and FECi by the Task Force has been established
     ○  Mode_FECo: Optical link runs with RS(544,514) FEC protection.
     ○  Mode_FECi: Optical link runs with RS(544,514) FEC protection operating as an outer code,
        supplemented by Hamming(128,120) FEC protection operating as an inner code.
     ○  FECi logic already adopted
 ●  Currently no consensus on how to achieve the goal of supporting both
 ●  The inability to achieve consensus on an approach is potentially due to:
   ○A difference in understanding of market focus
   ○A difference in perspective on timing (immediate implementation concerns vs future
      implementation possibilities)
 ●  Additional PMD technical analysis is not a considerable factor affecting this debate:
    ○Baselines have been proposed for all options (rates/reaches/fiber variant)
    ○Contributed technical results always help to shore up technical feasibility aspects.
 ●  Need to define a path forward where everyone can be successful



                                                                                                                                    12

## Page 13

Paths Forward


Option A: “Single PHY” approach
 • Define a single physical layer solution with both FECo and FECi
 • Problems to solve: what is mandatory vs. optional within the solution? What is the performance of the
  solution in each FEC mode? How does the end-user have certainty in the operational FEC mode? How to
  switch between FEC modes? General concern that this is stretching the precedent of a single Physical
  Layer specification
 • No consensus within Task Force has been achieved around a way to define this

Option B: This proposal (previously known as “Two PHY” approach)
 • Add new objectives that address the specific market requirements of HPC/AI/ML
 • Define new Physical Layer specifications for the new objectives
 • For the currently adopted objectives, proceed with FECi-only based architecture/logic and PMD proposals
      •  It is a product implementation choice to include either or both solutions into a common design
 • Problems to solve: define and adopt the new objectives and solutions for them

                                                                                                                                    13

## Page 14

Proposed Additional Objectives





                                                                                                                                    14

## Page 15

Additional Objectives Proposal

•The current adopted solutions are not well suited for HPC/AI/ML
  applications, yet important for front-end Ethernet networking use
 cases
•Need new objectives for Physical Layer specifications to address the
 unique HPC/AI/ML applications
•The new objectives need to be distinct
•This will require 5 new PHYs/objectives
 with shorter reach:
     • 200 Gb/s 1 pair – 250m reach
     • 400 Gb/s 2 pair – 250m reach
     • 800 Gb/s 4 pair – 250m reach
     • 800 Gb/s 4 λ – 250m reach
     • 1.6 Tb/s 8 pair – 250m reach



                                                                                                                                           https://www.ieee802.org/3/dj/public/23_09/welch_3dj_02a_2309.pdf

                                                                                                                                    15

## Page 16

New proposed objectives


1.   Define a physical layer specification that supports 200 Gb/s operation:
      • over 1 pair of SMF with lengths up to at least 250 m

2.   Define a physical layer specification that supports 400 Gb/s operation:
      • over 2 pairs of SMF with lengths up to at least 250 m

3.   Define a physical layer specification that supports 800 Gb/s operation:
      • over 4 pairs of SMF with lengths up to at least 250 m

4.   Define a physical layer specification that supports 800 Gb/s operation:
      • over 4 wavelengths over a single SMF in each direction with lengths up to at least 250 m

5.   Define a physical layer specification that supports 1.6 Tb/s operation:
      • over 8 pairs of SMF with lengths up to at least 250 m





                                                                                                                                     16

## Page 17

Next Steps





                                                                                                                                    17

## Page 18

Next Steps


  • Review proposed updates to CSD. See lusted_3dj_06_2311
  • Task Force consider adoption of new objectives and modified CSD
  •  If approved, Task Force leadership will progress the procedural work
   with necessary approvals
  • Task Force needs to consider technical proposals to address new
   objectives and eventually adopt something
        •  see next slide





                                                                                                                                    18

## Page 19

Potential Solutions for the New Objectives

Option 1: Base any adopted solutions on bypassing the FECi
Convolutional Interleaver
  • known reduction of latency


Option 2: Base any adopted solutions on FECo
  • known reduction of latency
  • known reduction of power
  • demonstrated technical feasibility


Option 2+n: Something else?



                                                                                                                                    19

## Page 20

Other Task Force considerations after this
proposal?

  • Explore a need for and method to switch between optically
   compatible PHYs
        •  Building upon ghiasi_3dj_01a_2309.pdf, mehta_3dj_01_2309.pdf, and
      brown_3dj_01_2311
        •  Task Force should continue to review

  • New nomenclature will be needed for additional Physical Layer
   specifications





                                                                                                                                    20

## Page 21

Summary


 ●Trying to find a consensus path to move the Task Force forward
●There is a market need for Ethernet better suited for HPC/AI/ML
   applications
   ○Current objectives are important for front-end Ethernet
      networking use cases
 ●Additional distinct objectives are proposed for the HPC/AI/ML use
   cases
●Choose a solution for the new objectives after objectives are
   adopted





                                                                                                                                    21

## Page 22

Thank you!





                                                                                                                                    22

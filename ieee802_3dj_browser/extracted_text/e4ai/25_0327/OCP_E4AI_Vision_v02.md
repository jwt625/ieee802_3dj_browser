# From OCP - "E4AI Input from OCP"

## Page 1

Ethernet For AI:
Progress and
Challenges

VER: 020
 ORIG: 012025
 REV: 03172025

Bijan Nowroozi
CTO

LIASON INFORMATION 1

## Page 2

Impacting Data Center IT and Facilities
 From hyperscale to distributed edge data center technologies

 From silicon to systems to physical facilities

## Page 3

OCP: A Collaborative Community Effort

 INCUBATOR COMMUNITY PROJECTS NEW INITIATIVES EMERGING MARKETS

 TECHNOLOGY OCP MARKETPLACE
 Open Systems
 for AI
 Server
 Networking Telco
 Evenstar
 Storage Rack & power OpenRAN
 DC IT DC Physical
 Infrastructure Infrastructure Test & RECOGNITION PROGRAMS
 Validation Security I Facilities Time Cooling
 Appliances Environments
 Systems OCP S.A.F.E
 Management MARKETS
 Open Data Center
 Systems Facility Product Firmware

 OCP Accepted

 Hardware Sustainability
 Management Security Photonics Chiplets

## Page 4

250+ Project Leaders
 7,000+ Participants

## Page 5

Tackling the Next DC Technology Shift

 Challenges:

 Specialization

 At-scale AI Clusters
 Speed to Market

 Economics at Scale Hyperscale DC Required

 • Scale and efficiency of IT and
 physical DC through openness
 Sustainable
 • Flexible disaggregation and SD-x
 systems management value on
 open hardware

## Page 6

OCP Community: AI Progress

 OCP Community is several generations into building AI technology and systems and
 now is collaboratively working towards OCP Open Systems for AI
 6

## Page 7

Why are we here today?

 OCP Community progress and experience building AI Systems has yielded data
 and feedback from subject matter experts. The feedback to this point has
 pointed us to common problem areas.

 Key feedback points so far:
 • Performance is a bottle neck to realizing end user demand
 • Technical roadmap/path forward unclear in several important areas
 • Risk rising as scale and demand increases
 • Economics are not optimal

 7

## Page 8

Early Data Points

 • End users: must continue to increase AI intelligence and availability
 • Vendors: Increase AI cluster throughput to drive lower unit costs

 Multi-task Language Understanding on MMLU

 Steady Improvement in intelligence!

 Multi-task Language Understanding on MMLU https://paperswithcode.com/sota/multi- 8 task-language-understanding-on-mmlu

## Page 9

Gen AI LLM (Model) Resource Trends

 Compute requirements rising at 4.7x/yr and Costs by 2.4x/year

 “Data Insights” from https://epoch.ai/data/notable-ai-models 9

## Page 10

Extrapolating AI Training Cluster Demands

Largest AI Clusters

 OOM = order of magnitude,
 10x = 1 order of magnitude.
 Roughly ~0.5 OOMs/year
 trend growth of AI training
 compute

 Scale everything!

 SITUATIONAL AWARENESS: The Decade Ahead 10 Leopold Aschenbrenner, June 2024 https://situational-awareness.ai/

## Page 11

Seeking OOMs Increase in Compute

Non exhaustive, focusing on Existing ISAs:
• More pipeline throughput add logic/data path width via increasing transistor
 count (Moore)
• Speed Up increase the clock speeds of theImprovingTECHNIA the Design Process with SimulationICs.| (assuming caches are
 optimized).
• Parallelism distribute compute in various ways.

Note other approaches such as addressing the memory wall (ex: CXL) are valid
in improving performance but don’t accelerate compute by an OOM.

 * Note: these are often overloaded terms
 11

## Page 12

Improve with Processor/IC Scaling?

Moore’s Law: compute doubles for constant cost Dennard Scaling: “Power Wall” has limited practical
roughly once every two years. Quantum effects are processor frequency to around 4 -6 GHz since 2006.
beginning to interfere in electronic devices as they IC process scaling for logic is not going to help
shrink.
 much. Effective gain (step function) has been
 realized by adoption of HBM this is data path
 acceleration.
 Dennard chart, text from 2023 OCP Keynote, “Quantum Computing – What, why, and what for?” Dr. Angie Qarry 12

## Page 13

AI Scaling With Networking?

 Parallelism with processor-to-processor links and the use of
 collectives provided a large gain. IEEE 802.3dj speeds (200Gb/s lane)
 FTW to unleash AI cluster performance.

 13
 OCP Global Summit Break out Session “5322 - Ualink - Pioneering The AI Accelerator Revolution” Kurtis Bowman

## Page 14

AI Scaling With Ethernet Fabrics

 Scaling up via short reach networking to create an Ethernet fabric to
 interconnect multiple processors on a system tray, and multiple trays in a
 rack for a single ‘node’ or ‘pod’ via Ethernet switching. Scaling out is a
 function of meshing the node/pod switches for a cluster.

 14
 OCP Global Summit Break out Session “5322 - Ualink - Pioneering The AI Accelerator Revolution” Kurtis Bowman

## Page 15

Networking for the next OOM Improvement

Problem 1: We are physically limited in scale up and scale out

 Amdahl’s Law shows 1024-2048 nodes max. Economically, deploying 2048
 racks doesn’t reduce costs and might require 100% utilization for adequate
 ROI on resources.
 15
 Diagram of Amdahl’s Law from https://en.wikipedia.org/wiki/Amdahl%27s_law#/media/File:AmdahlsLaw.svg

## Page 16

Achieving OOM Improvement: 802.3dj

 Where do we stand?

 Advantages of scaling with 802.3dj Scaling Challenges

 ✓ Double throughput results in far • Increasing to multilane is
 greater xPU performance over expensive Radix hit, power
 100Gb/s /lane wise and thermally
 ✓ Usable Cu cable lengths for AI • Max throughput (1.6Tb/s)
 Clusters doesn’t match HBM rates
 ✓ Multilane to 1.6Tb/s (~*8Tb/s HBM3e)
 ✓ Connectors not hard • More lanes = more complexity
 ✓ Coming soon! to maintain

 Moving to 200Gb/s per lane is great step forward utilizing Ethernet in AI
 Clusters. Although this is entering the market in 2H 2025, AI performance
 demands more throughput to reduce bottlenecks.

 16

## Page 17

Achieving OOM Improvement: 802.3 {NG}

 What do we need?

 ++OOM Ethernet Fabric for Scaling Scaling Challenges

 ✓ Minimum 2X throughput from • Faster modulation = greater
 802.3dj complexity (FEC, etc…)
 ✓ Cu not a hard requirement. Nice • Realistically requires faster
 if reach from server tray to tray. SERDES (min 224Gb/s)
 ✓ Capability to reach multilane to • Max throughput (3.2Tb/s)
 3.2Tb/s (eventually) doesn’t match HBM rates
 ✓ TBD reasonably thermally (~*16Tb/s HBM4)
 performant/reliability connectors • BER must be equivalent
 ✓ 18-24 months? • Uncertainty (Ex is 2X enough?)

 Moving to 400Gb/s per lane is great leap forward utilizing Ethernet in AI
 Clusters. The power reduction will be helpful to 2025 workloads, however
 as scale increases, other/further optimizations may be highly desirable.

 17

## Page 18

Next Steps

 Google tests robots for managing data center hard drives and equipment - DCD

Development of use cases and Outreach

• Increase awareness, communicate the vision and identify users and use cases

• We are presently workshopping design for OCP Open Systems for AI. Additional details will
 help drive clarity on requirements

• Capture requirements from communities and build consensus

• Communicate and meet often!

 18

## Page 19

Thank You

 19

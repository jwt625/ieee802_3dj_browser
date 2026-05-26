# 425-448 Gb/s Electrical Feasibility for C2C and C2M Using COM

## Page 1

425-448 Gb/s Electrical Feasibility for C2C
and C2M Using COM
Behzad Dehlaghi, Tony Chan Carusone, Mike Klempa,
Todd Bermensolo
Alphawave Semi

May 29, 2025

 1 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 2

Simulation Setup – Channel Models

• Two sets of channel models are used in this study
 1. C2C – 9 mm Package + 500 mm CPC + 11 mm Package
 • Additional package trace lengths were added to the posted channel model
 based on the 92- class-B transmission line model
 a) CPC: Current generation
 b) CPC EBW: Next generation
 2. C2M – 25 mm host Package + 400 mm CPC
 a) Ch-A: Limit of today’s pluggable
 b) Ch-B: New pluggable, familiar feel Kocsis C2M Ch-A Kocsis C2M Ch-B
 c) Ch-C: New pluggable, New paradigm Kocsis C2M Ch-C
 Gore C2C CPC
 Gore C2C CPC EBW
• Crosstalk is included in the analysis
 • 2x FEXT1 channels are included
 C2C Channel models: C2M Channel models:
 gore_e4ai_02_250529 Kocsis_e4ai_01_250327
 500 mm 400 mm

 2 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 3

Simulation Setup – COM Sheet

 Parameters that are modified in our analysis

 3 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 4

Simulation Setup – COM Parameters

• COM 4.8 is used in our analysis Parameter Nominal Value
 • N_qb is used to model ADC quantization noise Front-end Improvementa 40%
• Notes on the parameters used in our analysis: TX SNR 33 dB
 a) Percentage of improvement compared to 200G LC
 TX RLM 0.95 network
 • C_d/C_b/Ls parameters are simply scaled down together RX Bandwidthb 100 GHz
 b) Assuming a 4th order Butterworth filter
 CTLE P1/Zc 75 GHz
 c) DC gain values are [-10:2:0] and up to 10 dB of boost is
 achieved by moving zero to a location below this CTLE P2 140 GHz
 frequency
 No of FFE Pre-cursors 20
• COM implementation penalty of 3 dB is not
 No of FFE Post-cursors 50 included in the BER, therefore we need to build
 margin into our BER target ADC ENOB 7 bit
 • 1e-7 is roughly equivalent to 3 dB COM margin for RX Noise Density 4e-9 V2/GHz
 BER=2.4e-4
 Random Jitter 70 fs
 Dual-Dirac Jitter 150 fs

 4 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 5

Simulation Setup - Front-End Network Improvements

• Front-end bandwidth (fr) specified as
 percentage improvements with respect to
 the values on the right
• e.g. 60% improvement implies almost 200 GHz bandwidth from the front-end networks
• Further optimization may yield different results

 5 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 6

Simulation Setup – COM Extrapolation

• C2M S-parameters only go up to 100 GHz
 • Uncertainty in the channel data >100 GHz leaves uncertainty in the results and potentially wrong conclusions
 • The industry needs data with reasonable certainty out to 150 GHz from the ecosystem
• Two different COM extrapolation methods are shown below with significant impact on the results
 • ~1.5 dB difference in COM, equivalent to 1-2 orders of magnitude difference in BER for PAM4
• Extrapolation methods used for the analysis shown in this presentation:
 • Magnitude extrapolation = “trend_to_DC”
 • Phase extrapolation = “trend_and_shift_to_DC”

 6 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 7

COM Results – 448 Gb/s with and without MLSD

• PAM6 outperforms PAM4 across all but one channel
• Further improvements in C2C channels are needed to enable PAM4
• C2M Ch-C (with optimistic extrapolation) shows the best results for PAM4
 • This could change once channel data above 100 GHz becomes available

 Kocsis C2M Ch-A• MLSD is necessary to give us any margin Kocsis C2M Ch-B
 Kocsis C2M Ch-C
 Gore C2C CPC • C2C CPC EBW PAM4 results are better without MLSD – requires investigation Gore C2C CPC EBW

 Kocsis C2M Ch-A Kocsis C2M Ch-A
 Kocsis C2M Ch-B Kocsis C2M Ch-B
 Kocsis C2M Ch-C Kocsis C2M Ch-C
 Gore C2C CPC Gore C2C CPC
 Gore C2C CPC EBW Gore C2C CPC EBW

 7 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 8

COM Results – 425 Gb/s vs 448 Gb/s

 108GHz
• Trade-off between the FEC overhead and pre-FEC BER
 performance is pronounced

 Kocsis C2M Ch-A
 Kocsis C2M Ch-B
 Kocsis C2M Ch-C
 Gore C2C CPC
 Gore C2C CPC EBW

 Kocsis C2M Ch-A Kocsis C2M Ch-A
 Kocsis C2M Ch-B Kocsis C2M Ch-B
 Kocsis C2M Ch-C Kocsis C2M Ch-C
 Gore C2C CPC Gore C2C CPC
 Gore C2C CPC EBW Gore C2C CPC EBW

 8 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 9

COM Results – Sensitivity to Different Parameters
C2M Channel C [448 Gb/s PAM4]

• Taking that previous performance across various channels (nominal) and sweeping
 SerDes parameters in search of additional margin at 448 Gb/s PAM4
 • Assuming the extrapolation method is accurate over the frequency range 100-150 GHz
• Notable challenges:
 • Analog bandwidth of front-end networks and CTLE/VGA
 • Jitter
 • ADC ENOB

 9 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 10

COM Results – Sensitivity to Different Parameters
C2C CPC EBW [448 Gb/s PAM4]

• Regardless of SerDes parameter sweeps, C2C channels fail to meet performance
 requirements at 448 Gb/s with PAM4
 • As shown on previous slides, the situation is better at 425 Gb/s
• Without further improving the interconnect, PAM6 is required for 448 Gb/s

 10 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 11

COM Results – Sensitivity to Different Parameters
C2C CPC EBW [448 Gb/s PAM6]

• PAM6 relaxes the sensitivity to front-end network and VGA/CTLE bandwidth significantly
• The sensitivity to TX SNR is notably increased
• The performance remains sensitive to jitter

 11 IEEE 802.3 New Ethernet Applications Ad Hoc

## Page 12

Conclusions

• This is preliminary analysis – not intended to be a proposal
• Channel modeling up to 150 GHz is important
• Results are sensitive to precise baud rate & FEC due to notches
• Only optimistic assumptions allow for possibility of PAM4
• More realistic assumptions require PAM6

 12 IEEE 802.3 New Ethernet Applications Ad Hoc

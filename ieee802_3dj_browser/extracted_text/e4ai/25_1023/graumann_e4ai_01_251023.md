# PAMXmY: Options for extending performance

## Page 1

PAMXmY: Options for
Extending Performance

 A Leading Provider of Smart, Connected and Secure Embedded Control Solutions

 Peter Graumann, Chandra Varanasi
 MSDG Group at Microchip
 IEEE 802.3 NEA, October 23, 2025
 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
 October 23, 2025

## Page 2

Overview
 • Background
 • PAMXmY LDPC System
 • 3D LLR Mapping
 • Pre-code Patching
 • Coding Gain
 • Summary

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
2
 October 23, 2025

## Page 3

448G Soft FEC
 • Entangle the DFE channel with a soft FEC

 • Target is to find maximum coding gain relative to uncoded signal

 • Latency target
 • KP FEC is 5440 bits + t15 RS decoding
 • Previous discussions permitted 2x and even 12x interleaving of KP FEC
 • Set soft FEC target latency at (0.5 to 4.0) x 5440 bits

 • Gates are efficient
 • 3 nm or lower geometry
 • Gates/unit area continues to scale favorably
 • Try not to use SRAM as this does not scale well

 • Ideally cooperate well with KP FEC

 • Follow receiver progression
 • Analog sampler based DFE → ADC + DSP → ADC + DSP + SoftFEC

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
3
 October 23, 2025

## Page 4

PAMXmY Modulation
 • PAMXmY Modulation
 • X represents the Baud rate PAM levels
 • Number of levels required to represent information
 • Y represents the actual levels used
 • Additional levels from PAMY used by soft FEC

 • PAM6m8
 • 2 Symbols of PAM6 give 5 information bits
 • 2 Symbols of PAM8 give 6 coded bits
 • PAM6m8 Supports a FEC code rate of 5/6

 • Use the extra levels to provide parity for an LDPC code

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
4
 October 23, 2025

## Page 5

PAMXmY LDPC System
 • Transmit path requires the following
 steps
 • LDPC encoding
 • B=5440, C=6528 B C S G P LDPC Symbol Index Voltage
 Mapping • Symbol mapping Encoder Mapping Mapping Precoding Channel
 • Index mapping
 • Precoding
 B C G P rx
 • TX Voltage mapping LDPC LLR Inverse DFE
 Decoder Mapping Precoding Filtering

 • Receive path requires • DFE Filtering
 • DFE decoding
 • P’(n) = rx(n) – P’(n-1)*D • Reverse precoding
 • LLR mapping
 • LDPC decoding
 • Inverse Precoding
 • Channel is TX(n)+D*TX(n-1)+noise • G’(n) = (P’(n) + P’(n-1))%8
 • Represents full DSP receiver after the FFE filter in a
 SerDes receiver

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
5
 October 23, 2025

## Page 6

PAM6m8 compared to PAM6

 SER vs. SNR for different coding methods

 1.00E+00 • Plot SER vs. SNR for

 1.00E-01
 PAM6 • PAM6

 1.00E-02 • PAM6m8 AX CC8

 1.00E-03
 • 2.4 dB coding gain vs. PAM6 PAM6m8 (AX) Rate 3.0dB 1.00E-04
 LDPC 5440/6528 Map1 Error • LDPC Simple LLR Map
 1.00E-05
 Symbol • 2.4 dB coding gain vs. PAM6
 1.00E-06
 • LDPC Improved LLR Map LDPC 5440/6528 Map2 1.00E-07
 • Prior work for Map1 and Map2 1.00E-08
 • 3.0 dB coding gain 1.00E-09
 26.00 25.00 24.00 23.00 22.00 21.00 20.00 19.00 18.00 17.00 16.00 15.00 14.00 13.00

 SNR • Very steep waterfall for LDPC

 Note: Coding gains taken at SER=1e-4

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
6
 October 23, 2025

## Page 7

3D LLR Mapping
 • Consider the P’ combinations
 leading to any G’ state

 G'(n) (P'(n), P'(n-1)) Symbol Pairs
 0 (0,0) (1,7) (2,6) (3,5) (4,4) (5,3) (6,2) (7,1) • Use a custom LLR map for each
 1 (0,1) (1,0) (2,7) (3,6) (4,5) (5,4) (6,3) (7,2)
 2 (0,2) (1,1) (2,0) (3,7) (4,6) (5,5) (6,4) (7,3)
 3 (0,3) (1,2) (2,1) (3,0) (4,7) (5,6) (6,5) (7,4) combination
 4 (0,4) (1,3) (2,2) (3,1) (4,0) (5,7) (6,6) (7,5)
 5 (0,5) (1,4) (2,3) (3,2) (4,1) (5,0) (6,7) (7,6)
 6 (0,6) (1,5) (2,4) (3,3) (4,2) (5,1) (6,0) (7,7)
 • 3 Different types are present 7 (0,7) (1,6) (2,5) (3,4) (4,3) (5,2) (6,1) (7,0)
 • Grey: Standard LLR Map
 • Blue: Edge LLR Map
 • Green: Corner LLR Map

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
7
 October 23, 2025

## Page 8

3D LLR Mapping
 • Standard LLR Map has
 • One bit at +=Infinity
 • One bit getting stronger from the top (1,7) (1,0)
 LLR0 LLR1 LLR2 LLR0 LLR1 LLR2
 1.50 Inf Inf "-Inf" 1.20 Inf • One bit getting stronger from the
 4.24 Inf Inf "-Inf" 3.86 Inf
 6.98 Inf 12.44 "-Inf" 6.61 Inf bottom 10.28 Inf 12.07 "-Inf" 9.22 Inf
 11.65 Inf 9.19 -9.72 Inf Inf
 Inf Inf 6.53 -7.02 Inf Inf • LLRs were measured at SNR=19.42dB
 Inf Inf 3.96 -4.23 Inf Inf
 Inf Inf 1.19 -1.52 Inf Inf

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
8
 October 23, 2025

## Page 9

3D LLR Mapping
 • Edge (P’(n)=0 or 7) LLR Maps
 • One bit that is +=Infinity
 (7,1) (0,7)
 LLR0 LLR1 LLR2 LLR0 LLR1 LLR2 • One bit that is always infinity or large
 Inf Inf Inf Inf Inf -1.50
 Inf Inf Inf Inf Inf -4.23
 • One bit, at one bin that is weak Inf Inf Inf Inf Inf -6.90
 Inf Inf Inf 2.65 8.29 -10.90
 2.60 8.29 10.26 Inf Inf "-Inf"
 Inf Inf 6.62 Inf Inf "-Inf"
 Inf Inf 3.97 Inf Inf "-Inf"
 Inf Inf 1.32 Inf Inf "-Inf"
 • At P’
 • All values above 7 are mapped to 7
 • All value below 0 are mapped to 0
 • End of DFE burst errors result in weak LLR

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
9
 October 23, 2025

## Page 10

3D LLR Mapping
 • Corner LLR Map has
 • Two bits at +=Infinity
 • One bit that is getting stronger from
 (0,0) (7,7)
 LLR0 LLR1 LLR2 LLR0 LLR1 LLR2 the top or the bottom
 1.18 Inf Inf "-Inf" Inf "-Inf"
 3.87 Inf Inf "-Inf" Inf "-Inf"
 6.51 Inf Inf "-Inf" Inf "-Inf"
 10.17 Inf Inf "-Inf" Inf "-Inf"
 Inf Inf Inf "-Inf" 10.39 "-Inf" • Also occurs at the end of a DFE Inf Inf Inf "-Inf" 6.56 "-Inf"
 Inf Inf Inf "-Inf" 3.83 "-Inf"
 Inf Inf Inf "-Inf" 1.19 "-Inf" error burst
 • Two consecutive 0’s do not cause an error
 • Two consecutive 7’s do not cause an error

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
10
 October 23, 2025

## Page 11

Precode Patching

 • G’ Error Map is shown at two different 3-Level Error
 RX Receiver Error Map 2-Level Error SNR points RX (G') @ SNR=19.42
 TX (G) 0 1 2 3 4 5 6 7 • D= 0.875
 0 0 0.497436 0.002395 5.01E-06 0 0 0 0.500165
 1 0.497773 0 0.497533 0.002339 4.98E-06 0 0 0.00235
 • G’ is often seen to have a 2 or even a 3- 23 0.0024213.73E-06 0.4980910.002477 0.4972410 0.4970390 0.0024430.497882 0.0023952.49E-06 1.24E-060 3.74E-060
 level error compared to G 45 00 1.25E-060 0.0023623.74E-06 0.4972570.002338 0.4975180 0.4980180 0.0023590.497746 0.0023942.5E-06
 6 0 0 0 2.5E-06 0.002341 0.497438 0 0.500219
 7 0.498894 0 0 0 0 0 0.501106 0
 • Lower SNR leads to even more frequent
 post-coding errors of greater than 1 level RX Receiver Error Map
 RX (G') @ SNR=18.26
 TX (G) 0 1 2 3 4 5 6 7
 0 0 0.494675 0.004477 2.58E-05 0 0 1.52E-06 0.500821
 1 0.495563 0 0.495207 0.004626 2.1E-05 0 0 0.004583 •
 2 0.004692 0.495818 0 0.494837 0.004604 2.41E-05 0 2.48E-05
 3 2.55E-05 0.004625 0.495043 0 0.495654 0.004627 2.55E-05 0
 4 0 2.26E-05 0.00457 0.494946 0 0.495858 0.004594 9.78E-06
 5 0 0 2.55E-05 0.00463 0.494579 0 0.496158 0.004609
 6 1.51E-06 0 0 2.42E-05 0.004573 0.494679 0 0.500722
 7 0.499441 0 0 0 0 3.28E-06 0.500556 0

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
11
 October 23, 2025

## Page 12

Precode Patching

 • Precoding impact
 • Convert a burst error at P’ to two errors at B’, regardless of burst length
 • Pattern of errors at P’ is “Zig-Zag”
 • Error levels follow +1,-1,+1,-1… at P’
 • Since we are sending the difference between a previous transmission and our signal this +1,-1 pattern cancels out,
 leaving errors at the start and end of the burst

 Err1 Time n n+1 n+2 n+3 n+4 n+5 n+6 n+7 n+8 n+9 n+10 n+11 n+12
 B 2 2 4 5 7 2 5 1 1 3 5 1 1
 P 5 5 7 6 1 1 4 5 4 7 6 3 6
 P' 4 6 6 7 0 2 3 6 3 7 6 3 6
 B' 1 2 4 5 7 2 5 1 1 2 5 1 1
 P' - P -1 1 -1 1 -1 1 -1 1 -1 0 0 0 0
 B' - B -1 0 0 0 0 0 0 0 0 -1 0 0 0

 Time n n+1 n+2 n+3 n+4 n+5 n+6 n+7 n+8 n+9 n+10 n+11 n+12 n+13 n+14 n+15 n+16 n+17Err2
 B 1 0 2 5 2 0 5 4 1 1 6 6 5 5 3 5 7 4
 P 5 3 7 6 4 4 1 3 6 3 3 3 2 3 0 5 2 2
 P' 4 4 6 7 3 5 0 4 5 4 2 4 1 4 0 5 2 2
 B' 0 0 2 5 2 0 5 4 1 1 6 6 5 5 4 5 7 4
 P' - P -1 1 -1 1 -1 1 -1 1 -1 1 -1 1 -1 1 0 0 0 0
 B' - B -1 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
12
 October 23, 2025

## Page 13

Precode Patching

 • Error Patterns at P’ often end with a final symbol of 0 or 7 (minimum or maximum)

 • On the final symbol continuing the error pattern at P’ would lead to an out of bound (OOB) condition
 • For Err1, symbol P’ at n+9 would want to be an “8” (not possible)
 • For Err2, symbol P’ at n+14 would want to be a “-1” (not possible)

Err1 Time n n+1 n+2 n+3 n+4 n+5 n+6 n+7 n+8 n+9 n+10 n+11 n+12
 B 2 2 4 5 7 2 5 1 1 3 5 1 1
 P 5 5 7 6 1 1 4 5 4 7 6 3 6
 P' 4 6 6 7 0 2 3 6 3 7 8? 6 3 6
 B' 1 2 4 5 7 2 5 1 1 2 5 1 1
 P' - P -1 1 -1 1 -1 1 -1 1 -1 0 0 0 0
 B' - B -1 0 0 0 0 0 0 0 0 -1 0 0 0

Err2 Time n n+1 n+2 n+3 n+4 n+5 n+6 n+7 n+8 n+9 n+10 n+11 n+12 n+13 n+14 n+15 n+16 n+17
 B 1 0 2 5 2 0 5 4 1 1 6 6 5 5 3 5 7 4
 P 5 3 7 6 4 4 1 3 6 3 3 3 2 3 0 5 2 2
 P' 4 4 6 7 3 5 0 4 5 4 2 4 1 4 0 -1? 5 2 2
 B' 0 0 2 5 2 0 5 4 1 1 6 6 5 5 4 5 7 4
 P' - P -1 1 -1 1 -1 1 -1 1 -1 1 -1 1 -1 1 0 0 0 0
 B' - B -1 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
13
 October 23, 2025

## Page 14

Precode Patching

 PDF of P' in Levels PAM8,DFE=0.875
 • Signal level PDF at P’ 1
 -13 -12 -11 -10 -9 -8 -7 -6 -5 -4 -3 -2 -1 0 1 2 3 4 5 6 7 8 9 10 11 12 13

 0.1 • Erroneous levels caused by end of burst
 DFE errors Real TX Levels
 0.01

 Erroneous Levels Erroneous Levels • Detect and “Patch” these to improve Function 0.001
 error rate Density

 0.0001
 Probability • Correct G’ if P’ is detected to be out
 0.00001
 of bounds
 • If (P’>10) then G’(n)=(G’(n)+2) %8 0.000001
 • Else if (P’>8) then G’=(G’(n)+1)%8

 0.0000001 • Else if (P’<-10) then G’(n)=(G’(n)-2 + 8) %8 P' Level
 • Else if (P’<-8) then G’(n)=(G’(n)-1 + 8) %8
 *SNR=20.76

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
14
 October 23, 2025

## Page 15

Precode Patching

 No 2 or 3 level error events
 • G’ Error Map is shown at two different RX Receiver Error Map
 RX (G') @ SNR=19.42 with Patching
 TX (G) 0 1 2 3 4 5 6 7 SNR points after applying Patching
 0 0 0.500114 0 0 0 0 0 0.499886
 • D= 0.875 1 0.499979 0 0.500021 0 0 0 0 0
 2 0 0.500251 0 0.499749 0 0 0 0
 3 0 0 0.49942 0 0.50058 0 0 0
 • More than 1 level error events become 45 00 00 00 0.4997930 0.5000260 0.5002070 0.4999740 00
 very rare 6 0 0 0 0 0 0.500163 0 0.499837 7 0.499051 0 0 0 0 0 0.500949 0

 • Results in a reduced error rate at G’ and
 RX Receiver Error Map
 improved overall performance RX (G') @ SNR=18.26 with Patching
 TX (G) 0 1 2 3 4 5 6 7
 0 0 0.499999 1.98E-06 0 0 0 1.98E-06 0.499997
 • 12 0.4997510 0.5003540 0.5002490 0.4996440 1.98E-060 00 00 00
 3 0 1.98E-06 0.499678 0 0.500319 9.9E-07 0 0
 4 0 0 2.97E-06 0.499539 0 0.500458 0 0
 5 0 0 0 9.9E-07 0.499357 0 0.500642 0
 6 1.98E-06 0 0 0 0 0.500323 0 0.499675
 7 0.499463 0 0 0 0 3E-06 0.500534 0

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
15
 October 23, 2025

## Page 16

Precode Patching

 • Plot shows the ratio of bit errors in the PAM8 Patch/Standard Error Ratio vs. Noise

 1.2 “patched” vs. the standard precoded
 system
 • Patched SER / Precoded SER 1

 0.8
 • With DFE=0.5 or lower there is no Ratio

 0.6 DFE 0.875, SER benefit to patching Error
 Patch DFE 0.75, SER • The errored levels are too close standard DFE 0.5, SER
 levels 0.4

 0.2
 • With high DFE value ratio can

 0 approach 0.5 (2 errors have become 1)
 40 45 50 55 60 65 70 75

 Noise (mV)
 • Higher noise levels reduce the effect

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
16
 October 23, 2025

## Page 17

PAM6m8 compared to PAM6
 • Plot SER vs. SNR for SER vs. SNR for different coding methods

 1.00E+00
 • PAM6
 • PAM6m8 AX CC8 1.00E-011.00E-02 PAM6
 PAM6m8 (AX)
 • 2.4 dB coding gain vs. PAM6 1.00E-03
 Rate LDPC 5440/6528 Map1 3.7dB 1.00E-04 • LDPC Simple LLR Map Error LDPC 5440/6528 Map2
 1.00E-05 • 2.4 dB coding gain vs. PAM6 Symbol LDPC 5440/6528 LLR3
 1.00E-06
 • LDPC Improved LLR Map LDPC 5440/6528 LLR3++ 1.00E-07
 • 3.0 dB coding gain
 1.00E-08

 1.00E-09 • Updated LLR Maps
 26.00 25.00 24.00 23.00 22.00 21.00 20.00 19.00 18.00 17.00 16.00

 SNR • 3D Map gives 3.4 dB coding gain
 • 3D Map + Patching gives 3.7dB coding gain

 Note: Coding gains taken at SER=1e-4

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
17
 October 23, 2025

## Page 18

Summary
 • Introduction to PAMXmY with LDPC modulation method

 • Introduction of 3D LLR Mapping

 • Introduction of Pre-code patching to reduce errors

 • Summary of coding gain results shows 3.7dB coding gain for
 PAM6m8 LDPC with improved LLR mapping

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
18
 October 23, 2025

## Page 19

Thank You

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
19
 October 23, 2025

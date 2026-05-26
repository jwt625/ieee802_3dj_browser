# PAMXmY Modulation Proposal for 448G

## Page 1

PAMXmY Modulation
Proposal for 448G

 A Leading Provider of Smart, Connected and Secure Embedded Control Solutions

 Peter Graumann
 Technical Fellow, MSDG
 IEEE 802.3 NEA, June 24, 2025
 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
 June 24, 2025

## Page 2

Overview
 • Background

 • Error Propagation Analysis

 • 448G PAM8m12

 • 448G PAM8m16

 • SER Performance

 • Summary

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
2
 June 24, 2025

## Page 3

448G Soft FEC
 • Entangle the DFE channel with a soft FEC

 • Target is to reduce the Pre-KP FEC Symbol Error Rate (SER) by 2 or more decades

 • Latency target
 • KP FEC is 5440 bits + t15 RS Decoding
 • Previous discussions permitted 2x and even 4x* 12x interleaving of KP FEC
 • Set soft FEC target latency at (0.25 to 1.0)* (0.5 to 4.0) x 5440 bits

 • Gates are efficient
 • 3 nm or lower geometry
 • Gates/unit area continues to scale favorably
 • Try not to use SRAM as this does not scale well

 • Cooperates well with following KP FEC

 • Follow receiver progression
 • Analog Sampler Based DFE → ADC+DSP → ADC+DSP+SoftFEC

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
3 *Note: Latency targets increased from previous work
 June 24, 2025

## Page 4

PAMXmY Modulation
 • PAMXmY Modulation
 • X represents the Baud rate PAM levels
 • Y represents the actual levels used
 • Additional levels from PAMY used by soft FEC

 • PAM6m8
 • 2 Symbols of PAM6 gives 5 information bits
 • 2 Symbols of PAM8 gives 6 coded bits
 • Supports a FEC code rate of 5/6

 • Use the extra levels to form a more complex trellis with a
 convolutional code

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
4
 June 24, 2025

## Page 5

PAM6m8 Results
 • Test with 1-tap Memory channel
 • 1+D*0.75+noise

 • Test Cases
 • PAM6 DFE
 • PAM6m8 CC8 (XA)
 • PAM4 followed by PAM2
 • Coding gain of 1.2 dB
 • PAM6m8 CC8 (AX)
 • PAM2 followed by PAM4
 • Coding gain of 2.4 dB
 • PAM6m8 CC16
 • Coding gain of 2.6 dB

 • Focus on PAM6m8 CC8 (AX)

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
5
 June 24, 2025

## Page 6

Interoperation with KP
 • We form pseudo-FEC (pFEC) blocks at
 the output and collect statistics
 * • 5440 consecutive bits, broken into 544 10-
 bit symbols
 • Collect the PDF for the number of errors
 in each pFEC block.
 • 15 or fewer symbol errors will decode

 • PAM6m8 compares favorably to PAM6
 • PAM6m8 at SER=1e-4
 • PAM6 at SER=4e-5

 • Extrapolate the main trend to find KP-
 FEC failure rate

 * DFE=0.75 for both systems

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
6
 June 24, 2025

## Page 7

Error Propagation (PAM6)
 • 1-Tap Memory channel + AWGN
 PAM6 SER vs. DFE Tap Magnitude at fixed noise
 noise 3.50E-04

 3.00E-04
 Standard DFE DFE with Precoding
 • Set the noise power such that
 Symbol Error rate is ~1e-4 2.50E-04
 2.00E-04
 SER

 1.50E-04 • Error propagation in DFE receiver is

 1.00E-04 significant once DFE>0.5

 5.00E-05
 • Precoding keeps SER at 2X the first 0.00E+00
 0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
 symbol error rate DFE Tap Magnitude
 • Note that with Precoding TX Power is
 0.67dB higher

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
7
 June 24, 2025

## Page 8

Error Propagation (KP PDF)

 PAM6 KP FEC Symbol Error PDF
 1.00E+00 • KP-FEC Symbol Error PDF

 • DFE taps > 0.5 require 1.00E-01

 1.00E-02 Interleaving in KP-FEC

 Pre DFE=0.0
 1.00E-03
 DFE=0.0

 Pre DFE=0.5 • Larger DFE taps expected Probability DFE=0.5
 1.00E-04
 DFE=0.6 for more difficult channels
 DFE=0.75

 Pre DFE=0.75 • DFE=0.75 used as typical 1.00E-05

 1.00E-06 • Error Propagation
 Probability (Epp) 1.00E-07
 0 2 4 6 8 10 12 14 16 18

 KP FEC Symbol Errors • Epp = (Levels-1) / Levels

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
8
 June 24, 2025

## Page 9

PAM8 SER vs. DFE Tap Magnitude at fixed noise

 1.20E-03
 Standard DFE DFE with PrecodingError Propagation (PAM8)
 1.00E-03

 8.00E-04 • Operation at 75 GHz is Baud PAM8
 SER 6.00E-04

 4.00E-04

 2.00E-04 • Set input noise level to obtain
 0.00E+00
 0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 SER~=1e-4
 DFE Tap Magnitude

 PAM8 KP FEC Symbol Error PDF

 1.00E+00 • Error Propagation is ok when DFE

 1.00E-01 tap is <=0.5

 1.00E-02 DFE 0

 Pre 0
 • Even larger Error propagation 1.00E-03 DFE 0.5 Probability Pre 0.5 impacts as compared to PAM6
 1.00E-04 DFE 0.6

 DFE 0.75

 Pre 0.75
 1.00E-05
 • Transmit Power is the same with or

 1.00E-06 without Precoding 0 2 4 6 8 10 12 14 16 18
 KP FEC Symbol Errors

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
9
 June 24, 2025

## Page 10

PAM8m12 Operation at 75 GHz
 6 Bits 2 PAM-12
 in out • At PAM8 we have 3 information bits B0
 B1 S0
 Map per symbol B2 S1
 • Symbol rate of 448G/6 = 74.67 GHz B3 B4
 B5

 D + D + D • For XmY we have two options
 • 8m12
 • 6 bits every 2 symbols, 7 bits coded PAM8m16
 • 6/7 code rate 3 Bits 1 PAM-16
 in out

 S0
 • 8m16 B0 Map
 • 3 bits every symbol, 4 bits coded B1B2
 • 3/4 code rate
 D + D + D

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
10
 June 24, 2025

## Page 11

CC8 Trellis

 From Even From Odd • 8 Trellis states
 State State

 0 0 0 0
 • 8 different transition types needed

 1 1 1 1 • 4 from Even
 • 4 from Odd
 • Same transitions are used from each 2 2 2 2
 even state but in a different order 3 3 3 3
 • All 4 transitions entering a state must

 4 4 4 4 be different

 5 5 5 5
 • Colored pairs require additional

 6 6 6 6 distance, herein referred to as
 alternate groups

 7 7 7 7

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
11
 June 24, 2025

## Page 12

448G PAM8m12

 • Require 8 different transition types each capable of
 representing 16 different values 11
 9
 • Levels for PAM12 are {11,9,7,5,3,1,-1,-3,-5,-7,-9,-11}
 7

 5
 • We define 3 sets of 4-level symbols with maximum
 3
 A distance
 1
 B • A={11,5,-1,-7}
 -1
 C • B={9,3,-3,-9}
 -3
 • C={7,1,-5,-11}
 -5

 -7
 • For 2 symbols we have nine combinations, where we only -9
 need 8
 -11
 • 12*12=144=9*16
 • We remove BB from the set as this maintains DC balance

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
12 June 24, 2025

## Page 13

448G PAM8m12 Table
 From To TG

 0 0 AA

 0 1 AB

 0 2 BA • For even transitions we use
 0 3 CA

 1 4 AC • {AA, BA, CA and AB}
 1 5 BC

 1 6 CB • BA and AB must be in different alternate groups 1 7 CC

 2 0 CA

 2 1 AA

 2 2 AB

 2 3 BA • For odd transitions we use
 3 4 CC

 3 5 AC • {AC, BC, CC and CB}
 3 6 BC

 3 7 CB • BC and CB must be in different alternate groups
 4 0 BA

 4 1 CA

 4 2 AA

 4 3 AB

 5 4 CB

 5 5 CC

 5 6 AC

 5 7 BC

 6 0 AB

 6 1 BA

 6 2 CA

 6 3 AA

 7 4 BC

 7 5 CB

 7 6 CC

 7 7 AC

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
13 June 24, 2025

## Page 14

448G PAM8m16 15

 13
 • Require 8 different transitions each capable of 11
 representing 1-bit of information
 9
 • Levels for PAM16 are {15,13,11,9,7,5,3,1,-1,-3,-5,-7,-9,-11,-13,-15} A 7

 5 B
 • We define 8 sets of PAM2 symbols with maximum C 3
 distance 1 D
 • A={15,-1} B={13,-3} E -1
 • C={11,-5} D={9,-7} -3 F
 • E={7,-9} F={5,-11} G -5
 • G={3,-13} H={1,-15} -7 H

 -9

 -11 • 1 PAM16 symbol conveys 3-bits of information and 1

 -13 additional bit of CC parity

 -15

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
14 June 24, 2025

## Page 15

448G PAM8m16 Table From Even From Odd
 State From To TG State
 0 0 A A
 0 1 C 0 0 0 0 • Transitions from even states are
 0 2 E C
 E • {A,C,E,G} 01 34 GB
 1 5 D 1 G 1 1 1
 1 6 F
 1 7 H
 G 2 0 G A • Transitions from odd states are 2 1 A
 2 C 2 2 2
 2 2 C B E • {B,D,F,H} 2 3 E
 3 4 H
 3 5 B G H D
 F 3 3 E 3 3 3 6 D H
 3 7 F A C • Alternate Group pairs are B 4 0 E
 4 4 4 D 4 • {A,E} and {C,G} 44 12 GA
 G F
 4 3 C E A • {B,F} and {D,H} 5 4 F C F
 5 5 H
 5 5 5 H 5 5 6 B
 5 7 D B
 6 0 C D
 6 1 E
 6 2 G 6 6 6 6
 D F 6 3 A
 7 4 D H
 7 5 F
 7 6 H 7 7 7 B 7
 7 7 B

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
15 June 24, 2025

## Page 16

PAM8mY CC8 Results
 • Test with 1-tap DFE channel
 • 1+D*0.75+noise
 SER vs. SNR for PAM8 baud rate
 1.00E+00
 PAM8
 1.00E-01

 PAM8m12
 1.00E-02 • Test Cases
 PAM8m16 1.00E-03 Rate
 1.00E-04 Error • PAM8 DFE

 1.00E-05 Symbol • PAM8m12 CC8
 1.00E-06
 • 1 dB coding gain 1.00E-07

 1.00E-08 • Alphabet needs some work
 29.00 28.00 27.00 26.00 25.00 24.00 23.00 22.00 21.00 20.00
 SNR
 • PAM8m16 CC8
 • 3 dB coding gain to PAM8

 Note: Coding gains taken at SER=1e-4

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
16
 June 24, 2025

## Page 17

PAM8 compared to PAM6
 • Plot SER vs. SNR for
 • PAM6 SER vs. SNR for different coding methods and data rates 1.00E+00

 1.00E-01 • PAM6m8 AX CC8

 1.00E-02 • 2.4 dB coding gain vs. PAM6 PAM6

 PAM6m8 AX 1.00E-03 • PAM8
 PAM8 Rate
 1.00E-04 • PAM8m16 CC8 PAM8m16 Error
 • 3 dB coding gain vs. PAM8 1.00E-05 Symbol

 1.00E-06

 • PAM8m16 CC8 SER is similar to 1.00E-07
 1.00E-08
 PAM6 1.00E-09
 30.00 29.00 28.00 27.00 26.00 25.00 24.00 23.00 22.00 21.00 20.00 19.00 18.00

 SNR

 Note: Coding gains taken at SER=1e-4

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
17
 June 24, 2025

## Page 18

Summary
 • Background
 • PAM6m8 CC8 and CC16 construction and SER vs. SNR performance
 • PAM6m8 CC8 gives 2.4 dB coding gain
 • Interoperation of such codes with KP-FEC is favorable

 • Error Propagation Analysis
 • DFE Magnitude impact on error propagation increases as the number of
 levels increases

 • PAM8m12 and PAM8m16
 • Trellis and transition table definition
 • 3 dB coding gain for PAM8m16 CC8

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
18
 June 24, 2025

## Page 19

Thank You

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
19
 June 24, 2025

## Page 20

Backup : TX Power
 2nd PAM6 TX
 • PAM6 TX Constellations 1st 5 5 3 1 -1 -3 -5

 3
 • Standard Transmit 1 -1

 -3 • 5 bits in 2 PAM6 symbols (1st and 2nd)

 -5
 • Both symbols will never be magnitude 5

 PAM6 Pre-code TX
 2nd
 • With precoding 1st 5 5 3 1 -1 -3 -5

 3 • Symbol by symbol pre-coding

 1 • 15% increased TX power (0.67 dB)
 -1

 -3

 -5

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
20
 June 24, 2025

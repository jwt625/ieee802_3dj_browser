# A Modulation method to improve link margin at 448G

## Page 1

448G Modulation
Proposal

 A Leading Provider of Smart, Connected and Secure Embedded Control Solutions

 Peter Graumann
 Technical Fellow, MSDG
 IEEE 802.3 NEA, May 29, 2025
 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
 May 29, 2025

## Page 2

Overview
 • Motivation

 • PAMXmY Modulation

 • Alphabet Construction

 • 448G PAM6m8

 • Summary

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet
2
 for AI May 29, 2025

## Page 3

Motivation
 • Channel loss for 448G channels over copper is challenging

 • PAM6 at Nyquist=89.6 GHz and PAM8 at Nyquist=74.66 GHz are best current
 candidates
 • Even here the proposed channels have difficult insertion loss

 • Maintain the following
 • Continue using the standard Differential Pair wiring
 • No additional throughput loss (target 448G operation)
 • No changes to clocking or clock rates
 • Maintain current TX and RX architectures
 • DAC based TX
 • AFE + ADC + DSP based receiver

 • Add a Soft FEC as another DSP option
 • DFE or MLSE or Soft FEC

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet
3
 for AI May 29, 2025

## Page 4

Motivation: Soft FEC
 • Entangle the DFE channel with a Soft FEC

 • Target to reduce the Pre-KP FEC Symbol Error Rate (SER) by 2 or more decades

 • Latency Target
 • KP FEC is 5440 bits + t15 RS Decoding
 • Previous discussions permitted 2x and even 4x interleaving of KP FEC
 • Set soft FEC target latency at (0.25 to 1.0) x 5440 bits

 • Gates are efficient
 • 3 nm or lower geometry
 • Gates/unit area continues to scale favorably
 • Try not to use SRAM as this does not scale well

 • Cooperates well with following KP FEC

 • Follow Receiver Progression
 • Analog Sampler Based DFE → ADC+DSP → ADC+DSP+SoftFEC

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet
4
 for AI May 29, 2025

## Page 5

PAMXmY Modulation
 • PAMXmY Modulation
 • X represents the Baud rate PAM levels
 • Y represents the actual levels used
 • Baud rate is determined by PAMX modulation with additional levels from
 PAMY used by FEC

 • PAM6m8
 • 2 Symbols of PAM6 gives 5 information bits
 • 2 Symbols of PAM8 gives 6 coded bits
 • Supports a FEC code rate of 5/6

 • Use the extra levels to form a more complex trellis with a
 convolutional code.

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet
5
 for AI May 29, 2025

## Page 6

Operation at 448G (CC8)
 • 5-bits of information to generate 2
 PAM8 symbols
 2-PAM8
 5-Bits
 Symbols
 in • 2-bits to drive an encoding state Out
 • 3-bits to drive the mapping of the B0 S0
 B1 Map PAM8 signals S1 B2

 B3
 • Define a Symbol Group (SG) as 2 B4
 consecutive PAM8 symbols D + D + D

 Convolutional
 • Leads to an 8-state Encoder Coder
 • 8-state trellis
 • “CC8”

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
6
 May 29, 2025

## Page 7

Convolutional Coding: Trellis

 From Even From Odd • 8 state trellis where each state has 4 inputs
 State State

 0 0 0 0
 • Define a Transition Group (TG) as collection of
 8 SGs that define an arc in the trellis

 1 1 1 1
 • Even numbered states are connected to states
 0,1,2 and 3 (4 different TGs) 2 2 2 2

 • Odd numbered states are connected to states 3 3 3 3
 4,5,6 and 7 (4 different TGs)

 4 4 4 4
 • 8 different TGs are needed (8*8=64)

 5 5 5 5
 • Define the alphabet as the full set of 8 TGs
 • For 6m8 all 64 possible combinations of symbols
 are used. 6 6 6 6

 7 7 7 7

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
7
 May 29, 2025

## Page 8

Alphabet Selection
 • Alphabet Optimization
 • Find the best Alphabet to give the lowest SER performance

 • Ideal Alphabet rules
 • DC Offset is 0 (DC)
 • Maintain DC balance without any other circuitry
 • Nyquist transitions are minimized (-2 to 2 or 2 to -2) (NYQ)
 • Minimize the use of full BW transitions
 • Minimize Average TX Power Consumption (PWR)
 • Lower Average TX power for best SNR

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet
8
 for AI May 29, 2025

## Page 9

Alphabet Selection (cont)
 • Ideal Alphabet rules
 • Remove all full SG DFE propagation errors in one TG
 • DFE errors are known to propagate in an alternating pattern of +1,-1,+1,-1,…
 • Zig = (+1,-1,…)
 • Zag = (-1,+1,…)
 • No two elements within one TG can differ by a Zig or a Zag (ZZ)

 • Squared distance of all elements within a TG is >2 (D)
 • Distance between SGA an SGB
 • (S0A-S0B)^2 + (S1A-S1B)^2

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet
9
 for AI May 29, 2025

## Page 10

Alphabet Selection (cont)

 From Even From Odd • Trellis Convergence gives us one
 more rule State State
 0 0 0 0

 • Squared distance between 1 1 1 1
 alternate TG pairs is >=2 (AD)

 2 2 2 2 • Ie. All elements of TG0 and TG2 have
 a minimum distance of at least 2

 3 3 3 3
 • Divide the 8 TGs into 4 pairs as 4 4 4 4
 indicated by different colored pairs

 5 5 5 5
 • Note the 4 TGs entering each state
 6 6 6 6
 will be different
 • Same TGs used by even states but
 rotated in 4 different ways 7 7 7 7

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
10
 May 29, 2025

## Page 11

Alphabet Selection: Trellis Convergence

 From Even State State • Why enforce AD rule? State (t+1) (t+2)
 (t)
 • Red transitions from state 0 at 0 0 0
 time t can reconverge at time t+2 1 1 1
 • States 0 through 3

 2 2 2
 • Blue transition from state 0 at time

 3 3 3 t also compete at time t+2
 • States 4 through 7
 4 4 4
 • Red vs. Blue starting from time t
 cannot reconverge until at least 5 5 5
 time t+3 6 6 6
 • Trellis itself will keep alternate colors
 apart longer
 7 7 7

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
11
 May 29, 2025

## Page 12

448G Alphabet
 • Some properties not available for optimization
 PAM2 PAM4 • DC, PWR, NYQ (All available patterns used)
 Levels Levels
 • PAM8 levels
 • {-7, -5, -3, -1, +1, +3, +5, +7} 7 7
 5 5
 • Divide Symbols into two sets PAM2 and PAM4 A 3 3
 • PAM2 B 1 X 1
 • Distance of 4 levels between alternates
 • A={-7, +1}, B={-5, +3}, C={-3,+5}, D={-1,+7} -1 C -1 Y
 • Encodes 1 bit of information -3 D -3
 • PAM4
 • Distance of 2 levels between alternates -5 -5
 • X={-7,-3,+1,+5}, Y={-5, -1, +3, +7} -7 -7
 • Encodes 2 bits of information

 • Two versions “XA” and “AX”
 • {PAM4,PAM2} or {PAM2,PAM4}

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet
12
 for AI May 29, 2025

## Page 13

448G Alphabet (cont)
 From Even From Odd
 Transition State State • Each 2 symbols must carry 3- Table AX
 0 0 0 0
 From To TG
 0 0 AX bits of information BX
 0 1 BX
 0 2 CX CX • One symbol is ABCD (1-bit) 0 3 DX 1 DX 1 1 1
 1 4 AY
 1 5 BY • One symbol is XY (2-bits)
 1 6 CY DX 1 7 DY AX
 2 0 DX
 2 BX 2 2 2 2 1 AX AY
 2 2 BX CX
 2 3 CX • For Alternate Distance we use 3 4 DY
 3 5 AY 3 3 3 BY 3
 3 6 BY CY the following pairs
 3 7 CY
 4 0 CX DY • A with C and B with D 4 1 DX 4 4 4 4
 4 2 AX
 4 3 BX
 5 4 CY
 5 5 DY
 5 6 AY 5 5 5 5 • Full transition table is shown 5 7 BY
 6 0 BX
 6 1 CX • Use of TGs rotates for each even 6 2 DX
 6 3 AX 6 6 6 6 or odd pair 7 4 BY
 7 5 CY
 7 6 DY • Make sure that all 4 TGs entering a 7 7 AY

 7 7 7 7 state are different

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
13
 May 29, 2025

## Page 14

Operation at 448G (CC16)
 • 5-bits of information to generate
 2 PAM8 symbols
 2 PAM8
 5-bits Symbols
 in Out
 S0 B0 • 3-bits to drive an encoding state Map S1 B1

 B2 • 2-bits to drive the mapping of B3
 the PAM8 signals B4
 D + D + D + D

 Convolutional • Need 16 TGs each containing 4 Coder
 versions
 • Each symbol is PAM2 {A,B,C,D}
 • 4x4 gives 16 options

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
14
 May 29, 2025

## Page 15

PAM6m8 Results
 • Test with 1-tap DFE channel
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

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
15
 May 29, 2025

## Page 16

Interoperation with KP
 • We form pseudo-FEC (pFEC) blocks at
 the output and collect statistics
 * • 5440 consecutive bits, broken into 544 10-
 bit symbols
 • Collect the PDF for the number of errors
 in each pFEC block.
 • 15 or fewer symbol errors will decode

 • PAM6m8 compares favorably to PAM6
 • PAM6m8 at SER=1e-4 vs.
 • PAM6 at SER=4e-5

 • Extrapolate the main trend to find KP-
 FEC failure rate.

 * DFE=0.75 for both systems

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
16
 May 29, 2025

## Page 17

Summary
 • Motivation
 • Add a low latency softFEC to the standard DSP receiver to improve receiver
 margin

 • Use higher modulation levels to provide parity bits for FEC operation

 • PAM6m8 CC8 gives 2.4 dB coding gain vs. PAM6

 • PAM6m8 CC16 gives 2.6 dB coding gain vs. PAM6

 • Inter-operation with KP FEC
 • CC codes cooperate well with the outer KP FEC

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet
17
 for AI May 29, 2025

## Page 18

Thank You

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
18
 May 29, 2025

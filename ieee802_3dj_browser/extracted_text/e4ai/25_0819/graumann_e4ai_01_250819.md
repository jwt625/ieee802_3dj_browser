# PAMXmY with LDPC Modulation Proposal for 448G

## Page 1

PAMXmY with LDPC
Modulation Proposal
for 448G
 A Leading Provider of Smart, Connected and Secure Embedded Control Solutions

 Peter Graumann, Chandra Varanasi
 MSDG Group at Microchip
 IEEE 802.3 NEA, August 19, 2025
 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
 August 19, 2025

## Page 2

Overview
 • Background
 • LDPC Overview
 • PAMXmY LDPC System
 • LLR Mapping
 • SER Performance
 • Summary

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
2
 August 19, 2025

## Page 3

448G Soft FEC
 • Entangle the DFE channel with a soft FEC

 • Target is to reduce the Pre-KP FEC Symbol Error Rate (SER) by two or more decades

 • Latency target
 • KP FEC is 5440 bits + t15 RS decoding
 • Previous discussions permitted 2x and even 12x interleaving of KP FEC
 • Set soft FEC target latency at (0.5 to 4.0) x 5440 bits

 • Gates are efficient
 • 3 nm or lower geometry
 • Gates/unit area continues to scale favorably
 • Try not to use SRAM as this does not scale well

 • Ideally cooperates well with following KP FEC

 • Follow receiver progression
 • Analog sampler based DFE → ADC + DSP → ADC + DSP + SoftFEC

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
3 *Note: Latency targets increased from previous work
 August 19, 2025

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
 • Supports a FEC code rate of 5/6

 • Use the extra levels to form a more complex trellis with an LDPC
 code

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
4
 August 19, 2025

## Page 5

LDPC Overview
 • Low-Density-Parity-Check (LDPC)

 • LDPC Pros
 • Capacity approaching error correction performance
 • Best performance for soft input decoding
 • Parallel structure scales well for operation at any speed
 • Broadly adopted correction method for many standards and applications

 • LDPC Cons
 • Iterative decoding structure
 • Different FEC blocks at the same bit error point will require different decoding times
 • Not well-suited to burst-error susceptible systems
 • Input patterns have high bit error rates
 • LDPC does not inherently correct burst errors
 • LDPC decode failures often result in randomly placed bit errors
 • Not ideal for interoperation with KP-FEC

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
5
 August 19, 2025

## Page 6

LDPC Overview : Continued
 • LDPC Input
 • Log-Likleyhood-Ratio (LLR)
 • Efficient number format for doing probability calculations
 • LLR = Log (P0/P1)
 • P0 is the probability that a bit is a 0
 • LDPC Codes
 • (N,K,EF)
 • N is the number of data bits in a FEC block
 • K is the total number of bits in a FEC block
 • EF is the Expansion Factor for the Quasi-cyclic H-Matrix
 • 4 Reference codes
 • 1k(960,1152,16)
 • 2k(1920,2304,32)
 • 5k(5440,6528,68)
 • 20k(21760,26112,272)

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
6
 August 19, 2025

## Page 7

LDPC Overview (Reference Curves)
 • Background
 • Custom codes
 • Generic fixed-precision
 layered LDPC decoder

 • Reference Performance
 • AWGN Channel
 • Frame Error is a failed LDPC
 Decode
 • BER is Bit-Error-Rate

 • Focus on 5k code for
 subsequent analysis
 • Good Waterfall in AWGN

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
7
 August 19, 2025

## Page 8

PAMXmY LDPC System
 • Transmit path requires the following
 steps
 • LDPC encoding
 • Symbol mapping
 • Index mapping
 • Precoding
 B LDPC C Symbol S Index G P Voltage
 Precoding Channel • TX Voltage mapping Encoder Mapping Mapping Mapping

 • Receive path requires
 B C G P LDPC LLR Inverse DFE
 • DFE decoding Precoding Filtering Decoder Mapping
 • Reverse precoding
 • LLR mapping
 • LDPC decoding

 • Channel is TX(n)+D*TX(n-1)+noise
 • Represents full DSP receiver after the FFE filter
 in a Serdes receiver

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
8
 August 19, 2025

## Page 9

PAMXmY LDPC System
 • LDPC Encoder
 • 5440 input bits, 6528 output bits
 • 2176 Symbols
 • Note 5440/2.5 (PAM6) = 6528/3 = 2176 (PAM6m8)
 • Symbol Mapping
 • 3 bits mapped to each symbol
 • Index Mapping
 • Label each level with an index between 0 and 7
 • Grey-mapping when connecting bits to indices
 • Precoding to remove burst errors

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
9
 August 19, 2025

## Page 10

PAMXmY LDPC System

 • Grey Coding
 • For PAM8 we have 8 different levels of transmission, representing 3 bits of information Grey, Index and TX Levels, PAM8

 b2b1b0 TX Index TX Precode TX Level • The mapping of these 3 bits to 8 levels is such that an error of 1 level only causes an
 000 0 0 -7
 error in a single bit 001 1 1 -5
 011 2 2 -3
 010 3 3 -1
 110 4 4 1 • PAM8 Levels
 111 5 5 3
 • Indices {0, 1, 2, 3, 4, 5, 6, 7} 101 6 6 5
 100 7 7 7
 • TX Output levels{-7, -5, -3, -1, 1, 3, 5, 7} (Scaled to 1V Peak to Peak)

 • Precoding (TX)
 • The transmitter sends the difference between the new symbol B(n) and the last symbol
 that was sent (TX(n-1))
 • A commonly used technique to mitigate burst errors
 • A DFE error burst is converted to two errors, one at the front of the burst and one at the
 end of a burst
 • TX(n) = (B(n) – TX(n-1) + 8) % 8 (For PAM8)

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
10
 August 19, 2025

## Page 11

PAMXmY LDPC System
 • 1-tap DFE Channel and Receiver
 • RX(n) = TX(n)+D*TX(n-1)+Noise
 • D is typically 0.5 to 0.875
 • P(n) = Slice ( Rx(n) – D * P(n-1) )
 • Received symbol is current RX value – D*previous symbol sliced to 8 levels
 • D=0.875 used for this work

 • Precoding (RX)
 • Undo the precoding performed at the transmitter to obtain the original symbol
 • G’(n) = (P’(n)+P’(n-1))%8

 • LDPC Codes
 • Low-Density Parity Check (LDPC) is a capacity approaching error correction code
 • Focus is on 5440 / 6528 code (CR=5/6 for PAM6m8)
 • Code is 80 data columns with 96 total columns and Expansion Factor=68

 • Log-Likelihood Ratio (LLR)
 • A value representing the probability that bit is a 1 or a zero
 • Larger magnitude indicates greater confidence
 • Positive LLRs are 0s and negative LLRs are 1s

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
11
 August 19, 2025

## Page 12

LLR Mapping
 • Incorporate key properties of DFE channels and
 precoding
 Map1 : PAM8 LLR Mapping Table

 Index b2 b1 b0 LLR2 LLR1 LLR0
 0 0 0 0 4.1 Inf 4.1 • G’ may differ from G by 1 level 1 0 0 1 Inf 4.1 -4.1
 2 0 1 1 Inf -4.1 -4.1 • A received value of 5 at G’ may have been a 4 or a 6 in
 3 0 1 0 4.1 (-Inf) 4.1
 the transmitter 4 1 1 0 -4.1 (-Inf) 4.1
 5 1 1 1 (-Inf) -4.1 -4.1
 6 1 0 1 (-Inf) 4.1 -4.1
 7 1 0 0 -4.1 Inf 4.1 • Based on this property we find that 1 of the 3
 bits in any Symbol are +-Infinity b2 is a 1 for 4,5 and 6
 • Large LLR values are used for these bits

 • Simple LLR mapping for the other 2 bits is

 • Where p is the symbol error rate at G’
 Note :Negative LLRs are 1’s and positive LLRs are 0’s
 • a fixed value of p=3% can be used

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
12
 August 19, 2025

## Page 13

LLR Mapping : continued

 • Add the slicer levels to the table
 • Even levels
 • {-6, -4, -2, 0, 2, 4, 6} Level Index b2 b1 b0
 • Maximum uncertainty about one of the bits -7 0 0 0 0 -6 0.5 0 0 0 or 1
 -5 1 0 0 1
 -4 1.5 0 0 or 1 1
 • Considering Index 5.5 (level 4) -3-2 2.52 00 11 0 or1 1
 • b2 is a very strong 1 -1 3 0 1 0
 0 3.5 0 or 1 1 0
 1 4 1 1 0 • At level 4 we find b1 to be at its decision point (LLR 0)
 2 4.5 1 1 0 or 1
 • At level 4 we find b0 to be at the center of its distribution, or a 3 5 1 1 1
 strong 1 4 5.5 1 0 or 1 1
 5 6 1 0 1
 6 6.5 1 0 0 or 1
 • Error in one bit means more confidence is another bit 7 7 Very strong1 1 LLR00 strong0 1

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
13
 August 19, 2025

## Page 14

LLR Mapping : Improved Mapping

 • Divide each Ideal RX level into 8 smaller
 intervals
 • Ideal level in table is -5
 Map2 : PAM8 LLR Mapping Table
 • All 8 of these bins would map to -5 but with different b2b1b0 Index Min V Max V Bin # LLR2 LLR1 LLR0
 011 2 -3.75 -4 7 Inf -1.33 (-Inf) error rates (LLRs)
 001 1 -4 -4.25 0 Inf 1.20 (-Inf)
 • Bins 3 and 4 have minimal error compared to an ideal 001 1 -4.25 -4.5 1 Inf 3.86 (-Inf)
 001 1 -4.5 -4.75 2 Inf 6.61 (-Inf)
 voltage of -5 (higher LLRs) 001 1 -4.75 -5 3 Inf 9.22 (-Inf)
 • Bins 0 and 7 also map to -5 but have significant error 001 1 -5 -5.25 4 Inf Inf -9.72 001 1 -5.25 -5.5 5 Inf Inf -7.02
 001 1 -5.5 -5.75 6 Inf Inf -4.23 (lower LLRs)
 001 1 -5.75 -6 7 Inf Inf -1.52

 000 0 -6 -6.25 0 Inf Inf 1.50
 • For every bin we have 2 bits that
 are Inf and one with a finite LLR
 value.

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
14
 August 19, 2025

## Page 15

PAM6m8 compared to PAM6
 • Plot SER vs. SNR for
 • PAM6
 • PAM6m8 AX CC8
 • 2.4 dB coding gain vs. PAM6
 • LDPC Simple LLR Map
 • 2.4 dB coding gain vs. PAM6
 • LDPC Improved LLR Map
 • 3.0 dB coding gain

 • Very steep waterfall for LDPC

 Note: Coding gains taken at SER=1e-4

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
15
 August 19, 2025

## Page 16

Summary
 • Introduction to PAMXmY modulation

 • Introduction to LDPC decoding and its pros and cons relative to high
 speed Serdes operation

 • System architecture and processing steps to enable LDPC operation

 • LLR Mapping introduction

 • Summary of coding gain results shows 3.0dB coding gain for
 PAM6m8 LDPC with reasonable LLR Mapping

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
16
 August 19, 2025

## Page 17

Thank You

 IEEE 802.3 New Ethernet Applications Ad Hoc Ethernet for AI
17
 August 19, 2025

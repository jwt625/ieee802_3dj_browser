# Logic baseline proposal for 800GBASE-LR1

## Page 1

Logic baseline proposal for 800GBASE-LR1




 Eric Maniloff, Ian Betty, Sebastien Gareau, James Harley -- Ciena


 Bo Zhang, Kishore Kota, Lenin Patra -- Marvell


 IEEE P802.3dj Interim

 May, 2023  - San Antonio

## Page 2

Supporters

Chongjin Xie - Alibaba                        Di Zhang - Kuaishou
Tony Chan Carusone - Alphawave             Ernest Muhigana – Lumentum
Or Vidal – Alphawave                  Madhu Krishnaswamy - Lumentum
Mike Wingrove - Ciena                     Arash Farhoodfar - Marvell
Hideki Isono - Fujitsu Optical Components    Samuel Liu, Marvell
Ali Ghiasi - Ghiasi Quantum                 Pranay Aiya, Marvell
Cedric Lam - Google                        Zhigang Gong - O Net
Xiang Zhou - Google                        Gurinder Parhar - Source Photonics
Xiang Liu - Huawei                          Frank Chang - Source Photonics
Kechao Huang - Huawei
Peter Stassar – Huawei
Piers Dawe - Nvidia


                                                                         IEEE P802.3dj                                                              2

## Page 3

Overview

• This contribution provides a logic baseline for 800GBASE-LR1 based on a
 BCH inner code
     • This approach provides a power and latency optimized solution for the 802.3dj 800G
    10km single wavelength objective
• The building blocks are presented, to allow a logical baseline to be
 adopted
• Previously, optical budgets have been presented for 800GBASE-LR1 based
 on this FEC scheme
     • https://www.ieee802.org/3/dj/public/23_03/maniloff_3dj_01a_2303.pdf
• The approach defined is compatible with the current OIF 800LR IA, in order
  to allow re-use of the logical architecture
     • Details follow oif2022.340.02 “800LR Baseline Proposal Update“ and oif2022.341.00
     “800LR Proposal updates and discussion”




                                                                         IEEE P802.3dj                                                              3

## Page 4

Data Path Detail


                                                                           MAC/RS
                    MAC/RS                                           800G MII

       800G MII                                                                  800GBASE-R DTE XS
                       MII Extender                                          PMA
      800G MII                                                                              800GAUI
                   800GBASE-R PCS      Type 2                                             Type 3                                                                  PMA
                   PMA                                                                              800GBASE-R PHY XS
         800GAUI
                                                                           800G MII
                   PMA                                                                                800GBASE-R PCS
                    FEC Adaptation                                                                                   FEC Adaptation
                   PMA                                                                  PMA
                  PMD                                                                 PMD

                                                                       MDI              MDI

•  https://www.ieee802.org/3/dj/public/adhoc/optics/0223_OPTX/brown_3dj_optx_adhoc_01a_230222.pdf
•  Either Type 2 or Type 3 can be supported
•  Focus of this contribution is on Type 2
                                                                              IEEE P802.3dj                                                              4

## Page 5

800LR FEC Adaptation



                                         ConvolutionalPCS lane 0                                              BCH Encode
                                             Interleaver
                                                                                                                                                                                                                                           Mapping                                         ConvolutionalPCS lane 1                                                      BCH Encode
                                             Interleaver                                            and                 Frame                                                                                                         Permutation
                                                                                                         ։                                                         DSP
                                      Lane                                                                                                                                                                                                                                                                                                                                                                                                                   Distribution
                                         Convolutional                                          BitPCS lane 31                                                      BCH Encode
                                             Interleaver


                       Synchronous data path maintains Ethernet ± 50 ppm timing



                                                                                IEEE P802.3dj                                                              5

## Page 6

0   1    2    3                        0   1    2    3
                                                                                                   Lane  0
                                                                                                   Lane                                                                                                      1
                                                                                                   Lane                                                                                                      2 0 8 16 24            0 8 20 28Lane Permutation
                                                                                                   Lane  3
                                                                                                   Lane  4
                                                                                                   Lane                                                                                                      5
                                                                                                   Lane                                                                                                      6 1 9 17 25            1 9 21 29
                                                                                                   Lane  7• Purpose: Provides 10bit symbols from 4           Lane  8
                                                                                                   Lane                                                                                                      9 2 10 18 26            2 10 22 30                                                                                                   Lane 10  interleaved RS(544,514) codewords on
                                                                                                   Lane 11
                                                                                                   Lane 12  each lane
                                                                                                   Lane                                                                                                     13
                                                                                                   Lane                                                                                                     14 3 11 19 27            3 11 23 31• Prerequisites: 10bit symbol alignment               Lane 15
                                                                                                   Lane 16
                                                                                                   Lane 17  across lanes. Lane reorder and FEC                                                                                                   Lane 18 4 12 20 28            4 12 16 24
                                                                                                   Lane 19 codeword deskew across lanes is
                                                                                                   Lane 20
                                                                                                   Lane 21  optional                                                                                                   Lane 22 5 13 21 29            5 13 17 25
                                                                                                   Lane 23
                                                                                                   Lane 24• Operates on 4 RS-symbol boundaries
                                                                                                     25
                                                                                                   Lane                                                                                                     26 6 14 22 30            6 14 18 26  across 32 PCS lanes                                                      Lane
                                                                                                   Lane 27
                                                                                                   Lane 28
                                                                                                   Lane                                                                                                     29
                                                                                                   Lane                                                                                                     30 7 15 23 31            7 15 19 27
                                                                                                   Lane 31




                                                                         IEEE P802.3dj                                                              6

## Page 7

FEC Lane Convolutional Interleaver



• Purpose: Ensure each BCH codeword                                                                                                                              0
  contributes no more than one 10-bit RS                     D D D D D D D D D D D D
  symbol to each RS codeword.
                                                                                                                              1           D D D D D D
• One Convolutional Interleaver per PCS

                                                                                                                              2  lane.
• Interleaver has three parallel delay lines
• D represents storage of 40b
• Word width is 4 symbols or 40 bits at I/O


                                   Interleaver Latency of 55 nanoseconds




                   Copyright © 2022 OIF                                     oif2022.340.02                                   7
                                                                               IEEE P802.3dj                                                              7

## Page 8

BCH Encoder

• Purpose: Inner code works in conjunction with outer KP4 FEC to provide a high-
  performance FEC for 800LR
• BCH (126,110) code operates on 11 RS symbols at output of convolutional
  interleaver
• Simple Chase decoders can achieve a pre-FEC BER threshold of ~1.1e-2 for a post-
 KP4 BER of 1e-15
• Code definition:
    § Define 𝑐as a binary vector of length 126, and 𝑐(𝑥) a polynomial of degree 125
  with the coefficients defined by 𝑐(where the bit 0 of 𝑐represents the coefficient of power 125).

    § Then 𝑐is a codeword of the BCH(126,110) code if 𝑐(𝑥) is divisible by the binary polynomial

       𝑔𝑥= 𝑥!" + 𝑥!# + 𝑥!! + 𝑥!$ + 𝑥% + 𝑥& + 𝑥' + 𝑥( + 𝑥+ 1



                                                                         IEEE P802.3dj                                                              8

## Page 9

Additional details in oif2022.341.00,
                                                                                  “800LR Proposal updates and discussion” Symbol Mapping and Polarization Distribution





                                                           shuffled





                                                                    To DP-QAM16 mapper

• The RS symbols encoded by each BCH encoder are shuffled to improve burst tolerance
• 4 contiguous lanes are mapped to XI/XQ/YI/YQ of 63 DP-QAM16 symbols (shown as red box in the accompanying
   figure)
• Mapping ensures bits from each BCH codeword are distributed among polarization and constellation points

                                                                                  IEEE P802.3dj                                                              9

## Page 10

Mapping to DP-QAM16 symbols


• Suppose bits of BCH encoder output for time 𝑘and lane 𝑝(for 𝑝= 0,1, ⋯31) are denoted:
      ),+,  ),+, ⋯,  ),+,  ),+,  ),+,     ),+ where the information bits are denoted  ),+,  ),+, ⋯,  ),+ and the   𝑏$   𝑏!      𝑏!$% 𝑐$   𝑐!  ⋯𝑐!'                                     𝑏$   𝑏!      𝑏!$%
  check/parity bits are denoted  ),+,  ),+,     ),+                              𝑐$   𝑐!  ⋯𝑐!'
• Bit shuffling: Information bit q of lane 𝑝is rotated to position 𝑞+ 20 ∗𝑝%110 prior to mapping
                     )                           ),,                                          ),,,                                               ),,,                                                       ),,,• Mapping: Suppose 𝑆, =  𝑠-.                            𝑠-/                                       𝑠0.                                    𝑠0/  denote the DP-QAM16 symbols (prior to pilot insertion) for 𝑙=
  0,1, ⋯, 503
           ),,                                                                                                                       ,                   ,
     • 𝑠-.  is formed from bits 2 ∗𝑙%63 + 𝑙%2, 2 ∗𝑙%63 + 𝑙+ 1 %2 of lane 4 ∗   + (2𝑙+  %2)%4                                                                                  "(          1
           ),,                                                                                                                        ,                   ,
     • 𝑠-/ is formed from bits 2 ∗𝑙%63, +𝑙%2, 2 ∗𝑙%63 + 𝑙+ 1 %2 of lane 4 ∗   + 2𝑙+  %2 + 1 %4                                                                                  "(           1
           ),,                                                                                                                        ,                   ,
     • 𝑠-.  is formed from bits 2 ∗𝑙%63 + 𝑙%2, 2 ∗𝑙%63 + 𝑙+ 1 %2 of lane 4 ∗   + 2𝑙+  %2 + 2 %4                                                                                  "(           1
           ),,                                                                                                                       ,                   ,
     • 𝑠0/ is formed from bits 2 ∗𝑙%63, +𝑙%2 2 ∗𝑙%63 + 𝑙+ 1 %2 of lane 4 ∗   + 2𝑙+  %2 + 3 %4                                                                                  "(           1



                                                                                     IEEE P802.3dj                                                            10

## Page 11

800LR DSP Frame

  •  Pilots are included in 1 of 64 symbols (one pilot symbol, 63 payload symbols.)
        •  63 payload symbols is an easy multiple for BCH(126,110), no RES (padding) needed
  •  DSP Frame is 96*64= 6144 symbols including 96 pilots.
  •  The pilot sequence is a PRBS9 pattern initialized at the beginning of the DSP Frame.
        •  Seed value for pilot reset is chosen to ensure DC balance.
  •  Each DSP Frame is aligned to 32 (126,110) BCH codewords and aligned to the 32 FEC lanes.
  •  This simplified frame relative to 800ZR, reduces latency by allowing clock domain crossings to be avoided
    through bus width adjustments.


Reset Pilot Sequence


                                                                      Light DSP Frame for (126,110) BCH code


              1               63              1               63              1               63             ● ● ●     1               63


                         64 symbols                       64 symbols                       64 symbols                                       64 symbols

                                                                  96x64=6144 Symbols





                                                                               IEEE P802.3dj                                                            11

## Page 12

Pilot Sequence

• Pilot symbols are implemented on the outer symbols of the dual pol
 16QAM constellation, allowing robust framing to a DP QPSK
  constellation
• The pilot sequence is a fixed 96 symbol sequence from a PRBS9





                                                                         IEEE P802.3dj                                                            12

## Page 13

Timing Overview


                                   1                    |        126/110                   |   64/63

                                         ConvolutionalPCS lane 0                                              BCH Encode
                                             Interleaver
                                                                                                                                                                                                                                           Mapping                                         ConvolutionalPCS lane 1                                                      BCH Encode
                                             Interleaver                                            and                 Frame                                                                                                         Permutation
                                                                                                         ։                                                         DSP
                                      Lane                                                                                                                                                                                                                                                                                                                                                                                                                   Distribution
                                         Convolutional                                          BitPCS lane 31                                                      BCH Encode
                                             Interleaver





                                                                                IEEE P802.3dj                                                            13

## Page 14

Summary

• A baseline proposal for the 800GBASE-LR1 logical implementation is
 presented
• This baseline provides a low power and latency solution for an
 optimized coherent interface for 800GBASE-LR1
• This logical approach can also be applied to 800GBASE-ER1





                                                                         IEEE P802.3dj                                                            14

## Page 15

Thanks!





                                                                         IEEE P802.3dj                                                            15

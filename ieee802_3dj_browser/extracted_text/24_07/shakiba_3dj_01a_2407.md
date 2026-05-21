# MLSE Sequence Truncation Implementation Penalty

## Page 1

MLSE Sequence Truncation Implementation
  Penalty





   Hossein Shakiba
   Huawei Technologies Canada
   July 2024





July 2024                                                       IEEE 802.3 Plenary

## Page 2

Supporter(s)

Upen Reddy Kareti (Cisco Systems Inc.)





  July 2024                                                       IEEE 802.3 Plenary                                         2

## Page 3

Outline

Motivation

Introduction

Sequence Truncation

Sequence Truncation in Equation U1.c

Data from Test Channels

Options

Summary and Conclusion

Back-up Slides



  July 2024                                                       IEEE 802.3 Plenary                                         3

## Page 4

Motivation

MLSE implementation penalty is still TBD in Draft 1.1 (𝑄in Equation 178A-36)

It is one of the open “Big Ticket Items” after comment resolutions in June Electronic Interim
  (lusted_3dj_elec_01_240620.pdf)

In shakiba_3dj_01a_2403.pdf the following implementation issues were listed and analyzed:
  Pre-screening
  Sequence Truncation
  𝛼Mismatch
  Quantization Noise

This contribution highlights sequence truncation as the primary implementation constraint
  specific to MLSE and proposes an analytic approach to quantify it

Presented data is based on COM version “com_ieee8023_93a_460beta3_hs1p0”
  Customization is to include implementation penalty due to truncation

  July 2024                                                       IEEE 802.3 Plenary                                         4

## Page 5

Introduction

Pre-screening provides a means of removing the MLSE ∆𝐶𝑂𝑀improvement if the pre-MLSE
  signal quality is not suitable for clock recovery

  It’s been implemented in the COM code by ignoring MLSE and setting ∆𝐶𝑂𝑀= 0 if 𝐷𝐸𝑅before MLSE is higher
    than a set threshold (defaulted to 1E-2)

Contributions shakiba_3dj_01a_2403.pdf and shakiba_3dj_02_2405.pdf demonstrated that
  quantization noise impact goes well beyond MLSE and suggested a direct method to include it
  as a new noise component at the COM and system modeling levels

Contribution healey_3dj_01b_2405.pdf also recognized the importance of quantization noise
 and discussed the above and another approach to account for it

  This contribution appears to favour the other approach that uses eta_0 as a knob to mimic the effect

Currently, 𝛼mismatch is not recognized as a critical concern


  July 2024                                                       IEEE 802.3 Plenary                                         5

## Page 6

Sequence Truncation

One of the practical simplifications to MLSE is to limit length of the sequence

There are several ways this can be implemented, but they all share a similar concept

The case considered here for analysis is the case where the sequence processing and trace-
  back are both limited to a truncated length

As a result:

1)  Error events shorter than 𝑡𝑟𝑢𝑛𝑐will still be entirely processed and Equation U1.c directly
    applies

  Equation U1.c executes to its first 𝑡𝑟𝑢𝑛𝑐−1 terms

2) Longer error events will be partially processed and in Equation U1.c:

 The MLSE sequence noise will have 𝑡𝑟𝑢𝑛𝑐terms

 The PDF convolution expression iterates 𝑡𝑟𝑢𝑛𝑐−1 times

 The correlation matrix 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸truncates to a 𝜌𝑛𝑜𝑖𝑠𝑒,𝑡𝑟𝑢𝑛𝑐𝐸𝐸𝑡𝑟𝑢𝑛𝑐× 𝑡𝑟𝑢𝑛𝑐sub-matrix

  July 2024                                                       IEEE 802.3 Plenary                                         6

## Page 7

Sequence Truncation in Equation U1.c*



                                                                                          𝑗    1             𝑥     1           𝑥
                                         𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒𝑥∗conv𝑖=2 1−𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 1−𝛼∗ 𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 𝛼                , 𝑗< 𝑡𝑟𝑢𝑛𝑐
                      𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸𝑥=                                                                                                 𝑡𝑟𝑢𝑛𝑐  1             𝑥
                                        𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑡𝑟𝑢𝑛𝑐𝐸𝐸𝑥= 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒𝑥∗conv𝑖=2  1−𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒  1−𝛼   𝑗≥𝑡𝑟𝑢𝑛𝑐


                                                                       𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸 𝑗+ 1 × 𝑗+ 1                                 , 𝑗< 𝑡𝑟𝑢𝑛𝑐
                                      𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸=
                                                    𝜌𝑛𝑜𝑖𝑠𝑒,𝑡𝑟𝑢𝑛𝑐𝐸𝐸= 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  1: 𝑡𝑟𝑢𝑛𝑐×  1: 𝑡𝑟𝑢𝑛𝑐   𝑗≥𝑡𝑟𝑢𝑛𝑐





                                                                                                3                                                                                          3
                                  𝑗−1                                trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  2              𝐿−1 𝑡𝑟𝑢𝑛𝑐−1                                     trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑡𝑟𝑢𝑛𝑐𝐸𝐸  2                      𝑡𝑟𝑢𝑛𝑐−1 𝐿−1
   𝐷𝐸𝑅𝑀𝐿𝑆𝐸,𝑡𝑟𝑢𝑛𝑐≈  𝑗=1               𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  −𝐴𝑠                  + 𝐿               𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑡𝑟𝑢𝑛𝑐𝐸𝐸  −𝐴𝑠                                  𝐿                                                                    𝐿
                                                                                     𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸                                                                   𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑡𝑟𝑢𝑛𝑐𝐸𝐸

  * Rewritten format based on the Draft 1.0 comments (Annex 178A)

This leads to a sequence truncation penalty of:


                                                                               −1
                                                                                 𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒 𝐷𝐸𝑅𝑀𝐿𝑆𝐸
                                     𝑄𝑡𝑟𝑢𝑛𝑐≈20 log10     −1
                                                                              𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒 𝐷𝐸𝑅𝑀𝐿𝑆𝐸,𝑡𝑟𝑢𝑛𝑐

Which is basically the reduction in SNR due to truncation

  July 2024                                                       IEEE 802.3 Plenary                                         7

## Page 8

Test Results* – Without Truncation

With the latest COM version (mostly MMSE RxFFE changes and MLSE updates), for the test
  cases equation U1.c results in an MLSE ∆𝐶𝑂𝑀with Min = 0.93dB, Max = 2.04dB, and Ave =
  1.56dB (still no MLSE implementation penalty, 𝑄= 0)





  * For the test channels see the Appendix
  July 2024                                                       IEEE 802.3 Plenary                                         8

## Page 9

Test Results – With Truncation, Overall Picture

There is a trade off between performance vs. complexity and latency (reasons for truncation)

Data supports why implementations have
  usually chosen truncating to no less than 10

Some implementations have chosen around
 20

Truncating in the range of 10-20 seems to be
  a reasonable choice

For our purpose, with some pessimism, the
  lower end of the range (~ 10-15) may be
  considered



  July 2024                                                       IEEE 802.3 Plenary                                         9

## Page 10

Test Results – With Truncation, Versus IL





Generally speaking, truncation penalty increases with insertion loss

The slight drops at the high loss end are from cases that most likely fail anyway
This is a trend that many people may expect and may like 

  July 2024                                                       IEEE 802.3 Plenary                                        10

## Page 11

Test Results – With Truncation, 𝒕𝒓𝒖𝒏𝒄= 𝟖





         MLSE ∆𝑪𝑶𝑴                                                        MLSE ∆𝑪𝑶𝑴
         Min = 0.93 dB                                                          Min = 0.25 dB
        Max = 2.04 dB                                                     Max = 1.47 dB
         Ave = 1.56 dB                                                              Ave = 0.95 dB



A truncation length of 8 penalizes MLSE by an average of 0.61dB

The resulting ∆𝐶𝑂𝑀averages to 0.95dB, concentrated around 30-40dB IL, which is a critical
  range where MLSE has the most impact

  July 2024                                                       IEEE 802.3 Plenary                                        11

## Page 12

Test Results – With Truncation, 𝒕𝒓𝒖𝒏𝒄= 𝟏𝟎





         MLSE ∆𝑪𝑶𝑴                                                        MLSE ∆𝑪𝑶𝑴
         Min = 0.93 dB                                                          Min = 0.73 dB
        Max = 2.04 dB                                                     Max = 1.54 dB
         Ave = 1.56 dB                                                              Ave = 1.24 dB



A truncation length of 10 penalizes MLSE by an average of 0.32dB

The resulting ∆𝐶𝑂𝑀averages to 1.24dB, concentrated around 30-40dB IL, which is a critical
  range where MLSE has the most impact

  July 2024                                                       IEEE 802.3 Plenary                                        12

## Page 13

Test Results – With Truncation, 𝒕𝒓𝒖𝒏𝒄= 𝟏𝟐





         MLSE ∆𝑪𝑶𝑴                                                        MLSE ∆𝑪𝑶𝑴
         Min = 0.93 dB                                                          Min = 0.79 dB
        Max = 2.04 dB                                                     Max = 1.69 dB
         Ave = 1.56 dB                                                              Ave = 1.41 dB



A truncation length of 12 penalizes MLSE by an average of 0.16dB

The resulting ∆𝐶𝑂𝑀averages to 1.41dB, concentrated around 30-40dB IL, which is a critical
  range where MLSE has the most impact

  July 2024                                                       IEEE 802.3 Plenary                                        13

## Page 14

Options

The following options have been discussed for including the MLSE implementation penalty
  (𝑄in equation 178A-36):

  1)  Subtract an agreed upon fix amount (𝑄𝑐𝑡𝑒) from ∆𝐶𝑂𝑀(𝑄= 𝑄𝑐𝑡𝑒)
        Difficult to justify and partially defeating the prospect of calculating ∆𝐶𝑂𝑀using U1.c on a case basis

  2)  Limit ∆𝐶𝑂𝑀to an agreed upon maximum value (∆𝐶𝑂𝑀𝑚𝑎𝑥)
                  0                        , ∆𝐶𝑂𝑀≤∆𝐶𝑂𝑀𝑚𝑎𝑥     (𝑄=         ∆𝐶𝑂𝑀−∆𝐶𝑂𝑀𝑚𝑎𝑥     , ∆𝐶𝑂𝑀> ∆𝐶𝑂𝑀𝑚𝑎𝑥)

        Difficult to justify and partially defeating the prospect of calculating ∆𝐶𝑂𝑀using U1.c on a case basis

  3)  Derate ∆𝐶𝑂𝑀by an agreed upon factor (𝑄∝∆𝐶𝑂𝑀)

        Difficult to justify and partially defeating the prospect of using U1.c to calculate ∆𝐶𝑂𝑀

  4)  Use the proposed method in this contribution and use the truncation SNR penalty (𝑄𝑡𝑟𝑢𝑛𝑐in slide 7) as 𝑄
      with an agreed upon value for 𝑡𝑟𝑢𝑛𝑐

     Same justification and inline with the prospect and methodology of calculating ∆𝐶𝑂𝑀using U1.c

  July 2024                                                       IEEE 802.3 Plenary                                        14

## Page 15

Summary and Conclusion

MLSE implementation penalty is still TBD (𝑄in Equation 178A-36)

This contribution extended the same analysis approach of calculating MLSE ∆𝐶𝑂𝑀using U1.c
  to calculating the MLSE sequence truncation penalty, 𝑄𝑡𝑟𝑢𝑛𝑐

With the view of truncation being the primary reason for MLSE implementation constraint,
  𝑄𝑡𝑟𝑢𝑛𝑐can represent 𝑄in equation 178A-36

This option is preferred over the other options of using a constant penalty, limiting ∆𝐶𝑂𝑀to a
 maximum value, or derating ∆𝐶𝑂𝑀

The option is inline with the method and analysis used to calculate MLSE ∆𝐶𝑂𝑀using U1.c

Contributions are encouraged to agree upon the method and parameters



  July 2024                                                       IEEE 802.3 Plenary                                        15

## Page 16

Backup Slides





July 2024                                                       IEEE 802.3 Plenary                                        16

## Page 17

Test Channels (KR/CR)



           Channel #                                Channel Source

              1       https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_03_230629.zip

              2       https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_04_230629.zip

             3 – 7     https://www.ieee802.org/3/dj/public/tools/CR/kocsis_3dj_02_2305.zip

            8 – 34     https://www.ieee802.org/3/dj/public/tools/KR/mellitz_3dj_02_elec_230504.zip

            35 – 40    https://www.ieee802.org/3/dj/public/tools/CR/shanbhag_3dj_01_2305.zip

            41 – 44    https://www.ieee802.org/3/dj/public/tools/KR/shanbhag_3dj_02_2305.zip

            45 – 80    https://www.ieee802.org/3/dj/public/tools/KR/weaver_3dj_02_2305.zip

            81 – 88    https://www.ieee802.org/3/dj/public/tools/KR/weaver_3dj_elec_01_230622.zip

              89      https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_07_2309.zip

            90 – 96    https://www.ieee802.org/3/dj/public/tools/KR/akinwale_3dj_01_2310.zip

           97 – 100    https://www.ieee802.org/3/dj/public/tools/CR/akinwale_3dj_02_2311.zip

           101 – 112   https://www.ieee802.org/3/dj/public/tools/CR/weaver_3dj_02_2311.zip


July 2024                                                       IEEE 802.3 Plenary                                        17

## Page 18

COM Config





July 2024                                                       IEEE 802.3 Plenary                                        18

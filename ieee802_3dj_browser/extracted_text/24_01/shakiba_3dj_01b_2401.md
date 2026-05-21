# Further on Possibilities of the MLSE Proposal

## Page 1

Further on Possibilities of the MLSE Proposal





   Hossein Shakiba
   Huawei Technologies Canada
   January 2024





January 2024                                                    IEEE 802.3 Interim

## Page 2

Outline

Introduction

Summary of the Proposal

Previous Contribution

Equation Options

Test Channels

Com Configuration and Version

Test Channel Results

White or Colored Noise?

Actual or Gaussian Noise?

Summary and Conclusions

Backup Slides (Noise Shaping and Correlation)

  January 2024                                                    IEEE 802.3 Interim                                         2

## Page 3

Introduction

Defining MLSE for COM reference receivers was highlighted as one of the priorities in phase 1
  (lusted_3dj_elec_01_231207.pdf)

1st priority is to agree if MLSE representation is needed to be a part of the reference receiver

January 11th 2024 dj ad hoc Straw Polls 6-9 were favorable particularly for CR/KR:





  January 2024                                                    IEEE 802.3 Interim                                         3

## Page 4

Introduction

2nd priority is to find the best practical approach to achieve the 1st goal

Considered options:
  A.  Use MLSE DCOM calculations based on the existing proposal
  B.  Use MLSE coding gain as a rough estimate
  C.  Relax COM margin by a constant amount

January 11th 2024 dj ad hoc Straw Poll 10 favored Option A:





Next step is to further explore possibilities offered by Option A
  January 2024                                                    IEEE 802.3 Interim                                         4

## Page 5

Summary of the Proposal (Option A)

In its nutshell, the proposed method calculates
 SNR advantage if the 1-tap DFE is replaced with                       FromFrom Step1Step1

                                                                                                                Step 2  a 1+aD MLSE (a is the DFE tap)

The proposal uses analysis to derive equations                                                                                                                                                              (DER)                                                                                              DER needed to calculate this DSNR                                                                                                   Improvement                                                                                                                                                              Ratio
DSNR is calculated depending on the channel               Error
                                                                                              Step 3                                Step 4 and noise characteristics
                                                                                                               Step 5                                                                                                                                                                                                                                                            DetectorThe proposal offers equation options based on                           DSNR
  the thoroughness vs. complexity trade-off                              Step 6
                                                      DCOM = DSNR – IP          Coding Gain
                                                                                                  SNR →∞
An MLSE implementation penalty (IP) (method
 and value TBD) de-rates DSNR to yield DCOM                                                                                                Signal to Noise Ratio (SNR) [dB]

  January 2024                                                    IEEE 802.3 Interim                                         5

## Page 6

Previous Contributions

For details of the analysis and derivation of equations refer to:

                     Date                       Content                         Reference Contribution

            November 2022          Original Proposal                    shakiba_3df_01a_2211.pdf

              January 2023            Further Details                      shakiba_3dj_01_230116.pdf

              February 2023          Recap                              shakiba_3dj_elec_01_230223.pdf

              February 2023              First COM Matlab Code               mellitz_3dj_elec_01a_230223.pdf

                April 2023                   First Update (U1.a, U1.b, U1.c)        shakiba_3dj_elec_01_230420.pdf

                April 2023            MLSE Error Propagation              shakiba_3dj_elec_02_230420.pdf

              January 2024           Recap and Test Data                 shakiba_3dj_elec_01a_240104.pdf

              January 2024            Executive Summary                  shakiba_3dj_elec_01a_240111.pdf

In particular:

  shakiba_3df_01a_2211.pdf suggested considering an implementation penalty at a later stage
  shakiba_3dj_elec_01_230420.pdf explains three methods for calculating DCOM (IP not included)
  shakiba_3dj_elec_01a_240111.pdf adds the implementation penalty as the last step in calculating DCOM

  January 2024                                                    IEEE 802.3 Interim                                         6

## Page 7

Current MLSE in Matlab COM Function v4.0 Beta1L (U0)

The original equations of the proposal is coded in COM function v4.0

The code methodically executed the steps by which the MLSE COM analysis was conducted
 and presented (steps 1-5)

Step 6 (implementation penalty) was not included at the time

This first version used SER rather than DER and must be updated as per next slides

Skipping the interim steps, purposely included for clarity of the analysis description, the
  calculations boil down to:

                                    ∞        𝑗                                                              Intermediate parameter
                            𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2  𝑗3   1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒𝐴𝑠 1 + 𝑗−1  1 −𝛼2 + 𝛼2                      directly calculated form the
                                               4
                                                      𝑗=1                                                             COM-generated data


                                            1                      1                     ∆𝐶𝑂𝑀≈20 log10     𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1   1 −1 𝐷𝐸𝑅𝑀𝐿𝑆𝐸  + 𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒  1 −2𝛼𝐴𝑠
                                                 𝐴𝑠            2         3

  January 2024                                                    IEEE 802.3 Interim                                         7

## Page 8

Equation Options

Based on the feedback, the following updated equations were provided
  (shakiba_3dj_elec_01_230420.pdf):

U1.a) DCOM equation was updated based on target DER (as opposed to SER)

U1.b) A more comprehensive MLSE noise PDF was employed in the DCOM equation

U1.c)  Effect of noise coloring was analyzed and added to the DCOM equation

Equation U0 is no-longer an option and should be updated (including COM Matlab function)

The intend of this contribution is to provide background information and gauge support on
 one of the above equation options

If during this process a more compelling option emerges, it can be considered


  January 2024                                                    IEEE 802.3 Interim                                         8

## Page 9

Equation Option U1.a (Baseline from Hereon)

Changes the target from SER (U0) to DER

This is the minimum update to implement

                                    ∞      𝑗                                                               Intermediate parameter                                               3
                            𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2        1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒𝐴𝑠 1 + 𝑗−1 1 −𝛼2 + 𝛼2                      directly calculated form the
                                               4
                                                       𝑗=1                                                            COM-generated data


                                                     1                             ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1   1 −2 𝐷𝐸𝑅𝑀𝐿𝑆𝐸  −𝐼𝑃
                                                           𝐴𝑠            3

This is even simpler than U0 and executes at no noticeable time:

The analysis is based on assuming the same input noise PDF/CDF profile for MLSE noise for all
  error events (𝑗) but scaling SNR individually for each event by a ratio of 1 + 𝑗−1 1 −𝛼2 + 𝛼2

This is a simplifying compromise to reduce the computation complexity


  January 2024                                                    IEEE 802.3 Interim                                         9

## Page 10

Equation Option U1.b

Built on U1.a (maintains DER target)

Uses an improved method to calculate the MLSE noise PDF/CDF profile individually for every
  error event (𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸/ 𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸)


                                   ∞       𝑗
                                              3
                           𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2        1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸𝐴𝑠1 + 𝑗−1  1 −𝛼2 + 𝛼2
                                              4
                                                     𝑗=1
                                                                                                                             Intermediate parameter
                                                                                                                                                  directly calculated form the
  where 𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸is calculated from 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸:                                                                                                               COM-generated data


                                                                                              𝑗
                             𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸𝑥= 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒𝑥∗conv𝑖=2 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 𝑥  1 −𝛼  ∗𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 𝑥𝛼


                                                     1                             ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1   1 −2 𝐷𝐸𝑅𝑀𝐿𝑆𝐸  −𝐼𝑃
                                                           𝐴𝑠            3

Less compromised than U1.a at the expense of more computation

Still runs very fast:

  January 2024                                                    IEEE 802.3 Interim                                        10

## Page 11

Equation Option U1.c

Built on U1.b (maintains DER target and improved MLSE noise calculation)

Adds noise coloring effect by calculating the noise PSD and correlation matrix

                                                                                                              3
                                 ∞       𝑗                                                 2                                                                                         trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸                                           3
                         𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2        1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  𝐴𝑠
                                           4
                                                  𝑗=1                                                                                                        𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸

                                                     1                             ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1   1 −2 𝐷𝐸𝑅𝑀𝐿𝑆𝐸  −𝐼𝑃
                                                           𝐴𝑠            3
Uses the same MLSE noise PDF/CDF profile of U1.b, but calculates SNR with noise coloring

Some simplification as the MLSE noise PDF/CDF with coloring is not analytically computable

Nevertheless, less compromised than U1.b at the expense of a little more computation

For more information on noise coloring and correlation see shakiba_3dj_elec_01_230420.pdf
 and also the backup slides
                                                              * Run time is dominated by reading s4p files for
Still runs reasonably fast*:                                     calculating noise filters. Expected run time after
                                                                                                  full integration with COM code is ~0.2s.
  January 2024                                                    IEEE 802.3 Interim                                        11

## Page 12

Summary of Equation Options



                                               Execution
               Equation                                      Reference
                                 Rating        Runtime                            Description
                Option                                               Slide
                                                Estimate

                 U1.a         Good         ~ 20ms           9         Baseline

                                                                         U1.a + Improved MLSE
                 U1.b            Better         ~ 80ms          10
                                                                               noise calculation

                  U1.c            Best         ~ 200ms          11       U1.b + Noise coloring





January 2024                                                    IEEE 802.3 Interim                                        12

## Page 13

Test Channels


           Channel #                                Channel Source

              1       https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_03_230629.zip

              2       https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_04_230629.zip

             3 – 7     https://www.ieee802.org/3/dj/public/tools/CR/kocsis_3dj_02_2305.zip

            8 – 34     https://www.ieee802.org/3/dj/public/tools/KR/mellitz_3dj_02_elec_230504.zip

            35 – 40    https://www.ieee802.org/3/dj/public/tools/CR/shanbhag_3dj_01_2305.zip

            40 – 44    https://www.ieee802.org/3/dj/public/tools/KR/shanbhag_3dj_02_2305.zip

            45 – 80    https://www.ieee802.org/3/dj/public/tools/KR/weaver_3dj_02_2305.zip

            80 – 88    https://www.ieee802.org/3/dj/public/tools/KR/weaver_3dj_elec_01_230622.zip

              89      https://www.ieee802.org/3/dj/public/tools/CR/lim_3dj_07_2309.zip

            90 – 96    https://www.ieee802.org/3/dj/public/tools/KR/akinwale_3dj_01_2310.zip

           97 – 100    https://www.ieee802.org/3/dj/public/tools/CR/akinwale_3dj_02_2311.zip

           101 – 112   https://www.ieee802.org/3/dj/public/tools/CR/weaver_3dj_02_2311.zip



January 2024                                                    IEEE 802.3 Interim                                        13

## Page 14

Test Channels





                                                                                                                                 X
                                                                                                                        X                                                                                                                                X





IL (channel only) ranges from 17.9dB to 36.6dB (average 27.5dB)

For channels 104, 111, and 112 COM function did not converge
  Failed to find the floating tap locations:




  January 2024                                                    IEEE 802.3 Interim                                        14

## Page 15

COM Configuration and Version





                                               COM Version: com_ieee8023_93a_420beta3L
                                                Calculates MLSE DCOM based on SER (U0)
                                               COM Version: com_ieee8023_93a_420beta3L_hs1p0
                                                Calculates MLSE DCOM based on SER (U0), DER (U1.a), with the
                                                               improved MLSE noise for white (U1.b) and colored (U1.c)
                                                Will be made available if there is interest
                                               Both versions also calculate for Gaussian noise scenarios
                                                Implementation penalty still not included
January 2024                                                    IEEE 802.3 Interim                                        15

## Page 16

Test Channel Results – U0

U0 should be discarded, this slide is FYI if you have already used COM function MLSE





                                                                                Discard



Currently COM function ignores MLSE and reports DCOM = 0 if the original COM is negative
As a result 16 cases were not considered for MLSE calculations (also removed in next slides)
  Channels: 3, 4, 37, 39, 40, 89, 91, 92, 97, 98, 99, 100, 102, 103, 108, 110
If needed, this screening can be relaxed to allow more channels to be considered
Implementation penalty not applied
  January 2024                                                    IEEE 802.3 Interim                                        16

## Page 17

Test Channel Results – Updating to U1.a, U1.b, U1.c


IP not applied



                                                      U1.a
                            U0                                              U1.a
                                   Discard                                     Good





      U1.b                                              U1.c
                                U1.b                                              U1.c
                                    Better                                               Best


  January 2024                                                    IEEE 802.3 Interim                                        17

## Page 18

Test Channel Results – U1.a, U1.b, U1.c vs. U0

U0 should be discarded, this slide is FYI if you have already used COM function MLSE
Updated equations on average predict less DCOM

Gap widens as updates
  kick in

MLSE becomes more
  channel dependent
  as updates kick in

Noise coloring makes the
 most effect and in some
  cases gives better results

Suggests favoring U1.b                                          U0                   U1.a                 U1.b                   U1.c                                                                                [dB]             (Currently Reported       (Excludes Error        (U1.a + Improved         (U1.b + Noise
 and U1.c over U1.a                                              by the COM Function)       Propagation)        MLSE Noise PDF)            Coloring)
                                                 DCOM (Average)              2.14                    1.98                    1.87                    1.82
IP not applied                                          Difference (Average)            0                      -0.16                    -0.27                    -0.32
  January 2024                                                    IEEE 802.3 Interim                                        18

## Page 19

White (U1.b) or Colored (U1.c)?

From the test channel results:





Correlation between DCOM calculated with (U1.c) and without (U1.b) noise coloring is weak

It is a good idea to include the effect of noise coloring (U1.c)

Implementation penalty not applied

  January 2024                                                    IEEE 802.3 Interim                                        19

## Page 20

Actual or Gaussian Noise?

Is using Gaussian noise PDF instead of the actual PDF something to consider?





Using the actual noise PDF (as calculated by the COM function) makes more sense as the
  accuracy of the MLSE calculator improves

These test channel results do not guarantee results for other channels

COM calculates and is fundamentally based on the actual noise PDF, there is no compelling
  reason to use Gaussian (may still help to use as a reference to crosscheck and debug)

Implementation penalty not applied
  January 2024                                                    IEEE 802.3 Interim                                        20

## Page 21

Summary and Conclusions

Representing MLSE in COM reference receiver for CR/KR was supported by a straw poll

Using the MLSE proposal was supported by a straw poll

The proposal provides possibility to choose from three equation options based on the
  thoroughness vs. complexity trade-off

These three equation options were presented and compared using data from a set of test
  channels (93 yielded out of 112 channels)

Three equation options include an MLSE implementation penalty (TBD)

A customized version of the COM function that supports three equation options and runs
  reasonably fast is available (if there is interest)

 Code quickly put together, not optimized, and currently requires Matlab toolboxes for non-essential functions

Need consensus to refine which equation option to use

  January 2024                                                    IEEE 802.3 Interim                                        21

## Page 22

Backup Slides





January 2024                                                    IEEE 802.3 Interim                                        22

## Page 23

Noise Filters and Correlation Matrix

Correlation matrix 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸is calculated from the correlation coefficients of the noise:

                                  1       −1 −𝛼𝜌1        + 1 −𝛼𝜌2       ⋯        −1 𝑗+1𝛼𝜌𝑗                                                                                                                                       Correlation
                   −1 −𝛼𝜌−1        1 −𝛼2       −1 −𝛼2𝜌1      ⋯      −1 𝑗𝛼1 −𝛼𝜌𝑗−1                                                                                                                                            coefficients in RED
                       𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸= + 1 −𝛼𝜌−2   −1 −𝛼2𝜌−1            1 −𝛼2       ⋯     −1 𝑗−1𝛼1 −𝛼𝜌𝑗−2                                                                                                                             are due to noise                                                             ⋮                           ⋮                                  ⋮                                                                                                                                                                               ⋮
                         −1 𝑗+1𝛼𝜌−𝑗  −1 𝑗𝛼1 −𝛼𝜌−𝑗−1   −1 𝑗−1𝛼1 −𝛼𝜌−𝑗−2    ⋯             𝛼2                       coloring.

Correlation coefficients are obtained from inverse Fourier transform of the overall noise PSD:

                            𝑅𝑁𝑁𝜏= 𝐹−1 𝑃𝑆𝐷𝑛𝑜𝑖𝑠𝑒

Noise PSD is obtained as power sum of the individual noise PSDs, each calculated based on
  their corresponding shaping filters (next slides)

                                 𝑃𝑆𝐷𝑛𝑜𝑖𝑠𝑒= 𝑃𝑆𝐷𝑁+ 𝑃𝑆𝐷𝑇𝑋+ 𝑃𝑆𝐷𝑋𝑇+ 𝑃𝑆𝐷𝐼𝑆𝐼+ 𝑃𝑆𝐷𝐽

There is calculation overlap with the method recently considered or RX FFE optimization
  (healey_3dj_elec_01a_240111.pdf) that cane be leveraged
  January 2024                                                    IEEE 802.3 Interim                                        23

## Page 24

Noise Shaping Filters – eta0

Appendix 93A:





Now RX FFE should be added, similar to (93A-21) for TX:

                                                                                                Need a similar expression for RX FFE

eta0 noise coloring filter:

                                                                                  RX Colored Noise
                               White Noise     𝐻𝑟𝑓       𝐻𝑐𝑡𝑓𝑓       𝐻𝑟𝑥𝑓𝑓𝑒𝑓          with Power 𝜎𝑁2
                                                                                         and 𝑃𝑆𝐷𝑁



  January 2024                                                    IEEE 802.3 Interim                                        24

## Page 25

Noise Shaping Filters – TX SNR

Appendix 93A:





Now RX FFE should be added, similar to (93A-21) for TX:

                                                                                                Need a similar expression for RX FFE

TX noise coloring filter:

                                                       Thru Channel
                                                                                                        TX SNR Colored Noise
                                                     𝑓     𝐻𝑟𝑓      𝐻𝑐𝑡𝑓𝑓      𝐻𝑟𝑥𝑓𝑓𝑒𝑓            with Power 𝜎𝑇𝑋2    White Noise    𝑋𝑓      𝐻𝑓𝑓𝑒𝑓     𝐻𝑡𝑓       𝐻210
                                                                                                           and 𝑃𝑆𝐷𝑇𝑋
  January 2024                                                    IEEE 802.3 Interim                                        25

## Page 26

Noise Shaping Filters – Xtalk

Appendix 93A:





Now RX FFE should be added, similar to (93A-21) for TX:

                                                                                                Need a similar expression for RX FFE
Xtalk noise coloring filter:                                                                Xtalk Channels
                                                                                                                                                  Xtalk Colored Noise
                                                                                                      Power                       2            𝑋𝑓                          𝐻𝑓𝑓𝑒𝑓                                                                    𝐻𝑐𝑡𝑓𝑓                                                                                  𝐻𝑟𝑥𝑓𝑓𝑒𝑓                               𝑘𝑓                                𝐻𝑡𝑓                                                𝐻𝑟𝑓White Noise                                                     𝐻21                                                                                                                                   with Power 𝜎𝑋𝑇            𝑋𝑓                         𝐻𝑓𝑓𝑒𝑓                                                                   𝐻𝑐𝑡𝑓𝑓                                                                                  𝐻𝑟𝑥𝑓𝑓𝑒𝑓                               𝑘𝑓                               𝐻𝑡𝑓                                               𝐻𝑟𝑓                                                                                         Sum                                                    𝐻21
                                                                                                                      and 𝑃𝑆𝐷𝑋𝑇
  January 2024                                                    IEEE 802.3 Interim                                        26

## Page 27

Noise Shaping Filters – ISI and Jitter

Appendix 93A:



ISI and jitter noises are assumed to remain white, but within the Nyquist bandwidth


                                                                                                                                   Arbitrary and reasonable choice

ISI noise filter:
                                                                                                                                    ISI Noise
                                                                    4th-order Nyquist LPF         Nyquist BW White
                                      White Noise                                                     2
                                            𝐻𝑟𝑓                  with Power 𝜎𝐼𝑆𝐼
                                                                                  and 𝑃𝑆𝐷𝐼𝑆𝐼
Jitter noise filter:
                                                                                                                          Jitter Noise
                                                                    4th-order Nyquist LPF         Nyquist BW White
                                      White Noise                                                      2
                                            𝐻𝑟𝑓                  with Power 𝜎𝐽
                                                                                  and 𝑃𝑆𝐷𝐽


  January 2024                                                    IEEE 802.3 Interim                                        27

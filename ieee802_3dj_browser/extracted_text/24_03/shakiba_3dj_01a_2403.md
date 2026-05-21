# Preliminary Analysis of MLSE Implementation Penalty

## Page 1

An Analysis Approach to MLSE (and RxFFE)
 Implementation Penalty





   Hossein Shakiba
   Huawei Technologies Canada
   March 2024





March 2024                                                     IEEE 802.3 Plenary

## Page 2

Outline

Introduction

Equation U1.c

Pre-MLSE Screening

Sequence Truncation

a Mismatch

Quantization Noise

Summary

Backup Slides



  March 2024                                                     IEEE 802.3 Plenary                                         2

## Page 3

Introduction

In the January 2024 Interim meeting equation U1.c was adopted to calculate and represent
 MLSE effect in COM reference receivers

MLSE implementation penalty (IP) in this equation is TBD

This contribution highlights a few common implementation challenges and describes an
  approach to formulate their effects

Quantization (or equivalent) noise between CTLE and RxFFE influences optimization of
  equalization (balance between CTLE and RxFFE) that consequently changes noise and its
  coloring and should be analyzed in the presence of RxFFE (not just MLSE)

A set of 112 channels was used for generating test data (see backup slides for channel info)

COM version: com_ieee8023_93a_430_hs1p0 (see backup slides for COM config)
 _hs1p0 customizes COM to add quantization noise

A separate function to execute U1.c, including implementation penalties specific to MLSE
 Not integrated to speed up massive sweeps
  March 2024                                                     IEEE 802.3 Plenary                                         3

## Page 4

Equation U1.c


                                                    1                           ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1   1 −2 𝐷𝐸𝑅𝑀𝐿𝑆𝐸  −𝐼𝑃
                                                          𝐴𝑠            3



                                                                                                            3
                                ∞       𝑗                                                 2                                                                                       trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸                                          3
                        𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2        1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  𝐴𝑠
                                          4
                                                𝑗=1                                                                                                      𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸


                                                                                             𝑗   1            𝑥              𝑥
                              𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸𝑥† = 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒𝑥∗conv𝑖=2                                                            1 −𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 1 −𝛼∗1𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 𝛼

                                   1       −1 −𝛼𝜌1        + 1 −𝛼𝜌2       ⋯        −1 𝑗+1𝛼𝜌𝑗                                                                                                                      𝛼is the DFE tap and
                   −1 −𝛼𝜌−1        1 −𝛼2       −1 −𝛼2𝜌1      ⋯      −1 𝑗𝛼1 −𝛼𝜌𝑗−1                                                                                                                                                                 𝜌𝑖’s are 𝑅𝑁𝑁values
                        𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸= + 1 −𝛼𝜌−2   −1 −𝛼2𝜌−1            1 −𝛼2       ⋯     −1 𝑗−1𝛼1 −𝛼𝜌𝑗−2                                                                                                                                        symmetrically                                                              ⋮                           ⋮                                  ⋮                                                                                                                                                                                 ⋮
                          −1 𝑗+1𝛼𝜌−𝑗  −1 𝑗𝛼1 −𝛼𝜌−𝑗−1   −1 𝑗−1𝛼1 −𝛼𝜌−𝑗−2    ⋯                                     around 𝜌0 = 1                                                                                                      𝛼2

                                𝑅𝑁𝑁𝜏= ℱ−1 𝑃𝑆𝐷𝑛𝑜𝑖𝑠𝑒

                         𝑃𝑆𝐷𝑁𝑜𝑖𝑠𝑒= 𝑃𝑆𝐷𝑅𝑥𝑁𝑜𝑖𝑠𝑒+ 𝑃𝑆𝐷𝑇𝑥𝑁𝑜𝑖𝑠𝑒+ 𝑃𝑆𝐷𝑋𝑡𝑎𝑙𝑘𝑁𝑜𝑖𝑠𝑒+ 𝑃𝑆𝐷𝐽𝑖𝑡𝑡𝑒𝑟𝑁𝑜𝑖𝑠𝑒+ 𝑃𝑆𝐷𝐼𝑆𝐼𝑁𝑜𝑖𝑠𝑒               At the Rx FFE Output


† Note that this is the same equation as in previous presentations, but with PDF normalization explicitly shown
 March 2024                                                     IEEE 802.3 Plenary                                         4

## Page 5

Pre-MLSE Screening

There was a concern with cases where although MLSE output may meet COM target, its input
 may not be adequate for clock recovery

These case are not likely since MLSE improvement is not huge (maximum a couple of dBs)

Regardless, a pre-screening can be put in place to ignore MLSE for these cases

The easiest screening is to ignore cases with poor pre-MLSE COM
  Screening based on pre-MLSE COM < 0 was implemented in U0 in COM v4.0 beta
  Since COM is relative and based on the target error rate, it is not a direct proxy of the quality of signal

A better approach is to monitor a more direct proxy such as error rate (or SNR) at the DFE
  output
  Easy to implement as COM already generates this information
 Need to agree on the CDR error rate or SNR threshold



  March 2024                                                     IEEE 802.3 Plenary                                         5

## Page 6

Sequence Truncation

One of the practical simplifications to MLSE is to limit length of the sequence
 To reduce cost and latency

There are several ways this can be implemented, but they all share a similar concept

The case considered here for analysis is the extreme case
  Reduces the sequence processing and trace-back to the truncated length

Error events longer than the truncated sequence length (𝑠𝑙) will not converge (sub-optimum,
  hence penalty)

See backup slides for more details





  March 2024                                                     IEEE 802.3 Plenary                                         6

## Page 7

Equation U1.c Including Sequence Truncation Penalty


                                                                                       𝑗   1            𝑥              𝑥
                                       𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒𝑥∗conv𝑖=2                                                                                         , 𝑗< 𝑠𝑙                                                        1 −𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 1 −𝛼∗1𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 𝛼
                        𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸𝑥=                                                                1            𝑥
                                              𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒𝑥∗conv𝑖=2𝑠𝑙                      𝑗= 𝑠𝑙                                                               1 −𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 1 −𝛼


                                                                       𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸 𝑗+ 1 × 𝑗+ 1         , 𝑗< 𝑠𝑙
                                                𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸=
                                                                        𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  1: 𝑠𝑙×  1: 𝑠𝑙   𝑗= 𝑠𝑙



                                                                                                            3
                                                                      𝑠𝑙       𝑗                                                 2                                                                                       trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸                                          3
                        𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2        1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  𝐴𝑠
                                          4
                                                𝑗=1                                                                                                      𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸



                                          1                    ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒−1   1 −2 𝐷𝐸𝑅𝑀𝐿𝑆𝐸   −𝐼𝑃𝑜𝑡ℎ𝑒𝑟𝑡ℎ𝑎𝑛𝑇𝑟𝑢𝑛𝑐𝑎𝑡𝑖𝑜𝑛
                                               𝐴𝑠            3





March 2024                                                     IEEE 802.3 Plenary                                         7

## Page 8

Test Results – Sequence Truncation


                                             112 x 10 Cases





                                                                                      Lines with bold circles
                                                                                 pass pre-screening
                                                                            (pre-MLSE COM ≥0)


Truncating to shorter than 16-20 samples causes noticeable drop of DCOM for several cases


  March 2024                                                     IEEE 802.3 Plenary                                         8

## Page 9

a Mismatch

What if the MLSE parameter is not exactly matched to the post-curser of the equalized pulse
  response?
  Post-curser = 𝛼
 MLSE parameter = 𝛼′ = 𝛼+ ∆𝛼

MLSE error analysis (shakiba_3dj_elec_01a_230504.pdf) shows that this mismatch can be
 modeled with a new noise component with this PDF:

                                                            𝑃𝐷𝐹∆𝛼𝐿





                                                   −3𝐴𝑠∆𝛼  −𝐴𝑠∆𝛼    𝐴𝑠∆𝛼    3𝐴𝑠∆𝛼

Add this noise to the noise and proceed with U1.c

See backup slides for more details


  March 2024                                                     IEEE 802.3 Plenary                                         9

## Page 10

Equation U1.c Including a Mismatch Penalty


                                                  𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ= 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒∗𝑃𝐷𝐹∆𝛼𝐿

                                                                                        𝑗    1
                                                                           𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ                                                                                  𝑥  ∗1 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ  𝑥        , 𝑗< 𝑠𝑙                                  𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ𝑥∗conv𝑖=2                                                         1 −𝛼′                1 −𝛼′   𝛼′                   𝛼′
          𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ,𝑗𝐸𝐸𝑥=                                                                     1                    𝑥
                                              𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ𝑥∗conv𝑖=2𝑠𝑙        𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ                𝑗= 𝑠𝑙                                                                   1 −𝛼′                1 −𝛼′


                                                                         𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸 𝑗+ 1 × 𝑗+ 1         , 𝑗< 𝑠𝑙
                                                  𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸=
                                                                          𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  1: 𝑠𝑙×  1: 𝑠𝑙   𝑗= 𝑠𝑙



                                                                                                                   3
                                                                  𝑠𝑙       𝑗                                                           2                                                                                              trace 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸                                        3
                      𝐷𝐸𝑅𝑀𝐿𝑆𝐸≈2        1 −𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ,𝑗𝐸𝐸  𝐴𝑠
                                        4
                                             𝑗=1                                                                                                              𝑣𝑒𝑟𝑡𝑖𝑐𝑎𝑙  ℎ𝑜𝑟𝑖𝑧𝑒𝑛𝑡𝑎𝑙𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸



                                  1              ∆𝐶𝑂𝑀≈20 log10    𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ−1          1 −2 𝐷𝐸𝑅𝑀𝐿𝑆𝐸   −𝐼𝑃𝑜𝑡ℎ𝑒𝑟𝑡ℎ𝑎𝑛𝑇𝑟𝑢𝑛𝑐𝑎𝑡𝑖𝑜𝑛𝑎𝑛𝑑𝑀𝑖𝑠𝑚𝑎𝑡𝑐ℎ
                                     𝐴𝑠                   3


Equations also include the effect of sequence truncation

  March 2024                                                     IEEE 802.3 Plenary                                        10

## Page 11

Test Results – a Mismatch


                                             112 x 11 Cases





                                                      Lines with bold circles
                                                    pass pre-screening
                                                 (pre-MLSE COM ≥0)


a mismatch of more than 2% causes noticeable drop of DCOM for majority of cases


  March 2024                                                     IEEE 802.3 Plenary                                        11

## Page 12

Quantization Noise

Since ADC almost always precedes RxFFE, its quantization noise affects both RxFFE and MLSE

                               CTLE       ADC      +      RxFFE      MLSE

                                           Quantization (or Equivalent) Noise
This makes study of the quantization noise dependent on RxFFE and its optimization

In the absence of quantization noise, the optimizer tends to favor RxFFE over CTLE

As a result of CTLE under-utilization, its output could be severely under-equalized

This forces a large input dynamic range, hence increased number of required bits, on the ADC

The bottom line is that the quantization noise is impactful, changes the optimization results,
 and must be considered for the combination of RxFFE and MLSE

In the absence of ADC or when it is after RxFFE, considering an ‘equivalent’ noise between
  CTLE and FFE is still reasonable and helpful

As for the MLSE IP, once quantization noise is added to COM, U1.c takes it into consideration
  March 2024                                                     IEEE 802.3 Plenary                                        12

## Page 13

Test Results – Effect of Quantization Noise (Not Including MLSE)


                                     112 x 9 Cases – Separately Optimized

                                                       Lines with bold circles
                                                     pass pre-screening
                                                  (pre-MLSE COM ≥0)





 Finer quantization (larger ENOB) pushes more equalization to RxFFE and less to CTLE

 CTLE utilization on average reduces from ~18dB to ~5dB as ENOB increases from 4 to 12 bits

   March 2024                                                     IEEE 802.3 Plenary                                        13

## Page 14

Test Results – Effect of Quantization Noise (Not Including MLSE)





            Lines with bold circles                                                Lines with bold circles                                                Lines with bold circles
            pass pre-screening                                               pass pre-screening                                               pass pre-screening
           (pre-MLSE COM ≥0)                                           (pre-MLSE COM ≥0)                                           (pre-MLSE COM ≥0)





 CTLE marginalization increases p2p and sigma of the (under-equalized) signal at its output
  (ADC input)

 To mimic this in practice, ADCs with large dynamic range and ENOB are required (beyond what
    is readily available in today’s technologies

 Clip level is calculated from the signal PDF for a clipping frequency equal to error rate
   March 2024                                                     IEEE 802.3 Plenary                                        14

## Page 15

Test Results – Effect of Quantization Noise (Not Including MLSE)





                                                           Lines with bold circles
                                                        pass pre-screening
                                                     (pre-MLSE COM ≥0)


 A considerable drop in COM is expected unless much better ADCs become available

 For example, for ENOB of 5 to 6 average COM drops by 1.57dB to 0.77dB

 Even if ENOB improves by 1-2 bits, there is still a COM penalty that cannot be ignored

   March 2024                                                     IEEE 802.3 Plenary                                        15

## Page 16

Test Results – Effect of Quantization Noise (Including MLSE)





                                        Lines with bold circles                                               Lines with bold circles
                                       pass pre-screening                                               pass pre-screening
                                    (pre-MLSE COM ≥0)                                           (pre-MLSE COM ≥0)

If COM (not including MLSE) is negative, MLSE DCOM is ignored and set to zero for calculating
 COM (including MLSE)
For ENOBs of 6 and larger, average COM penalty is almost entirely due to the overall effect of
  quantization noise and not because of MLSE
For ENOBs less than 6, although MLSE penalty increases, but the overall penalty is still mostly
 due to the overall effect of quantization noise
For the reason of reduced MLSE DCOM at larger ENOB for some channels see backup slides
  March 2024                                                     IEEE 802.3 Plenary                                        16

## Page 17

Summary

MLSE implementation penalty (IP) in equation U1.c is TBD

An analysis approach was presented to estimate common implementation penalties of MLSE
 CDR concern
  Sequence length truncation
 a mismatch
  Quantization (or equivalent) noise

These penalties are considered common denominator of different implementation techniques

Effect of quantization (or equivalent) noise goes beyond MLSE and extends to FFE and
  optimization results

Naturally, the implementation penalties are case dependent and could vary considerably

A set of 112 channels used for generating test data

Data shows how the analysis can estimate the penalties on a case basis

  March 2024                                                     IEEE 802.3 Plenary                                        17

## Page 18

Backup Slides





March 2024                                                     IEEE 802.3 Plenary                                        18

## Page 19

Test Channels

The same set of 112 channels used in shakiba_3dj_01b_2401.pdf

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

  March 2024                                                     IEEE 802.3 Plenary                                        19

## Page 20

Test Channels





March 2024                                                     IEEE 802.3 Plenary                                        20

## Page 21

COM Spreadsheet





March 2024                                                     IEEE 802.3 Plenary                                        21

## Page 22

COM Spreadsheet





March 2024                                                     IEEE 802.3 Plenary                                        22

## Page 23

Sequence Truncation

Reduces both sequence processing and trace-back to the truncated length

Equation U1.c executes to the truncated sequence length (𝑠𝑙) terms

All the error events of smaller than 𝑠𝑙will be processed fully and:

  U1.c directly applies

The last error event of length 𝑠𝑙will be processed partially and:

 The MLSE sequence noise now has 𝑠𝑙terms (instead of 𝑠𝑙+ 1)

 The PDF convolution expression iterates 𝑠𝑙−1 times (lacks the last term due to truncation)

  Particularly, lack of the last convolution term (∗ 1 𝛼𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒 𝑥𝛼) reflects lack of convergence of the error
    event due to truncation

  For the last term in U1.c, the correlation matrix 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸  𝑠𝑙+ 1 × 𝑠𝑙+ 1   is truncated to the 𝜌𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸𝑠𝑙× 𝑠𝑙
    sub-matrix



  March 2024                                                     IEEE 802.3 Plenary                                        23

## Page 24

Time Step 𝒋+ 𝟏(Even)               a Mismatch                       𝑦𝑗+1 = 𝐿𝑗+1 + 𝛼𝐿𝑗+ 𝑛𝑗+1





                                                                                                                                                                                                                           2
                                                                                                                                                                     𝐵𝑗+1,𝐶=  𝑛𝑗+1 + ∆𝛼𝐿𝑗                                                                                                                                                                                                    𝐿𝑗




                                                                                                                                                                                                               𝐿𝑗+1
                                           ⋰
                                                                                                                                             2                                              2                                   𝐿1              𝐿𝑖−1                              𝐿𝑖                               𝐿𝑖−1                              𝐿𝑖                                                                                                                           𝐿𝑗+                                 2
                                                                                                    𝐿−1        𝐵𝑗+1,𝐸=  𝑛𝑗+1 + ∆𝛼𝐿𝑗−      𝛼′
                                                                                                                           𝐿−1



                                                                                                                       2                                                                 2
                                           2                                               2                                                  2
                   𝐵1,𝐶= 𝑛1 + ∆𝛼𝐿0                               𝐵𝑖,𝐸= 𝑛𝑖+ ∆𝛼𝐿𝑖−1 +      1 −𝛼′                         𝐵𝑖,𝐶= 𝑛𝑖+ ∆𝛼𝐿𝑖−1 +     𝛼−𝛼′
                                                         𝐿−1                                  𝐿−1

  𝐿0       ⋯       2         ⋯                                                                            2
                                     2                                                    2                                                     2
                   𝐵1,𝐸=  𝑛1 + ∆𝛼𝐿0 −                             𝐵𝑖,𝐶= 𝑛𝑖+ ∆𝛼𝐿𝑖−1                                      𝐵𝑖,𝐸= 𝑛𝑖+ ∆𝛼𝐿𝑖−1 −      1 −𝛼
                         𝐿−1                                                                  𝐿−1



                                                                                                                                                                                                                                      2
                                                                                                                                                                           2
                                                                                                                                                                                                    𝐿𝑗           𝐵𝑗+1,𝐸=  𝑛𝑗+1 + ∆𝛼𝐿𝑗+ 𝐿−1 𝛼
                                2             2                      2                           2                      2
                               𝐿1 +            𝐿𝑖−1 +                  𝐿𝑖+                             𝐿𝑖−1 +                  𝐿𝑖+
                      𝐿−1       𝐿−1              𝐿−1                 𝐿−1              𝐿−1
                                           ⋱                                          𝐿𝑗+1


                                                                                                                                             2                                               2         Time Step 𝟏                 Time Step 𝒊(Even)                        Time Step 𝒊(Odd)                  𝐿𝑗+                                2
                                                                                                    𝐿−1        𝐵𝑗+1,𝐶=  𝑛𝑗+1 + ∆𝛼𝐿𝑗+    ∆𝛼       𝑦1 = 𝐿1 + 𝛼𝐿0 + 𝑛1                   2                                            2                                        𝐿−1
                           𝑦𝑖= 𝐿𝑖+    + 𝛼𝐿𝑖−1 + 𝑛𝑖             𝑦𝑖= 𝐿𝑖+ 𝛼𝐿𝑖−1 +    + 𝑛𝑖                            𝐿−1                             𝐿−1


                                                                                                          Time Step 𝒋+ 𝟏(Odd)
                                                                                                                      2
                                                                                                                           𝑦𝑗+1 = 𝐿𝑗+1 + 𝛼𝐿𝑗+    + 𝑛𝑗+1
                                                                                    𝐿−1        24March 2024                                                     IEEE 802.3 Plenary

## Page 25

a Mismatch

An error event occurs if:

                                                   𝑗+1        𝑗+1
                                                      𝑖=1 𝐵𝑖,𝐸<  𝑖=1 𝐵𝑖,𝐶


                       𝑗                                              𝑗
                                                           1                         𝑗−1   𝑛1 + 1 −𝛼′   𝑛𝑖+ 𝛼′𝑛𝑗+1 + ∆𝛼  𝐿0 + 1 −𝛼′     𝐿𝑖−1 + 𝛼′𝐿𝑗>      1 + 𝑗−1 1 −𝛼′ 2 + 𝛼′2 −2∆𝛼        1 −𝛼′ −𝛼′mod 𝑗+ 1 , 2
                                          𝐿−1                  𝐿−1   2
                  𝑖=2                                    𝑖=2

Two new terms in red are due to a mismatch (zero if there is no mismatch)
The LHS red term is random (depends on PAM levels throughout the error event)
The RHS red term is constant for each error event and negligible
After rewriting, a new mismatch noise term (∆𝛼𝐿𝑖, 𝑖= 0 𝑡𝑜𝑗) is added to each previous noise
  sample (𝑛𝑖, 𝑖= 1 𝑡𝑜𝑗+ 1)


                                                                    𝑗
                                                                         1
                           𝑛1 + ∆𝛼𝐿0 + 1 −𝛼′    𝑛𝑖+ ∆𝛼𝐿𝑖−1 + 𝛼′ 𝑛𝑗+1 + ∆𝛼𝐿𝑗>      1 + 𝑗−1 1 −𝛼′ 2 + 𝛼′2
                                                    𝐿−1
                                                       𝑖=2


  March 2024                                                     IEEE 802.3 Plenary                                        25

## Page 26

a Mismatch

New combined PDF for the total noise:

                                   𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ= 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒∗𝑃𝐷𝐹∆𝛼𝐿

𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒is the PDF of the previous noise (calculated by COM)
                                                                                                    𝑃𝐷𝐹∆𝛼𝐿PDF of the new mismatch noise (𝑃𝐷𝐹∆𝛼𝐿) depends
 on PAM levels (𝐴𝑠) and mismatch (∆𝛼)


                                                                                           −3𝐴𝑠∆𝛼  −𝐴𝑠∆𝛼    𝐴𝑠∆𝛼    3𝐴𝑠∆𝛼
Mismatch can be modeled as a new noise term
In executing U1.c the following changes should be applied:
  1)  Replace 𝛼with 𝛼′
  2)  Replace 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒with 𝑃𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ
  3)  Replace 𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒,𝑗𝐸𝐸with 𝐶𝐷𝐹𝑛𝑜𝑖𝑠𝑒+𝑚𝑖𝑠𝑚𝑎𝑡𝑐ℎ,𝑗𝐸𝐸(which would result from 1)


  March 2024                                                     IEEE 802.3 Plenary                                        26

## Page 27

Combination of Penalties

Pre-screening will bypass MLSE for the cases with a pre-MLSE signal quality concern for proper
 CDR operation
Equation U1.c on slide 10 reflects the combined effects of sequence truncation and a
  mismatch

By adding quantization (or equivalent) noise to the COM flow, COM will include it in the
  optimization process and generates the overall noise, including the quantization (or
  equivalent) noise, and consequently the proper input to the MLSE calculator to execute U1.c

Following slides show example test results with multiple sweeps for when more than one
  penalty is considered at a time





  March 2024                                                     IEEE 802.3 Plenary                                        27

## Page 28

Test Results – Sequence Truncation and a Mismatch at ENOB = 32





March 2024                                                     IEEE 802.3 Plenary                                        28

## Page 29

Test Results – a Mismatch and Sequence Truncation at ENOB = 32





March 2024                                                     IEEE 802.3 Plenary                                        29

## Page 30

Test Results – Sequence Truncation and a Mismatch at ENOB = 6





March 2024                                                     IEEE 802.3 Plenary                                        30

## Page 31

Test Results – a Mismatch and Sequence Truncation at ENOB = 6





March 2024                                                     IEEE 802.3 Plenary                                        31

## Page 32

Reduction of DCOM at Larger ENOB for some Channels

Test data show that for some channels DCOM degrades even though quantization noise
  reduces and pre-MLSE COM improves





More pronounced for lower loss channels
  March 2024                                                     IEEE 802.3 Plenary                                        32

## Page 33

Reduction of DCOM at Larger ENOB for some Channels

Every time ENOB changes optimizer re-optimizes

Optimizer ignores MLSE and assumes DFE
As a result, a can reduce even if quantization noise reduces





a saturates for most of the high loss channels

MLSE performance also depends on other case parameters as well
A proper optimizer when MLSE exists would consider maximizing a

  March 2024                                                     IEEE 802.3 Plenary                                        33

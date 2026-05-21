# Significance of including Quantization Noise in COM Evaluation

## Page 1

Significance of Including Quantization Noise
    in COM Evaluation





                                                                      Hossein Shakiba
                                                        Huawei Technologies Canada
                                                                 May 2024





May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405

## Page 2

Outline

Introduction

Importance of Quantization Noise

Quantization Noise Model

Test Channels

Test Data

Quantization Noise Compared to Scaling eta_0

Summary and Conclusion





 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                   2

## Page 3

Introduction

Majority of the recent receivers for high-loss channels use ADC

Receiver DSP performs heavy equalization (e.g. FFE and DFE/MLSE)

Quantization noise is currently not a part of the overall noise during COM evaluation

Quantization noise affects link performance and COM results:
   1)  Reduces SNR
   2)  Influences optimization of equalization (equalization balance among TxFFE, CTLE, RxFFE, and DFE/MLSE)
   3)  Affects noise coloring (becoming increasingly important in the new MMSE RxFFE method and MLSE)

Tweaking existing noise components (such as eta_0) is not a good approach

Even without an ADC, it is a good practice to include additional noise before FFE+DFE/MLSE

A set of 112 channels is used for generating test data

COM version: com_ieee8023_93a_450beta3_hs2p0 (see backup slide for COM config)
 _hs2p0 customizes COM to add quantization noise

 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                   3

## Page 4

Importance of Quantization Noise


                                                                        DFE/
                               CTLE       ADC      +      RxFFE
                                                              MLSE

                                           Quantization (or Equivalent) Noise

Since the reference CTLE is a low-order filter (only one high-frequency pole-zero), in the
  absence of quantization noise, the optimizer tends to favor RxFFE over CTLE

CTLE equalization will be marginalized to mostly only low-frequencies, for which FFE does not
  have enough taps

As a result of CTLE under-utilization, its output could be severely under-equalized

This forces a large input dynamic range, hence increased number of required ADC bits

In the absence of ADC (or if it is after RxFFE), considering an ‘equivalent’ noise between CTLE
  and FFE is still reasonable and helpful

 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                   4

## Page 5

Quantization Noise Model

Uniformly distributed over –LSB/2 to +LSB/2
                                                                                                                                        Clip Level

                                                                                                         LSB



                  − 𝐿𝑆𝐵2         + 𝐿𝑆𝐵2

                                𝐿𝑆𝐵
                        𝜎𝑞𝑛=
                                  12

To optimally utilize the ADC input dynamic range, its clip level is set so that clipping does not
  happen too frequently

“too frequently” is defined relative to the target error rate

ADC clip level is chosen so that clipping frequency is equal to the target error rate

At this early stage, the analysis assumes ADC delivers ENOB bits on “average”

In future, actual ENOB may be used that results in quantization noise being colored
 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                   5

## Page 6

Test Channels

Same set as in shakiba_3dj_01a_2403.pdf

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
 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                   6

## Page 7

Test Channels





May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                   7

## Page 8

Test Results – CTLE Utilization

COM was run on 112 test channel cases,
  and for each case 9 times for ENOB range
  of 4:1:12 bits





                                                                                 𝐄𝐍𝐎𝐁[Bits]

Finer quantization (larger ENOB) pushes more equalization to RxFFE and less to CTLE

CTLE utilization on average reduces from ~18dB to ~7.6dB as ENOB increases from 4 to 12
  This is what happens if quantization noise is ignored

 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                   8

## Page 9

Test Results – CTLE Utilization





                        𝐄𝐍𝐎𝐁[Bits]                                                𝐄𝐍𝐎𝐁[Bits]

As expected, CTLE under-utilization is entirely at high frequencies (from 15.1dB to 4.1dB)

CTLE continues to equalize low frequencies

 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                   9

## Page 10

Test Results – CTLE Output Signal Statistics





        Clip Frequency = Target Error Rate





                    𝐄𝐍𝐎𝐁[Bits]                                        𝐄𝐍𝐎𝐁[Bits]                                        𝐄𝐍𝐎𝐁[Bits]

CTLE marginalization increases p2p and sigma of the (under-equalized) signal as well as their
  ratio at the CTLE output (ADC input)

To mimic this in practice, ADCs with large dynamic range and ENOB are required (beyond
  what is readily available in today’s technologies)

 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                  10

## Page 11

Test Results – COM





                       𝐄𝐍𝐎𝐁[Bits]                                               𝐄𝐍𝐎𝐁[Bits]

Expect a considerable (unattended) drop in COM unless much better ADCs become available

For example, for ENOB of 5 to 6 bits, average COM drops by 1.5dB to 0.6dB

Even if ENOB improves by 1-2 bits, there is still a COM penalty that cannot be easily ignored
 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                  11

## Page 12

Can I Tweak eta_0 to Mimic Quantization Noise Effect?

Remove quantization noise and scale up eta_0 (e.g. X2)

For each test case, calculate COM and interpolate the previous plot (COM vs. ENOB) to obtain
  equivalent ENOB that would have resulted in the same COM (left plot)

Set ENOB to the average equivalent ENOB and calculate COM for each test case (right plot)

For the test channels, if X2 eta_0 is used to represent an ENOB of 5.7 bits, there will be ~1dB
 COM inaccuracy (Likely not acceptable)


                                                   Equivalent 𝐄𝐍𝐎𝐁                                                                Y-x Deviation
                                                                   [Bits]                                                                         [dB]

                                               Average     5.7                                                    Min        -1
                                  𝐄𝐍𝐎𝐁[Bits]                                          Deviation +2 / -0.9                                              Max      +0.7
                                                Can doubling eta_0
                                                      represent 5.7 bit ENOB?




                                                                               COM @ 5.7 𝐄𝐍𝐎𝐁[dB]
 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                  12

## Page 13

Summary and Conclusion

Quantization noise is currently not represented in COM

Quantization noise decreases SNR, influences noise coloring, and could have a major effect on
  equalization optimization and distribution

RxFFE tap optimization MMSE method and MLSE DCOM are affected by noise coloring

A set of 112 KR/CR channels were used to generate data

 An ENOB of 5/6 bits drops COM by as much as 2.7dB/1.3dB and on average by 1.5dB/0.6dB

  This is currently ignored during COM compliance evaluations

  If eta_0 scaling were to be used to represent quantization noise, scaling by 2X corresponds to 5.7bit ENOB, but
     results in as much as 1dB of COM inaccuracy

Considering adding quantization noise as another noise component in the COM flow is
  suggested

 May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                  13

## Page 14

Backup – COM Config





May 2024                                               IEEE 802.3dj - shakiba_3dj_02_2405                                  14

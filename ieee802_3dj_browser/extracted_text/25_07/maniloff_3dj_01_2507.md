# Optical specifications updates for 800GBASE-LR1 & 800GBASE-ER1

## Page 1

Optical specifications updates for 800GBASE-LR1 & 800GBASE-ER1

Supporting Comments 385, 386, and 388



Eric Maniloff - Ciena

IEEE P802.3dj





July, 2025, Madrid, Spain





                                                                                                                 IEEE 802.3dj

## Page 2

Overview


• 800GBASE-LR1 & ER1 definition methodologies overview


• A noise-based analysis is used for to analyze ETCC in the context of 800GBASE-LR1 &
  800GBASE-ER1


•  Adding a receiver noise model provides guidance for ETCC limits





                                                                                                                                                                                                          2
                                                                                                        IEEE P802.3dj

## Page 3

Review: Implementation Noise, Eye Closure, and ETCC



•  Implementation Noise and Eye closure are used to model deviations of a practical device from
   theoretical [1]
      •  Implementation noise (IMN) is modeled as AWGN
      •  Eye closure (EC) representing signal loss


•  Both the Rx and Tx have IMN and EC contributions
      •  Standards such as OIF 400ZR and 800ZR have ROSNR’s specified that can be calculated in
       terms of IMN and EC, but do not explicitly separate these or the Tx/Rx contributions


•  The ROSNR values in OIF 800ZR align with
      •  Overall EC/IMN of 0.4dB / 15.1 dB (0.2dB EC and ~18dB IMN each for Tx/Rx)


• ETCC represents a Tx quality metric (analogous to TECQ)
      • ETCC is defined by the SNR penalty of real Transmitter measured by a reference receiver
      • ETCC captures only the Tx based SNR penalty

     [1] https://www.ieee802.org/3/dj/public/24_05/maniloff_3dj_02_2405.pdf

                                                                                                                                                                                                          3
                                                                                                        IEEE P802.3dj

## Page 4

800GBASE-LR1 and 800GBASE-ER1 specification methodologies




• 800GBASE-LR1 is defined to have the Tx power related to the ETCC value
      •  This is similar to how IMDD couples Tx power to TECQ/TDECQ
      •  For ETCC > 1dB, Tx power increases dB/dB with ETCC up to ETCCMax


• 800GBASE-ER1 currently uses a fixed minimum Tx power approach


• As presented in [2], there are significant performance penalties based on ETCC
      •  Although ETCC is a Tx metric, the overall penalty depends on the Rx noise assumptions
•





    [2] https://www.ieee802.org/3/dj/public/25_05/maniloff_3dj_01a_2505.pdf



                                                                                                                                                                                                          4
                                                                                                        IEEE P802.3dj

## Page 5

Tx Specs





                                             LR1 minimum Average Launch power
                                                                             is coupled to ETCC.

                                          ER1 uses a fixed minimum Tx power
                                                     approach


                                                                                                                                                                                                          5
                                                                                                        IEEE P802.3dj

## Page 6

ETCC Analysis


•  RSNRFEC represents the theoretical SNR at which the FEC can meet the BER requirements
      •  For 800GBASE-LR1 with BCH FEC, this is ~13.9 dB
      •  For 800GBASE-ER1 with OFEC, this is ~12.7 dB


•  The overall noise budget needs to be sufficient to accommodate
      •  Transmitter Implementation Noise (IMN & Eye Closure) (ETCC)
      •  Receiver Implementation Noise (IMN & Eye Closure)                4
      •  Electrical noise introduced at the receiver

                                                                                                                                                                                  3.5





                                                                                                                                                      3
                                                                                                                                                                                   [dB]        Example calculation for 800GBASE-LR1
                                                                                                                                                                                   ETCC 2.5
      ETCC is calculated for various IMN values                                 2
          with EC = 0.2dB

                                                                                                                                                                                  1.5





                                                                                                                                                      1
                                                                                                                                                      16           17           18           19           20           21           22
                                                                                                     Tx IMN (dB)
                                                                                                                                                                                                          6
                                                                                                        IEEE P802.3dj

## Page 7

Examples of Noise stackup





                    RSNR    NSR       Penalty                          RSNR    NSR       Penalty
     RSNR_FEC                 13.90 0.04073803                RSNR_FEC                 13.90 0.04073803
      Tx EC            0.10      14.00                             Tx EC            0.20      14.10
      Tx IMN          21.30      14.89 0.03239761         1.0          Tx IMN          18.00      16.37 0.02305558         2.5
      Rx EC            0.20      15.09                           Rx EC            0.20      16.57
      Rx IMN          18.00      18.21 0.01509055         4.3         Rx IMN          18.00      22.10 0.00616898         8.2


                                          ETCC

• As Tx Impairments increase, the ETCC noise term uses an increasing proportion of the overall
  noise budget


•  Allowing higher ETCC puts additional restrictions on Rx design





                                                                                                                                                                                                          7
                                                                                                        IEEE P802.3dj

## Page 8

New Analysis



•  Calculations of penalty were performed using a noise-based model


• A receiver model was used to evaluate the change in receiver noise based on power level
      •  The model included the following:
             •  Responsivity
             •  Photodiode noise
             •  TIA Noise
             •  Crosstalk
             •  ADC noise


•  This Rx noise is included as an additional contribution to the Rx impairments
      •  IMN quoted is for low attenuation


•  Performance (margin) was evaluated for ETCC = 1 to 3.5dB in 0.5 dB steps





                                                                                                                                                                                                          8
                                                                                                        IEEE P802.3dj

## Page 9

ETCC versus Tx IMN for 800GBASE-LR1





                                                                                                 4





                                                                                                                  3.5
 Analysis shows ETCC for an EC of
 0.2dB                                                                                   3
                                                                                                                 [dB]
 These IMN values for ETCC from 1 to                        2.5
 3.5dB are used to evaluate SNR                                                                                                                 ETCC
 requirements and penalty in the                                 2
 following slides


                                                                                                                  1.5





                                                                                                 1
                                                                                                 16           17           18           19           20           21           22
                                                                        Tx IMN (dB)





                                                                                                                                                                                                          9
                                                                                                        IEEE P802.3dj

## Page 10

Impact of Rx Power adjustment, 800GBASE-LR1



                         Calculation for Rx IMN = 18.5dB/Rx EC = 0.2dB


          Rx Power fixed at -18dBm            Rx Power = -19dBm + ETCC for ETCC> 1dB


            32                                                                                                                32




            30                                                                                                                              30                                                Tx OSNRMin




            28                                                                                                                              28          [dB]                                                                                                                                                       [dB]
        SNR                                                                                                       SNR
            26                                                                                                                26




            24                                                                                                                24                     Required                                                                                                                                                                                                                                                                                  Required


            22                                                                                                                22




            20                                                                                                                20
              1              1.5           2              2.5           3              3.5           4                                   1              1.5           2              2.5           3              3.5           4
                     ETCC [dB]                                             ETCC [dB]


          RSNR à Approaching Infinite
                                                                                                                                                                                                     10
                                                                                                        IEEE P802.3dj

## Page 11

Analysis: Rx ~19.5dB Rx internal noise





                                                                                                      6
     25




                                                                                                      5
     24




                                                                                                      4
     23  [dB]
                                                                                                                         [dB]
 SNR                                                                                                 3
     22
                                                                                                                                                                                                                    Penalty
                                                                                                      2
     21   Required



                                                                                                      1
     20




                                                                                                      0
     19                                                                                                1              1.5           2              2.5           3              3.5           4
       1              1.5           2              2.5           3              3.5           4
                                                             ETCC [dB]                  ETCC [dB]

      Penalty is calculated relative to RSNR at Pinput = -18dBm, ETCC = 1dB

      Although power increases with ETCC, a penalty with increasing ETCC is observed

                                                                                                                                                                                                     11
                                                                                                        IEEE P802.3dj

## Page 12

SNR requirement vs Rx IMN



                                                                                     18.0 dB                                              18.5dB              19.5dB
    25                                                                                                                                                                               32
                                                                                               31


                                                                                               30

    24                                                                                                                                                                               30
                                                                                               29


                                                                                               28
    23                                                                                                                                                                               28[dB]                                                                                                             [dB]                                                                                                      [dB]
SNR                                                                                     SNR 2726                                                                           SNR    22                                                                                                                                                                                     26


                                                                                               25


    21                                                                                         24                                                                                    24Required                                                                                                                                                                                                                          Required                                                                                                                                                                                                             Required

                                                                                               23

    20                                                                                                                                                                               22
                                                                                               22


                                                                                               21

    19                                                                                                                                                                               20
      1              1.5           2              2.5           3              3.5           4                             1.5             2               2.5             3               3.5               1                 1.5              2                 2.5              3                 3.5
                 ETCC [dB]                                  ETCC [dB]                                ETCC [dB]
                                                                                         > Tx OSNR min
          For an 18dB Rx IMN, even with power adjustment, ETCC > 2.5dB results in an unrealistic
       OSNR requirement

          At this limit, internal noise sources account for the entire SNR budget


                                                                                                                                                                                                            12
                                                                                                                IEEE P802.3dj

## Page 13

ETCC versus Tx IMN for 800GBASE-ER1





                                                                                                 4





                                                                                                                  3.5 800GBASE-ER1 tolerates more noise for
  comparable ETCC

                                                                                                 3
  The preceding analysis is run for
                                                                                                                                                                                           [dB] 800GBASE-ER1 using similar ETCC values                   2.5
                                                                                                                                                                                           ETCC
 Rx noise is evaluated in the C band, at
                                                                                                 2
 800GBASE-ER1 Rx power levels



                                                                                                                  1.5





                                                                                                 1
                                                                                                 15           16           17           18           19           20           21
                                                                                                                        Tx IMN (dB)





                                                                                                                                                                                                     13
                                                                                                        IEEE P802.3dj

## Page 14

800GBASE-ER1 SNR vs Rx IMN



                                                                          18               19.5                                                18.5

      24                                                                                     28                                                                                     35



      23
                                                                                             26


      22                                                                                                                                                                            30


                                                                                             24
      21
        [dB]                                                                                                                                                                           [dB]                                                                                                                                                                           [dB]
        RSNR 20                                                                                                                                                                      RSNR 22                                                                                                                                                                      RSNR 25

      19
                                                                                             20


      18                                                                                                                                                                            20


                                                                                             18
      17



      16                                                                                     16                                                                                     15
         1              1.5           2              2.5           3              3.5           4        1              1.5           2              2.5           3              3.5           4        1                 1.5              2                 2.5              3                 3.5
                                ETCC [dB]                                                         ETCC [dB]                                                         ETCC [dB]


                                                                  > Tx OSNR min

   Conclusions from 800GBASE-LR1 hold for 800GBASE-ER1: 2.5dB ETCC Max is appropriate for
  800GBASE-ER1



                                                                                                                                                                                                     14
                                                                                                        IEEE P802.3dj

## Page 15

800GBASE-LR1 update



• Make the following changes to Table 185-5


      •  Update ETCC (max) to 2.5 dB
      •  Update Tx power range to align with ETCC (max) of 2.5 dB


• Make the following changes to Table 185-6


      •  Update the ETCC range for Average receive power tolerance (min) and Receiver sensitivity (max)
        to align with ETCC max = 2.5dB





                                                                                                                                                                                                     15
                                                                                                        IEEE P802.3dj

## Page 16

800GBASE-ER1 Updates



• Make the following changes to Table 187-5
      •  Update the 800GBASE-ER1-20 Average launch power (min) to
             •  -11 dBm for ETCC ≤ 1 dB
             •  -12 + ETCC dBm for 1 < ETCC ≤ 2.5 dB
      •  Update the 800GBASE-ER1 Average launch power (min) to
             •  -5 dBm for ETCC ≤ 1 dB
             •  -6 + ETCC dBm for 1 < ETCC ≤ 2.5 dB


• Make the following changes to Table 187-6
      •  Average receive power tolerance (min)
             •  -18 dBm for ETCC ≤ 1 dB
             •  -19 + ETCC dBm for 1 < ETCC ≤ 2.5 dB
      •  Receiver sensitivity (max) for [ER1-20 / ER1]
             •   [-18.5 / -19] dBm for ETCC ≤ 1 dB
             •   [-19.5 / -20] + ETCC dBm for 1 < ETCC ≤ 2.5 dB





                                                                                                                                                                                                     16
                                                                                                        IEEE P802.3dj

## Page 17

Summary



• A noise based analysis for 800GBASE-LR1 & 800GBASE-ER1 provides guidance for ETCC
   limits


•  Using an Rx model, the dependence of the SNR requirements on ETCC are shown


• Recommend setting ETCC max value to 2.5dB for 800GBASE-LR1 & 800GBASE-ER1


• 800GBASE-ER1 and 800GBASE-ER1-20 Optical power specifications can be coupled to ETCC,
  using a similar approach as 800GBASE-LR1





                                                                                                                                                                                                     17
                                                                                                        IEEE P802.3dj

## Page 18

Thanks!





                                                                                                                                                                                                   18
                                                                                                     IEEE P802.3dj

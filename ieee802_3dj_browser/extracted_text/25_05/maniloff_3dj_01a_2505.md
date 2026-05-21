# Optical specification alignment of 800GBASE-LR1 & 800GBASE-ER1

## Page 1

Optical specification alignment of 800GBASE-LR1 & 800GBASE-ER1



Eric Maniloff - Ciena

IEEE P802.3dj





May Interim, 2025, New Orleans, USA





                                                                                                                 IEEE 802.3dj

## Page 2

Overview



• 800GBASE-LR1 & ER1 definition methodologies overview


• ETCC Updates:
      •  Analysis Required to arrive at final values


•  Next steps
      •  Continuing analysis using realistic Rx assumptions
      •  Updating ETCC values as needed





                                                                                                                                                                                                          2
                                                                                                        IEEE P802.3dj

## Page 3

800GBASE-LR1 and 800GBASE-ER1 specification methodologies



• 100GBASE-ZR and OIF 800LR use a fixed minimum Tx power approach


• 800GBASE-LR1 is being defined to have the Tx power related to the ETCC value
      •  This is similar to how IMDD couples Tx power to TECQ/TDECQ
      • ETCC is defined to represent the SNR penalty of a transmitter’s implementation


• 800GBASE-ER1 currently uses a fixed minimum Tx power approach


•
•  Moving forward, the 800GBASE-LR1 and 800GBASE-ER1 methodologies may be aligned,
  coupling power to ETCC





                                                                                                                                                                                                          3
                                                                                                        IEEE P802.3dj

## Page 4

Tx Specs





                                             LR1 minimum Average Launch power
                                                                             is coupled to ETCC.

                                          ER1 uses a fixed minimum Tx power
                                                     approach


                                                                                                                                                                                                          4
                                                                                                        IEEE P802.3dj

## Page 5

Rx Specs





     By coupling the Tx value to the measured ETCC, a wider range of TX implementations
     can be supported

      Both methodologies are valid approaches, but moving forward should be aligned





                                                                                                                                                                                                          5
                                                                                                        IEEE P802.3dj

## Page 6

ETCC Analysis


•  RSNRFEC represents the theoretical SNR at which the FEC can meet the BER requirements
      •  For 800GBASE-LR1 with BCH FEC, this is ~13.9 dB
      •  For 800GBASE-ER1 with OFEC, this is ~12.7 dB


•  The overall noise budget needs to be sufficient to accommodate
      •  Transmitter Implementation Noise (IMN & Eye Closure)
             •  This term is measured by ETCC
      •  Receiver Implementation Noise (IMN & Eye Closure)
      •  Electrical noise introduced at the receiver





                                                                                                                                                                                                          6
                                                                                                        IEEE P802.3dj

## Page 7

IMN view of optical implementation impairments



• As presented in [1] imperfections in an optical implementation can be modeled as
  Implementation Noise (AWGN) and Eye Closure.


•  Increasing the Tx power with increasing ETCC will increase the Rx Power, and hence the Rx
  SNR
      •  However, it will not impact the increase in RSNR that arises from the higher ETCC or the Rx
       Implementation noise


•  Evaluation of the specifics of the impact of ETCC on the SNR budget is important to ensure
   appropriate values are selected


•  The overall SNR required at the Rx is defined by the FEC RSNR, ~13.9 dB for 800GBASE-LR1





       [1] https://www.ieee802.org/3/dj/public/24_05/maniloff_3dj_02_2405.pdf


                                                                                                                                                                                                          7
                                                                                                        IEEE P802.3dj

## Page 8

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
      •  Final values need further analysis





                                                                                                                                                                                                          8
                                                                                                        IEEE P802.3dj

## Page 9

Summary



• 800GBASE-LR1 and 800GBASE-ER1 use different methodologies – aligning these for
  consistency is desirable


• A full analysis of the impact of ETCC on performance is required to finalize values


•  Allowing higher ETCC can potentially allow simplification of transmitter designs


•  However, these higher ETCC values:
      •  Impose more stringent Rx implementation noise requirements
      •  Reduce the allowable noise contribution from the receiver


• A more complete analysis of these tradeoffs is required


•  Values for LR1 and ER1 will differ, due to their differing FEC gains/noise budgets





                                                                                                                                                                                                          9
                                                                                                        IEEE P802.3dj

## Page 10

Thanks!





                                                                                                                                                                                                   10
                                                                                                     IEEE P802.3dj

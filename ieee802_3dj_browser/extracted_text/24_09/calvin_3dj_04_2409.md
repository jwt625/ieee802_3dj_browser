# Continued Investigations of VEC associated with high loss AUI-C2M Version 1.2

## Page 1

Continued Investigations of VEC associated with high
loss AUI-C2M Version 1.2
Presented to IEEE P802.3dj Task Force 09/16/2024

Associated comments: 564, 577, 561

Author: John Calvin
Contributors: Ahmad El-Chayeb, Jorge Pires, David Gines, Mike Beyers, Luis Boluna, Ryan Chodora
Based on draft release of IEEE P802.3djTM/D1.0/1.1



Abstract: VEC (Vertical Eye Closure) at 212G and 33dB channels is challenging. This is a continuation of
the presentation offered in July ( calvin_3dj_02a_2407) and will hopefully trigger dialogs around
retention of this valuable measurement. There has been discussions about VEC or EECQ, however the
combination of EQ based noise amplification/poor SNR is pushing measurement science to it’s limits.

                                                                 P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                   1

## Page 2

Supporters/Collaborators (Version 1.2)





 Useful References:
 IEEE 05/24 Contribution: https://www.ieee802.org/3/dj/public/24_05/calvin_3dj_01b_2405.pdf
 IEEE 07/15 Contribution: https://www.ieee802.org/3/dj/public/24_07/calvin_3dj_01b_2407.pdf
 IEEE 07/15 Contribution: https://www.ieee802.org/3/dj/public/24_07/calvin_3dj_02a_2407.pdf
 RAN: https://www.ieee802.org/3/dj/public/24_07/ran_3dj_01b_2407.pdf
 Diminico: https://www.ieee802.org/3/dj/public/23_11/diminico_3dj_01_2311.pdf
 Averaging and standard deviation: https://math.stackexchange.com


                                                                 P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                  2

## Page 3

Instrumentation used in this contribution
❑M8042A/M8050A PG
  ❑No Tx de-emphasis
 ❑M8067A-005/003-Trace (1mm)
  ❑31.1dB @53.125GHz – (35mm + 185mm Traces )
  ❑2X pair of 1mm 8” phase matched cables (1.2dB each)
  ❑Net TP1a test channel loss 33.5dB
❑UXR 1104B Real-Time scope
  ❑DSP/SW Clock Recovery
  ❑~SIRC: 60GHz 4th order Bessel Thomson rolling off to -9dB @ 90GHZ
❑N1000A+N1046A Sampling scope
  ❑Prototype Clock Recovery
  ❑SIRC: 60GHz 4th order Butterworth




                                                                 P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                  3

## Page 4

Overview
May 2024 (P802.3dj D1.0) reviewed Jitter and VEC operations at TP2 (~27dB)
         Instrument grade ISI structures.. SDD22 < -15dB
       12Edge Jitter operations (instrument grade ISI structures.. SDD22 < -15dB)
          ✓ Physical CDR
          ✓ Oversampled/DSP CDR
      VEC operations
               1E-5 VEC  ✓1E-3 VEC
July 2024 (P802.3dj D1.1) we repeated the above operations at TP1a (~33dB)
         Instrument grade ISI structures.. SDD22 < -15dB
       12Edge Jitter operations (instrument grade ISI structures.. SDD22 < -15dB)
           ✓ Physical CDR
           ✓ Oversampled/DSP CDR
     VEC operations, not so successful (~12dB).
              1E-5 VEC 1E-3 VEC ✓1E-2VEC
September 2024 (VEC associated with high loss AUI-C2M Version 1.2) << This presentation
      Examine VEC limitations at higher TP1a loss profile
       Discuss noise management methods

                                                                   P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                  4

## Page 5

IEEE 802.3dj D1.1 TP0d->TP1a loss
                                                        32-34dB





Slew rate is reduced proportionally as channel bandwidth is reduced (loss), however noise is only reduced
proportional to the sqrt of the reduction of the bandwidth and then magnified by the Reference Receiver EQ

 https://www.ieee802.org/3/dj/public/23_11/lusted_3dj_04_2311.pdf pg 5 (32dB)
 https://www.ieee802.org/3/dj/public/24_07/ran_3dj_01b_2407.pdf pg 10 (34dB)


                                        P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024

## Page 6

Noise Effects: 33 dB @ 106.25 GBd COM equalized Equivalent-Time Instrument

• Noise is attenuated less than transition time over these high loss (~33dB) channels.
  • The combination of Instrument noise and DUT noise get magnified by CTLE+FFE EQ choices.


   This 27 tap (COM Optimized) Rx FFE (not including the CTLE) is magnifying noise by 2.28x
  • EQ in the presence of noise. Then adjusting (de-convolving/adjusting) the noise after the fact are central
    to the problems associated with EH closure at typical BER’s.
  • Sensitivity problem: We need to perform noise management before we render an eye diagram so it’s open
    at the probability we are trying to hit.
  • Post MLSD methods under consideration





                                                             P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                     6

## Page 7

VEC Results 33 dB @ 106.25 GBd COM equalized Real-Time Instrument

   Infiniium online

               Raw Waveform after Ref. RX                              5x pattern averaged





                                                P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024

## Page 8

Good correlation between MMSE results and measurements when noise
 reduction is enabled.

                                                                                  VEC @ 2E-5
•  This points out that noise is the issue.                                            28 dB channel @ 106.25 GBd                            Infiniium
                                                                COM results                            Infiniium offline
• VEC operations require noise levels well below                                                                                                 online                                                                                                            no pattern avg   13.15 dB      15.54 dB
  current instrument capabilities.                                                                  VEC                        6.33 dB                      with pattern
                                                                                                                                  avg• A typical Tx sigma-n of 1.5mV RMS is not                                                                                      5.68 dB       6.25 dB
  uncommon.  After a 33dB channel this is cut                                                      no pattern avg    6.5 mV       5.55 mV
  roughly by 7. 200uV should be the new             EH                       15.85 mV                     with pattern    17.4 mV      16.2 mV
  Sigma-n at the TP1a test point.                                                                                     avg
•  Pattern averaging removes all kinds of noise:
  DUT, crosstalk, scope, etc but can be used in
  moderation.
                                                                                            33 dB channel @ 106.25 GBd
• Averaging 5X removes %60 of the noise, as                                                                                                         Infiniium
  seen on slides 7 and 9.                                         COM results                            Infiniium offline           online
• Other Noise Methods:                                   VEC                        8.55 dB                  nowithpatternpatternavg   29.87 dB     closed eye
       •  Noise Dual Dirac approach.                                                                                          avg         7.87 dB       9.37 dB
       •  MLSE COM delta approach.                                                                         no pattern avg    0.6 mV       0 mV
                                                               EH                        8.69 mV                      with pattern
                                                                                                                               10 mV       7.48 mV
                                                                                                                                  avg


                                              P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024

## Page 9

Eye diagrams with delta VEC

                                                    33 dB channel             28 dB channel





                                               P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a
                                                                (33dB) 2024

## Page 10

VEC vs SER correlation when using MLSD





                                                                              FFE                                                                                         length                                                                                  =                                                                                                 23; FFE
                                                                                   pre                                                                               = 5;                                                                      MLSD                                                                                     VEC COM Delta VEC MLSD SER PR-MLSD (no avg) SER PR-MLSD (5 pattern avg)• Low-loss channels don’t need
                                                                                         length = 10 MLSD (CTLE+FFE+DFE good                                                                                         7.5 dB channel    4.36 dB    -0.0027dB         1.39E-02                4.10E-03
                                                                          28 dB channel    5.74 dB      0.35 dB           1.80E-03                2.28E-05  enough).
                                                                          33 dB channel    6.92 dB      1.02 dB           1.40E-03                1.14E-05
                                                                                    41.5 dB channel   24.15 dB     7.91 dB           1.35E-02                1.40E-04• COM predicts modest VEC
  reduction (0.35-1 dB) for high-
  loss channel.
• COM predicts big VEC reduction
  for very high-loss channel.
• Noise again shows up as a
  limiting factor on performance.
                                         35+222.5 mm traces => 41.5 dB channel



                                          P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024

## Page 11

Real-Time 24dB VEC





24dB





                                                           P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024

## Page 12

Real-Time 33dB VEC





                 P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024

## Page 13

Summary

• Clock recovery and eye rendering regardless of end goal (EH, VEC, EECQ) is in an emerging
  state.   It is possible today (it’s been possible for years) to perform RT-Instrument CDR
  operations at TP1a given the same ERL consideration from the earlier contribution.  It should be
 considered work in progress on the ET-Instruments (see contribution: calvin_3dj_02a_2407)
• Eye Height and derivative VEC or EECQ have been a very effective tool to offer parametric
  evaluation of post EQ signal properties.   It’s just gotten more challenging at TP1a (33dB).
• The combined impact of a contemporary Reference Receiver EQ amplifies signal noise and
 makes the ability to evaluate EH operations at a BER of 1E-5 impossible.
• Possible work-arounds.
     • Get a scope with 100uV of intrinsic noise. >> not likely in this projects time-line.
     • Evaluate the BER at 1E -2.  >> Would this still be meaningful?
     • Settle on a method of waveform averaging for overall signal and instrument noise reduction.
     • Fully Incorporate MLSE into VEC.
     • Other ideas?                                                                       P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                               13

## Page 14

Thank you





                                                                                                                                                        14

## Page 15

Backup





                                                             P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                    15

## Page 16

Backup





                                                             P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                    16

## Page 17

Backup





                                                             P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                    17

## Page 18

P8023dj: D2: V1.2 VEC and high loss AUI-C2M/TP1a (33dB) 2024                                                    18

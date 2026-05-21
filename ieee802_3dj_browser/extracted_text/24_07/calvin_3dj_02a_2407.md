# 1.6Tbps Vertical Eye Closure associated with high loss AUI-C2M channel conditions

## Page 1

1.6Tbps Vertical Eye Closure associated with high
 loss AUI-C2M channel conditions  Version 1.1


Author: John Calvin
Contributors: Jorge Pires, David Gines, Mike Beyers, Luis Boluna, Ryan Chodora
Based on draft release of IEEE 802.3djTM/D1.x

Abstract: Performing VEC operations near the limits of current channel profiles requires precision EQ
tuning and noise management. This contribution will offer an overview of VEC post COM 4.6b2 MMSE
tuning and contrast the incremental values of MLSE under these high loss conditions.





                                                         IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations  / high loss channels                                           1

## Page 2

Supporters/Collaborators (Version 1.0)





Reference:
Previous IEEE P802.3dj version 1.2. https://www.ieee802.org/3/dj/public/24_05/calvin_3dj_01b_2405.pdf

                                                          IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations  / high loss                                                                                                                                                   2                                                                                             channels

## Page 3

Instrumentation used in this contribution

 ❑M8042A/M8050A PG
  ❑No Tx de-emphasis 300mV SE/ 600mV Diff
 ❑M8067A-005/003-Trace (1mm)
  ❑31.1dB @53.125GHz – (35mm + 185mm Traces )
  ❑2X pair of 1mm 8” phase matched cables (1.2dB each)
  ❑Net TP1a test channel loss 33.5dB
❑UXR 1104B Real-Time scope
  ❑DSP/SW Clock Recovery
  ❑~SIRC: 60GHz 4th order Bessel Thomson rolling off to -9dB @ 90GHZ
 ❑N1000A+N1046A Sampling scope
   ❑Prototype Clock Recovery
  ❑SIRC: 60GHz 4th order Bessel Thomson SIRC
❑COM Version: com_ieee8023_93a_460beta2
  ❑TDMODE (PR imported from instruments, spreadsheet in supporting material)



                                                          IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations  / high loss                                                                                                                                                   3                                                                                             channels

## Page 4

Overview
The draft 1.1 P802.3dj specifications omits familiar Vertical Eye Closure (VEC) operations. Many
have asked whether VEC can be computed under aggressive C2M channel configurations at 33dB
 of loss. This presentation is a collection of experiments and observations related to this question.
                 The operations demonstrated in this contribution focus on
                    both Real-Time instrumentation (Keysight UXR 1104B),
                          digital clock recovery (1’st order 4MHz) and a 60GHz 4’th
                     order Bessel Thomson (4BT) response with brickwall at
                 90GHZ. This configuration operates with an approximate
              ENOB of 5.2 dB at this bandwidth.

                 The Equivalent-Time counterpart (DCA N1046/N1071AETA)
                      with early release CDR capability. This configuration applies
                 a precision phase and magnitude controlled reference
                      receiver also with a 4BT bandwidth of 60GHz. The
                   comparable ENOB of this system on nominally 7dB.

                     Signal generation in this contribution is with a Keysight
               M8042A PG transmitting a PRBS13Q test pattern, no TX
                 EQ, with a single ended amplitude of 300mV at the source.

                                                        IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations  / high loss channels                                              4

## Page 5

Com Results 220mm (Source Synchronous/Explicit Clock) 33dB





                    CTLE(0,-2)
               RXFFE shown above
               DFE (0.67 com, … dca)

                                             IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations
                                                                                                                           / high loss channels

## Page 6

Equivalent-Time 33dB VEC, source synchronous clocked (not spec’d)

  (35mm + 185mm) mm case [33dB]





PRBS13Q, no TXEQ, 220mm trace M8067A-00
                                                   IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations / high loss channels

## Page 7

Com Results 220mm (Recovered Clock) 33dB





                                        IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations / high loss channels

## Page 8

VEC Results 220mm 31dB using N1071AETA Early Technology CDR unit

• The N1071AETA CDR
  unit needs additional
  investigation, and a
 follow-up contribution
  will be needed to fully
 determine this CDR’s
  sensitivity limits. The
 33dB is compounded
 by an additional 20/80
  signal distribution
 network that is leaving
 very little energy for
 the phase detector to
  lock.


                                IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations / high loss channels

## Page 9

Real-Time 24dB VEC





24dB





                                               IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations / high loss channels

## Page 10

Real-Time 33dB VEC





           IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations / high loss channels

## Page 11

Summary

• 600mV differential signal launch through a 33.5dB signal path representing a worst case TP1a
  condition. This contribution shows Clock Recovery operations on both Equivalent Time(ET) and
 Real Time(RT) architectures here.
• Low initial signal levels (600mV) and 33.5dB of channel loss constitutes a very challenging
  setting to do high precision COM and VEC operations.
• The only experiment that could be deemed a success here is the 33dB explicit clocking
  configuration which did showcase passing COM and VEC results and close simulation to
  physical layer correlation.
• N1071AETA Early Technology CDR operating at the end of a 33dB channel, will be examined
 and possibly a modified signal path split will be required. (50/50 rather than 20/80) for high
  sensitivity applications.
• Real-Time instrumentation was not successful with VEC at 33dB either.  Efforts to perform better
  noise management  are needed to improve the SNR at these losses. Part of this may be
  attributed to instrument ETA_Zero challenges as well as lower ENOB compared to the ET
  configuration.

                                                           IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations  / high loss channels                                           11

## Page 12

Thank you





                                                                                                                                                        12

## Page 13

Backup
• M8067A-005 ISI
  trace Performance





                                                       IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps VEC operations / high loss                                                                                                                                                                  13                                                                                          channels

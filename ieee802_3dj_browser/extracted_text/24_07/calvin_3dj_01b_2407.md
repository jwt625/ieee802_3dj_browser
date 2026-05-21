# 1.6Tbps output jitter decomposition associated with high loss AUI-C2M channel conditions

## Page 1

1.6Tbps output jitter decomposition associated with
high loss AUI-C2M channel conditions  Version 1.2


Author: John Calvin
Contributors: Jorge Pires, David Gines, Mike Beyers, Luis Boluna
Based on draft release of IEEE 802.3djTM/D1.0/1.1/1.2

Abstract: Performing JNu operations near the limits of current channel profiles is a highly technical
proposition, and may require some methodology revisions. This contribution will offer an overview of
current state of the art jitter decomposition methods and offer some technical proposals designed to
reduce the channel based jitter amplification impact on random jitter.





                                                       IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations  / high loss channels                                             1

## Page 2

Supporters/Collaborators (Version 1.2)

 Mike Dudek (Marvell)
 Luke Wang (Credo)
 Mark Kimber (Semtech)
 Adee Ran (Cisco)
 Geoff Zhang (AMD)
 Richard Mellitz (Samtec)





 Reference:
 Previous IEEE P802.3dj version 1.2. https://www.ieee802.org/3/dj/public/24_05/calvin_3dj_01b_2405.pdf
                                                       IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations  / high loss channels                                             2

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





                                                       IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations  / high loss channels                                             3

## Page 4

Overview
The draft 1.0 P802.3dj comment resolution sessions have indicated interest in consolidating physical
layer Jitter operations at C2M and CR interfaces.

The question of whether 12Edge Jitter operations can be accurately evaluated in a worst case AUI-
C2M (33dB) configuration is the focus of this contribution.

Slew rate decreases by 2 when you cut bandwidth by a factor of 2. However, the noise only drops by sqrt(2). So the jitter due to noise increases by sqrt(2)
                                                       The signal path interconnect is all
The operations demonstrated in this
                                                                performed via 1mm interconnects.
contribution focus on both Real-Time
instrumentation (Keysight UXR 1104B),
 digital clock recovery (1’st order 4MHz)
and a 60GHz 4’th order Bessel, as well
as its Equivalent-Time counterpart (DCA
N1046/N1071) with early experimental
CDR capability.

 Signal generation in this contribution is
 with a Keysight M8042A PG
 transmitting a PRBS13Q test pattern,
 no TX EQ, with a single ended
 amplitude of 300mV at the source.

                                                        IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations  / high loss channels                                             4

## Page 5

Channel configuration and Real-Time instrument used in this study:
                                   Closest attainable physical proxies for (35mm + 185mm)
                           C2M/TP1a targeting (HL-HL) ~33dB

                                                         Reference :  https://www.ieee802.org/3/dj/public/23_11/lusted_3dj_04_2311.pdf pg 5


                       PR ->SR ->IR->(FFT) =>





                                                                                                           33.5dB





                                                                                                                                                                                  53.125Ghz



                                                            IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss channels                                   5

## Page 6

IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss channels                                6

## Page 7

Output jitter (max) analysis





                                       J3U03 is formed from a composite of targeted L3->0 and L0->3
                                            uncorrelated edge jitter. The composite result has some questions but
                                           the the individual values are solid.
                                               Similarly EOJ03 is formed from a composite of targeted L3->0 and L0-
                                   >3 Even/Odd jitter elements.  The composite value here is WIP, but
                                           the individual L3->0 and L0->3 values are correct.





                                                              IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss channels                                   7

## Page 8

Output jitter (max) JRMS03 analysis
Comments from the May 2024 Interim session recommended a
method of refining our JRMS03 to reduce the impact of channel induced
random noise amplification (UPOJ: Uncorrelated Phase-only Jitter)





                                         UPOJ of 66fs (Channel Independent
                                                            uncorrelated phase-only Jitter)





                            IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss channels                               8

## Page 9

UPOJ: Uncorrelated Phase-only Jitter

                               The uncorrelated phase only jitter
                                  (UPOJ), when extrapolated back to the
                                          y-intercept (via linear regression),
                                   observes relatively stable UPOJ
                                     values ranging from 38fs, 41fs to 33fs.
                                      This process clearly benefits from
                              more statistical sample points
                                       (previous slide), but nicely converges
                                         to a reasonable UPOJ number which
                                  appears to be channel independent.





                           IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss channels                                9

## Page 10

Channel configuration and Equivalent-Time (ET) instrument used in
this study:

• Physical Clock Recovery
  (CR) with early
  experimental systems are
 complex at TP1a (106GBd at
  33.5dB), but reliable at TP2
  (24dB).
• Driven with a 600mV
  Differential Tx signal.
• Low return loss channel (-
 15dB max)
• Phase Detector sensitivity
  in the CR is operating at it’s
  design limits.





                                   IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss channels                          10

## Page 11

IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss
                                                                                           11
                            channels

## Page 12

J3u comparison at 33dB
• This is two separate systems Real-Time (RT) and
  Equivalent-Time (ET) with the same model of
  generator and same model of ISI structures.
• “today” We are seeing similar jitter
 decomposition at 33dB on RT and ET based
  instrumentation.
• J3u03 on ET of 175mUI –vs- 186mUI on RT is
  typical variance.





                                 IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss channels                              12

## Page 13

Summary

• With an un-equalized 600mV differential signal launch through a 33.5dB signal path representing
 a worst case TP1a condition, observing proper 1’st order 4MHz CDR and 60GHz 4BT Reference
  Receiver with no TX EQ, Jitter (Clause 162.9.4.7) can effectively be performed.

• Delicate noise management efforts are needed to reduce/remove the channel amplification
  effects on random noise originating in transmitters.

• Single level and two level transitions (defined in Clause 162.9.4.7) suffer from SNR losses after
 33dB, and are marginally useful.  The three level transitions are easily extracted however and
  extraction of J3u03, JRMS03 and EOJ03 are all viable validation methods using evolutionary steps
 from prior Clause 179 and162.9.4.7 methods.

• Steps to isolate true DUT phase jitter by eliminating the vertical noise contribution from the jitter
  are demonstrated here and offer an accurate (albeit sensitive) method of determining JRMS-
  “uncorrelated phase only jitter (UPOJ)” behavior. This needs additional effort to refine and to
  extend to the J3u operations.





                                                         IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations  / high loss channels                                             13

## Page 14

Thank you





                                                                                                                                                        14

## Page 15

Backup
• M8067A-005 ISI
  trace Performance





                                                       IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss
                                                                                                                                                                  15
                                                                                          channels

## Page 16

Backup “Support of 178.9.2 Transmitter characteristics”





• Tx: 300 mV SE amplitude. 106.25GHz clock recovery. PRBS13Q (IEEE/PRBS13Q_Lane0_bit).
 4PAM Gray coded. No de-emphasis. No impairments.

• Channel: 35 mm ISI board (approx.. 6.5 dB channel loss at 53 GHz counting cables).

• Real-Time instrumentation test case.





                                             IEEE 802.3dj 07/15/2024:Calvin_1.6Tbps JNu operations / high loss channels                                                 16

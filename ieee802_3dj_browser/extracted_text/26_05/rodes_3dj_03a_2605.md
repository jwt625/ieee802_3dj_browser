# Data on OMAouter and correlation with OMA_TDECQ

## Page 1

Data on OMAouter and correlation with OMATDECQ
                    - related to comments #69 and #218



                     Roberto Rodes, Coherent

                           802.3dj interim
                 May 2026 Munich Germany





                                                      IEEE 802.3dj                                                         1

## Page 2

Background

  ▪This presentation provides some measured data on Comments 218 and 69. They both relate
    to OMAouter, however, they are quite different



#218. Fix ambiguity in the definition.                      #69. TDECQ equation to use OMATDECQ instead of
Measurement done on all runs (not just one)                OMAouter





                                                                                                                                 2

## Page 3

Comment 218. Clarifying OMAouter definition in Draft 3.0

Draft 3.0 definition:





  ▪  Unclear whether P3 is defined from:
         •  a single run of 7 threes, or
        •  the average across all 107 runs in SSPRQ

  ▪  Large variation between individual runs

  ▪  Averaging across all runs improves measurement stability

  ▪  David Leyba (affiliated with Keysight): “current implementation
    averages across all runs”


                                                                                                                                   3

## Page 4

Comment 69. Replace OMAouter with OMATDECQ in Eq 180-12
Draft 3.0 definition:





▪  The proposed remedy suggests using OMATDECQ instead of OMAouter
    in the TDECQ calculation.

▪  OMATDECQ and OMAouter are not equivalent measurements, and the
   introduction of DFE increaseD the difference between them.

▪  In Eq. 180-12, the receiver noise term R is added before the
   reference equalizer, therefore, OMA term should be measured
   before reference equalizer to remain consistent.

▪  Redefining OMAouter to be measured after the reference equalizer is
   beyond the scope of this comment, and should consider impact on
   extinction ratio, overshoot, and RIN.
                                                                                                                                       4

## Page 5

Additional Data on OMA before and after
equalization





                                                                                                                              5

## Page 6

Measurement Description
                                                     Faster Tx: Transition Time = 5.58ps, Overshoot = 12.4%

Capturing waveforms in the DCA for:
▪200G/lane SiPho-based lanes
                                                       Tx 1    ▪Faster Tx
   ▪Slower Tx
▪Equalization:
   ▪Before EQ
   ▪FFE only
   ▪15-tap FFE+1-tap DFE (standard)
▪OMA offline processing:
  ▪6 UI runs: Avg of 166 sequences                 Slower Tx: Transition Time = 7.76ps, Overshoot = 3%                                                     Tx 2   ▪14 UI run for single step response





                                                                                                                                    6

## Page 7

OMA comparison on Faster Tx

                  6 UI runs





                  14 UI run
                                                     OMA (dBm)

                                                          No EQ    FFE only
                                                             6 UI run   2.72      2.55
                                                             14 UI run  2.60      2.56




                                                                                                                                        7

## Page 8

OMA comparison on Slower Tx

                 6 UI runs





                 14 UI run

                                                     OMA (dBm)

                                                          No EQ   FFE only
                                                             6 UI run   3.86      3.73
                                                             14 UI run  3.76      3.72




                                                                                                                                        8

## Page 9

How reflections influence measured OMA

Reflections ~ 5UI
                    6UI run                             13UI run
                                                                   OMAs (dBm)

                                                                                        No EQ   FFE only

                                                                                                 6 UI run    -0.44      -0.22

                                                                                                 13 UI run   -0.17      -0.27



                                                             13UI runReflections ~ 8UI             6UI run

                                                                   OMAs (dBm)

                                                                                        No EQ   FFE only

                                                                                                 6 UI run    -0.54      -0.31

                                                                                                 13 UI run   -0.62      -0.26


                                                                                                                                        9

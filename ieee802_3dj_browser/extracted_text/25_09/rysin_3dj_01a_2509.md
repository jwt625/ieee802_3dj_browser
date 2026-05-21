# TX SNDR and Rpeak limits for CR and C2M

## Page 1

TX SNDR and Rpeak limits for
      CR and C2M


 Alexander Rysin and Piers Dawe, NVIDIA





                                                                                                                           1

## Page 2

Introduction

• The current limits for Rpeak seem to be placeholders. When tested
 with an instrument-grade TX and practical host channels, these limits
 are marginal for HL and cannot be met for HN.
• Current limits for SNDR for most of the presets cannot be met even
 with instrument-grade TX and practical host channels.
• Currently the SNDR limits are the same for all CR and C2M host types.
 Measurements indicate a dependence of SNDR on the host loss and
  signal strength.
• Relates to comments 299 and 300.





                                                                                                                                    2

## Page 3

Test setup





      BERT PPG                               Physical Test Channel                      Oscilloscope


                              PCB trace + OSFP connector + HCB
Vf calibrated to 400, 450
and 500 mV
                                        Test channels with IL matching the
                                         different host loss case. All channels
                                      include an OSFP connector and a test
                                            fixture.

                                    For all tested channels – ERL > 12 dB.





                                                                                                                                      3

## Page 4

Rpeak Measurements
             Test channel IL @
Case                            Vf [mV]        Rpeak limit    Measured Rpeak
            53.125 GHz [dB]
                               400                              0.474
 HL               12.6            450             0.456            0.476
                               500                              0.464
                               400                              0.324
 HN              17.4            450             0.345            0.325
                               500                              0.322
                               400                              0.274
 HH              22.6            450             0.234            0.275
                               500                              0.275
                               400                              0.197
C2M             32            450             0.123            0.197
                               500                              0.204

     • Borderline measurements for HL (<2% margin).
     • Measured values below limit for HN.                                                4

## Page 5

SNDR Measurements

Preset 1                                                    Preset 2





                       Vf                                                                                     Vf

                      Host class                                                                         Host class




                                                                                                            5

## Page 6

SNDR Measurements

Preset 3                                                    Preset 4





                       Vf                                                                                     Vf

                      Host class                                                                         Host class




                                                                                                            6

## Page 7

SNDR Measurements

Preset 5                                                    Preset 6





                       Vf                                                                                     Vf

                      Host class                                                                         Host class




                                                                                                            7

## Page 8

SNDR Measurements





Scale with Vf and          Less dependent on
channel loss               Vf and channel loss





                                                                                                                             8

## Page 9

Conclusions
• Current Rpeak limits are marginal for HL and cannot be met for HN
 when tested with instrument-grade TX and practical host channels.
• SNDR limits for most presets cannot be met in practice, even with
 instrument-grade TX and practical host channels.
• Measured data shows a dependence of SNDR on the host loss and
  signal strength.





                                                                                                                                    9

## Page 10

Proposed changes

• Adjust Rpeak limits in CL179 for HL and HN classes:
     • Rpeak for HL = 0.425
     • Rpeak for HN = 0.3
• Adjust the SNDR limits based on the lab data:

                   Preset               Current limit [dB]         Proposed limit [dB]

                  1                        33.5                     32

                  2                        27.5                     28

                  3                        30.7                       29.5

                  4                        30.2                     27

                  5                        28.7                       25.7

              6 (initialize)                  31                     30
• Alternatively, define SNDR limits per host class, with values derived from lab
  data and reflecting measured dependence on loss and signal swing.

                                                                                                                                   10

## Page 11

Thank you!





                                                                                               11

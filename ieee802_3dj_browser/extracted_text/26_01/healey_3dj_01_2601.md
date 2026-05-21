# Aligning specifications to module insertion loss allocation

## Page 1

Aligning specifications to
module insertion loss allocation

                  (comments #58 and #60)


             Adam Healey, Broadcom Inc.
                 IEEE P802.3dj Task Force
                      January 2026 (r0)

## Page 2

Chip-to-module reference insertion loss budget

• The D2.3 reference insertion loss budget allocates 3.8 dB to the module
• This allocation is from the mating point of the MDI connector to TP1d or
 TP4d (it includes the module device package)
• Note that the reference insertion loss of a host compliance board is also
  3.8 dB
• Some module specifications in D2.3 are not consistent with this insertion
  loss allocation





IEEE P802.3dj Task Force, January 2026 (r0)                                                                                                              2

## Page 3

D2.3 interference tolerance test calibration


                                                                                                                 Host input calibration


                                                                                                                                                         TP5d





                                                                                                                                                                      Host
                                                                                                                                      Partial host channel
                                                                                                                                                                    package





                                                                                                     8.75 dB                13.9 dB             9.35 dB

                                                                                                                         32 dB


                                                                                                                Module input calibration


                                                                                                                                                   TP1d





                                                                                                                                                              Module
                                                                                                                                                             package




                                                                                                                       4.95 dB  3.8 dB
                                                                                                                                           2.1 dB

                                                                                                                   32 dB

                                                                                                                      34.1 dB (!!!)

                                                   Assumed module loss is too high!

IEEE P802.3dj Task Force, January 2026 (r0)                                                                                                              3

## Page 4

Correction to interference tolerance test calibration





                                                                                                                                     TP1d





                                                                                                                       4.95 dB  3.8 dB


                                                                                                                   32 dB





IEEE P802.3dj Task Force, January 2026 (r0)                                                                                                              4

## Page 5

Module output Rpeak and vf

• In healey_3dj_01a_2511, module output specification limits were derived
 from the Channel Operating Margin (COM) model of a module transmitter
 and the mated test fixture reference insertion loss
• Limits were computed with a module device package model in addition to
  the host compliance board
• This was consistent with the interference tolerance test calibration but not
  consistent with the module loss allocation
• If the interference tolerance test calibration is corrected, then the module
  output specification limits should also be revisited





IEEE P802.3dj Task Force, January 2026 (r0)                                                                                                              5

## Page 6

Model of a module transmitter

       Test equipment emulation                    Mating point of
                                                  the MDI connector                              Model used to compute
                                                                          D2.3 module output Rpeak
  Fourth-order Bessel-      2x50 Ohm                                               Device         Transmitter    and vf specification limits
                                                MCB                HCB
 Thomson filter (60 GHz)   termination                                             package           device





                            TP4 (reference plane of                                          TP4d
                             the coaxial connector)



                                               Mated test fixture (MTF)
                                               reference insertion loss



                                                                                Corrected model

  Fourth-order Bessel-      2x50 Ohm                                             Transmitter
                                                MCB                HCB
 Thomson filter (60 GHz)   termination                                              device





                                      TP4                                   TP4d

Note that the transmitter device model includes the device termination model and the input rise time filter


        IEEE P802.3dj Task Force, January 2026 (r0)                                                                                                              6

## Page 7

Specification limits recalculated using the corrected model


      TP4d-to-TP4 insertion loss                                      Pulse response                                             Step response





                        Differential reference
                        impedance is 92.5 Ohms





Case                      Package                   Insertion loss, dB                                𝒑𝒎𝒂𝒙, V    𝒗𝒇, V       𝑹𝒑𝒆𝒂𝒌

                          Class        Length, mm   Mated test fixture        TP4d-to-TP4

C2M module, D2.3          A            10           8.75                      10.82                     0.179       0.389       0.46

C2M module, proposed      n/a          n/a          8.75                      8.75                      0.2         0.392       0.51

                                                                         Corrected specification limits


IEEE P802.3dj Task Force, January 2026 (r0)                                                                                                              7

## Page 8

Recommendations

• Remove module device package model from module interference and jitter
  tolerance test calibration
• Update module output Rpeak and vf limits to be consistent with its insertion
  loss allocation





IEEE P802.3dj Task Force, January 2026 (r0)                                                                                                              8

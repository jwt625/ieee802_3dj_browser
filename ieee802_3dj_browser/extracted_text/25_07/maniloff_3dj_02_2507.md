# Options for relaxing the 800GBASE-ER1 optical frequency accuracy specification

## Page 1

Options for relaxing the 800GBASE-ER1 optical frequency
accuracy specification



Eric Maniloff - Ciena

IEEE P802.3dj

                                                    Supporting comment 389



July, 2025 Madrid, Spain





                                                                                                                 IEEE 802.3dj

## Page 2

Overview



•  Currently 800GBASE-ER1 specifies a tighter than required carrier frequency accuracy,
   inherited from DWDM applications


•  This contribution discusses the pros/cons of relaxing the carrier frequency specification to
   allow the use of unlocked lasers





  More details of carrier frequency accuracy are presented in
  https://www.ieee802.org/3/dj/public/24_05/maniloff_3dj_01_2405.pdf•

                                                                                                                                                                                                          2
                                                                                                        IEEE P802.3dj

## Page 3

Frequency accuracy Specs: 800GBASE-LR1 and 800GBASE-ER1



800GBASE-ER1 has been designed to leverage the volume of 800ZR

Typical coherent receivers can digitally acquire with up to a ± 2GHz offset between Rx and LO

DWDM requirements are met with a ± 1.8GHz laser accuracy

For single wavelength applications, the laser accuracy specs for DWDM applications aren’t
required, allowing migration to unlocked lasers





                                                                                                                                                                                                          3
                                                                                                        IEEE P802.3dj

## Page 4

Coherent lasers / control overview


                                  shared laser
                             DP-                                                     DP-
                   Laser                                                                                                       Laser
                               Modulator                                                        Modulator


        DSP                ICR                                                     ICR          DSP



                             Two laser                    Tx           DP-                                                     DP-                Tx
                     Laser         Modulator                                                        Modulator             Laser

       DSP                                                                                            LO
                   LO                             ICR                                                     ICR              DSP



•  Typical coherent implementation uses a shared laser for both Tx & Rx (LO)

•  The optics design & specifications ensure that the frequency difference between the two lasers (IF) is
   small enough to be removed at the DSP Rx

•  Moving to unlocked lasers, the MAX frequency error will exceed the DSP ability to digitally lock





                                                                                                                                                                                                             4
                                                                                                           IEEE P802.3dj

## Page 5

Two laser solutions


•  With separate Rx and LO lasers, only the LO will tune
      •  Tx has no means of determining offset
      • LO will tune to align with Received signal


• LO tuning range (MAX) must accommodate the worst-case Tx frequency inaccuracy



                            Two laser                  Tx           DP-                                                     DP-                Tx
                  Laser         Modulator                                                        Modulator             Laser

      DSP                                                                                            LO
                 LO                           ICR                                                     ICR              DSP



                LO frequency tune
                                         A locked LO laser with ~± 4 GHz tuning range
            LO                                                                            will not guarantee interop with less accurate
                                                            lasers
                  Rx Signal
                                                                                                                                                                                                          5
                                                                                                        IEEE P802.3dj

## Page 6

Shared Laser Solutions


•  With a shared laser, both lasers will tune


•  The requirement for this to function is for each laser to have tuning range ≥ 2x its accuracy
  spec



                                 Shared laser
                               DP-                                                     DP-
                     Laser                                                                                                       Laser
                                 Modulator                                                        Modulator


         DSP                ICR                                                     ICR          DSP



    Module A, ± 1.8GHz accuracy
                                                  Module B, ± 20 GHz accuracy


      Module B’s tuning range allows interop, as B will tune to align the two ends’ lasers





                                                                                                                                                                                                          6
                                                                                                        IEEE P802.3dj

## Page 7

Mixed Solutions



•  The LO tuning range must accommodate the worst-case Tx frequency inaccuracy


•  Since module B Tx does not tune, Module A Laser must have sufficient range to accommodate
  worst case frequency offset
      •  Support for single-laser solutions with a limited tuning range would be incompatible with dual-
       unlocked lasers.
      • 800GBASE-ER1 can accommodate a looser accuracy spec, provided a shared laser is required

               Shared laser                          Separate LO laser

                                       DP-                                      DP-                Tx
                           Laser                                                                                              Laser                                          Modulator                                       Modulator


                                                                                                   LO
                     DSP           ICR                                      ICR              DSP



                                                        Interop
        Module A, ± 1.8GHz accuracy          Module B, ± 20 GHz accuracy                                               Problem

        Module A, ± 20 GHz accuracy   OK   Module B, ± 1.8GHz accuracy
                                                                                                                                                                                                          7
                                                                                                        IEEE P802.3dj

## Page 8

800GBASE-ER1 optical carrier frequency accuracy specification



•  Currently 800GBASE-ER1 & ER1-20 adopt a carrier frequency based on ZR applications


•  This tight accuracy is not required for single channel applications


•  However, reuse of DWDM modules has been a key objective for 800GBASE-ER1



•  Allowing use of lower complexity unlocked lasers for this application would be a useful addition



•  Changing the carrier frequency spec to ± 20GHz broadens the available components for
  800GBASE-ER1
      •  To relax this specification, it is necessary to include a requirement for a shared Tx/Rx laser





                                                                                                                                                                                                          8
                                                                                                        IEEE P802.3dj

## Page 9

Summary



•  The carrier frequency accuracy of 800GBASE-ER1 can be loosened to ± 20GHz to allow a wider
  range of technical solutions


•  To ensure interoperability with DWDM lasers, devices with ≥ ± 1.8GHz accuracy require shared
   lasers between Tx/LO to ensure alignment between the two ends’ carrier frequencies.





                                                                                                                                                                                                          9
                                                                                                        IEEE P802.3dj

## Page 10

Thanks!





                                                                                                                                                                                                   10
                                                                                                     IEEE P802.3dj

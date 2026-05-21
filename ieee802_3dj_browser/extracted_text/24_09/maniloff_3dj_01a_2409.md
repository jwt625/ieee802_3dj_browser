# 800GBASE-LR1 Optical Specifications

## Page 1

800GBASE-LR1 Optical Specifications


Supporting contribution for D1.1 comments 353 & 354



Eric Maniloff – Ciena



IEEE P802.3dj




September 2024, Hamburg, Germany





                                                                                                                  IEEE 802.3dj

## Page 2

Comments





   •  Optical specs for the 800GBASE-LR1 Tx and Rx are required

   •  Intent is to reach agreement on approach for Tx, Rx specs will follow


                   Copyright © 2024 OIF
                                                                                                       2
                   oif20XX.nnn.vv                                                                                                                                                                   2
                                                                                                           IEEE 802.3dj

## Page 3

Background on IMDD Transmit Quality Metric (TQM) usage



• IMDD clauses use a per-lane TECQ & TDECQ,
  based on measurements of each lane’s
  performance
      •  An example from 802.3cu is shown


•  Each physical lane’s OMA (min) depends on its
  TDECQ


•  For TDECQ < 1.4dB, OMA (min) is fixed





                                                                                                                                                                                                          3
                                                                                                       IEEE 802.3dj

## Page 4

Coherent TQM Approach


•  Extended Transmitter Constellation Closure (ETCC) has been proposed as a TQM
      • ETCC measures Tx quality by DRSNR: The Tx-induced penalty in required SNR
      •  As presented in (maniloff_3dj_02_2405.pdf) ETCC specifies the SNR penalty between a
        theoretical (perfect) signal and a practical signal.
      •  Since ETCC specifies an SNR penalty, Tx power can be used to compensate for larger ETCC
       values
      •  Based on experience with coherent optics:
             •  A Minimum ISNR for a modem of 15 dB is assumed
             •  A Maximum Eye closure of 0.4 dB is assumed
      •  These values define both Tx and Rx
      •  Allocations to Tx of 1/3 to 1/2 of the total are assumed

 Note: ETCC is based on the correctable BER. As such it
 should be referenced to the BER being used, in this case
 ETCC(1.1E-2)





                                                                                                                                                                                                            4
                                                                                                         IEEE 802.3dj

## Page 5

Tx Power relationship to ETCC


•  Spec for a ‘good’ transmitter:
      •  overall implementation noise of 16.5dB with 1/3 allocated to Tx
      •  0.1 dB Eye Closure
      • à 1.0 dB ETCC (RSNR Penalty) from the Transmitter


•  Potential Spec for a worst-case transmitter
      •  overall implementation noise of 15 dB with 1/2 allocated to Tx
      •  0.2dB Tx Eye Closure
      • à 2.5 dB ETCC (RSNR Penalty)

  Note: In discussions there was concern that a larger value for ETCC should be allowed,
  based on analysis of data from interop events. ETCC(1.1E-2)max = 3.4dB is recommended.

•  Tx Powermin = -11.2 dBm for ETCC < 1.0 dB
•  Tx Powermin = -12.2 + ETCC dBm ETCC ≥ 1.0 dB

•  ETCCmax = 3.4 dB



                                                                                                                                                                                                          5
                                                                                                       IEEE 802.3dj

## Page 6

Laser Accuracy



•  Laser Accuracy is intended to allow acquisition for worst case offset between the Rx signal
  and LO Laser
      •  Unlocked lasers with a larger frequency range than can be compensated digitally are supported,
      as discussed in maniloff_3dj_01_2405.pdf


• A larger allowed inaccuracy reduces calibration requirements
      •  Rx needs to be able to measure the sign of any frequency error to allow tuning


• A value of ± 20 GHz for the laser accuracy is measurable to allow acquisition, while relaxing
   laser frequency spec



                                     shared laser
                                 DP-                                                     DP-
                        Laser                                                                                                       Laser
                                    Modulator                                                        Modulator


           DSP                ICR                                                     ICR          DSP



                                                                                                                                                                                                          6
                                                                                                       IEEE 802.3dj

## Page 7

Tx laser Slew Rates



•  Out of service slew rate target to meet ≤ 2 second acquisition


      •  Based on a worst case 40GHz offset à 20GHz/s minimum slew rate for acquisition


•  In service slew rate


      • When the Rx frequency exceeds the dead-zone of ±400MHz, a 1 THz/s rate allows fast tracking



•  The dead zone ensures a laser offset of ≤ 900MHz





                                                                                                                                                                                                          7
                                                                                                       IEEE 802.3dj

## Page 8

SOP Tracking rate



•  Previous standards have specified a 50kRad/s SOP tracking rate
      •  Published data on DWDM links shows a wide range of SOP evolution rates, up to multiple Mrad/s


•  Limited data exists for SOP evolution for shorter/non CD compensated links


•  Measurements on a 40km and 7 km link reported maximum rates of 32kRad/s:
      •  Misha Boroditsky et al, “Polarization Dynamics in Installed Fiberoptic Systems”, 2005 IEEE LEOS
      Annual Meeting Conference Proceedings


•  Based on this, maintaining a 50kRad/s rate is recommended





                                                                                                                                                                                                          8
                                                                                                       IEEE 802.3dj

## Page 9

Tx Specifications





  New items highlighted

  Items highlighted in green are
  proposed to include in 1.2




   Note: ETCC refers to
   ETCC(1.1E-2)





                                                                                                                                                                                                                 9
                                                                                                               IEEE 802.3dj

## Page 10

Rx Specifications





                                                                                                                                                                                                     10
                                                                                                       IEEE 802.3dj

## Page 11

Link Parameters





                                Description              Value         Unit


                 Power Budget                        6.8        dB
                    Operating distance                 10       km
                  Channel Insertion Loss                6.3        dB
                Maximum discrete reflectance         -27        dB
                       Allocation for Penalties                0.5        dB
                      Additional insertion loss allowed       0        dB




•  Parameters from 802.3dj D1.1 are unchanged





                                                                                                                                                                                                     11
                                                                                                       IEEE 802.3dj

## Page 12

Summary



•  Proposed values for optical parameters for 800GBASE-LR1 are shown


•  Tx Power is coupled to the ETCC TQM
      • A similar approach can be adopted for 800GBASE-ER1


•  Laser frequency accuracy specifications and slew rates are presented


• SOP evolution is maintained at 50krad/s


•  Proposed values for clock phase noise are presented





                                                                                                                                                                                                     12
                                                                                                       IEEE 802.3dj

## Page 13

Thanks!





                                                                                                                                                                                                   13
                                                                                                    IEEE 802.3dj

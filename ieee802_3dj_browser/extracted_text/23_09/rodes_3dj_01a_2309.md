# Towards an 800G-LR4 IMDD Specification Consensus - September 2023 update

## Page 1

Towards an 800G-LR4 IMDD Specification Consensus
                  - September 2023 update


    Roberto Rodes, Coherent

   Maxim Kuschnerov, Huawei

    Frank Chang, Source Photonics

    Rangchen (Ryan) Yu, SiFotonics

   Mark Kimber, Semtech

    Vipul Bhatt, Coherent

    Xiang Liu, Huawei

    Kazuhiko Naoe, Lumentum

    John Johnson, Broadcom

    Ernest Muhigana, Lumentum



                                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                      1
                                                                    Ethernet Task Force

## Page 2

Introduction


• This presentation is a status update on the 800GBASE-LR4 proposed specs in rodes_3dj_01_2307


This presentation recaps the specs with work that is underway, and updates on the progress since the
   last meeting
   CDq methodology with fiber segmentation
   DGDmax clarification with fiber segmentation
    Linear reference equalizer


We propose this specification as a baseline for 800GBASE-LR4 with further refinements based on
  contributions from the Task Force





                                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                      2
                                                                     Ethernet Task Force

## Page 3

Recap of Specs with consensus
                                  rodes_3dj_01_2307





                                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                        3
                                                                       Ethernet Task Force

## Page 4

Recap of Specs under investigation/discussion

                                                                  rodes_3dj_01_2307





    In addition, during the last LR4 baseline update presentation, question about DGDmax spec was
    brought up. This was later clarified on kuschnerov_3dj_optx_01_230829



                                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                        4
                                                                       Ethernet Task Force

## Page 5

Updates during last 2 months related to CD and DGD specs


Strong support of CDq methodology based on
  motions_3cwdfdj_2307
liu_3dj_01a_2307 presented CDq values as a function of number of
  segments.
       M=5 was suggested as reasonable assumption
kuschnerov_3dj_optx_01_230829 presented an update on DGDmax
  accounting for fiber segmentation and assuming linear receiver
   equalizer.
       M=4 was suggested as reasonable assumption
During discussion during the Ad-hoc, fiber expert participating in
  ITU-T recommended a more conservative DGDmax specification
   until more data comes available from ITU-T



  Following that recommendation and after offline discussion, this baseline proposal assumes the same fiber
  segmentation of M=4 for both CDq and DGDmax, with a +20% DGDmax for margin until more data is available




                                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                          5
                                                                          Ethernet Task Force

## Page 6

CDq min/max proposal

                 liu_3dj_01a_2307                                     kuschnerov_3df_02_221012





We propose to use CDqmin= -19.88ps/nm and CDqmax = 3.32ps/nm.
This corresponds to fiber segmentation M=4 and correlation between the different segment. liu_3dj_01a_2307
This CDq range is expected to have < 2dB penalty in Rx Sensitivity even with a linear receiver kuschnerov_3df_02_221012


                                                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                             6
                                                                             Ethernet Task Force

## Page 7

DGDmax proposal

                                                                         kuschnerov_3dj_optx_01_230829

Adopt a DGDmax = 4ps for 10km Ethernet.
   M=4 consistent with CDq results on DGDmax = 3.3ps based on
       kuschnerov_3dj_optx_01_230829
   3.3ps +20% (margin due to limited data)= 4ps DGDmax

Adopt PMD penalty in 800G LR4 baseline of 0.7dB based on linear
   receiver results in kuschnerov_3dj_optx_01_230829

Adopt a Max DGDmean= 0.8ps for transmitter compliance testing





                                                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                             7
                                                                             Ethernet Task Force

## Page 8

Reference Receiver Equalizer


In stojanovic_3dj_01_2307 presented a potential TDECQ metric based on FFE+MLSE.
However, based on the strong support for CDq methodology shown in motions_3cwdfdj_2307, and the
   analysis shown in liu_3dj_01a_2307, the authors believe it is feasible to maintain a linear reference receiver
   equalizer without MLSE.
As presented in rodes_3dj_01_2305, the reference receiver linear equalizer will need to have significantly
   larger number of taps.
rodes_3dj_02b_2305 discussed additional reason to use reference receiver linear equalizer with ~17taps
   even for low CD

We propose to use 17-tap as initial value for reference receiver linear equalizer for 800G-LR4 baseline spec
understanding that final value will be discussed when more experimental data is available





                                                         IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                         8
                                                                        Ethernet Task Force

## Page 9

Transmit Characteristics

Description                                                         800G-LR4 proposal    Unit                                                                          Receive Characteristics

Signaling rate, each lane (range)                                          113.4375          GBd
                                                                                                                        Description                                                     800G-LR4 proposal     Unit
Modulation format                                         PAM4
                                                                                                                                  Signaling rate, each lane (range)                                      113.4375           GBd
                                                                       1294.6 to 1296.6
                                                                                                             Modulation format                                      PAM4
                                                                       1299.1 to 1301.1
Lane wavelengths (range)                                                 nm
                                                                       1303.6 to 1305.6                                                                                                            Lane wavelengths (range)                                            1294.6 to 1296.6     nm
                                                                       1308.1 to 1310.1                                                                                                                                                                                  1299.1 to 1301.1
                                                                                                                                                                                  1303.6 to 1305.6Side-mode suppression ratio (SMSR), (min)                               30                dB
                                                                                                                                                                                  1308.1 to 1310.1
Total average launch power (max)                                            11.5             dBm
                                                                                             Damage threshold, each lane                                              6.5              dBm
Average launch power, each lane (max)                                         5.5             dBm
                                                                                                             Average receive power, each lane (max)                                   5.5              dBm
Average launch power, each lane (min)                                            -0.9             dBm
                                                                                                             Average receive power, each lane (min)                                     -8               dBm
Outer Optical Modulation Amplitude (OMAouter), each lane (max)              5.7             dBm
                                                                                                                   Receive power (OMAouter), each lane (max)                               5.7              dBm
Outer Optical Modulation Amplitude (OMAouter), each lane (min)
for TDECQ <1.4 dB                                                             1.9             dBm                 Difference in receive power between any two lanes (OMAouter) (max)      3.3                 dB
for 1.4 dB ≤ TDECQ ≤ 3.9 dB                                           0.5+TDECQ        dBm
                                                                                                                       Receiver reflectance (max)                                              -26                 dB
Difference in launch power between any two lanes                         3                 dB
                                                                                                                       Receiver sensitivity (OMAouter), each lane (max)
Transmitter and dispersion eye closure for PAM4 (TDECQ), each lane (max) *     3.9                dB
                                                                                                                                   for TECQ <1.4 dB                                                              -5.5              dBm
Transmitter eye closure for PAM4 (TECQ), each lane (max)                       3.2                dB                    for 1.4 dB ≤ TECQ ≤ 3.9 dB                                                    -6.9 + TECQ         dBm

|TDECQ-TECQ| (max)                                                          2.5                dB                   Stressed receiver sensitivity (OMAouter), each lane (max)                   -3               dBm

Over/under-shoot (max)                                              22            %                   Conditions of stressed receiver sensitivity test:

Transmitter power excursion (max)                                             3.1                                        Stressed eye closure for PAM4 (SECQ), lane under test *                    3.9                 dB

Extinction ratio, each lane (min)                                                3.5                dB               OMAouter of each aggressor lane                                         1.3              dBm

Transmitter transition time (max)                                       13                   ps             *Measured with a FFE 17-tap reference equalizer with SER=9.6e-3

Average launch power of OFF transmitter, each lane (max)                      -16             dBm

                                                                                  dB/H
RIN15.6OMA (max)                                                         -139                                                                                                            z          FEC Type 2 based on patra_3dj_01b_2303

Optical return loss tolerance (max)                                           15.6               dB

Transmitter reflectance (max)                                                -26                dB
*Measured with a FFE 17-tap reference equalizer with SER=9.6e-3       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                           9
                                                                          Ethernet Task Force

## Page 10

Link Power Budget
                                                                                                                               800G-LR4Tx & Rx specs                                                                Parameter                                            Unit
                                                                                                                                           proposal

                                                                                Power budget (for maximum TDECQ)                  11.3         dB

                                                                                                    Operating Distance                        10        km

                                                                                             Channel insertion loss                           6.3          dB

                                                                        Maximum discrete reflectance                      -35          dB

                                                                                                Allocation for penalties (for maximum TDECQ) *             5          dB

                                                                     *DGD=0.7dB and MPI= 0.4dB , kuschnerov_3dj_optx_01_230829 ,kuschnerov_3df_02a_221012

                                                               Transmitter compliance channel specifications

                                                                                                                  Dispersion
                                                                                                            Max mean DGD
                                                                             Minimum*            Maximum*

                                                                                                   -19.88 ps/nm**             +3.22 ps/nm**              0.8 ps

                                                                        *maximum and minimum wavelengths allowed by the wavelength plan.
                                                                                            **values are based on the CDq methodology with M=4 and Q=1e-4
                                                                 Fiber optic cabling (channel) characteristics

                                                                                                      Description             800GBASE-LR4      Unit

                                                                                       Channel insertion loss (max)             6.3               dB
                                           *
                                                                                                          Positive dispersion (max)              3.22              ps/nm

                                                                                             Negative dispersion (min)             -19.88             ps/nm
*TDECQ and SECQ measured with a FFE 17-tap reference equalizer with SER=9.6e-3
                                                                            DGDmax                    4                   ps


                                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                         10
                                                                          Ethernet Task Force

## Page 11

Conclusion



We have presented a status report on the consensus effort to propose an 800GBASE-LR4 baseline.

The progress since last meeting includes updated values for the following parameters:
    Fiber segmentation M=4 consistent for CDq and DGDmax values
     CDq min= -19.88ps/nm and CDq max= 3.22ps/nm
     DGDmax of 4ps and DGD penalty of 0.7dB
   TDECQ reference equalizer of 17-tap FFE (no MLSE)


We expect further refinement as the task force progresses and more data comes available





                                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                       11
                                                                        Ethernet Task Force

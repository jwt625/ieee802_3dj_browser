# Baseline proposals for 200G/L PMD specifications for single wavelength 500m and 2km standards

## Page 1

Baseline proposals for 200G/L PMD
specifications for single wavelength
   500m and 2km standards

                        Brian Welch (Cisco)

                   Jonathan Ingham (Huawei)
                          Eric Bernier (Huawei)





                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  1

## Page 2

Supporters

• Ken Jackson (Sumitomo Electric)
• Pirooz Tooyserkani (Cisco)
• Frank Chang (Source Photonics)
• Jose Castro (Panduit)
• Pavel Zivny (Tektronix)





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  2

## Page 3

Overview

• Continuation of work shown in welch_3dj_01a_230206
      • No change to any spec tables
      • Addition of logic diagrams and ancillary details
• Two PMD types under consideration:
      •  Single Wavelength 500m: 200GBASE-DR1, 400GBASE-DR2, 800GBASE-DR4, 1.6TBASE-DR8
      •  Single Wavelength 2km: 200GBASE-FR1, 800GBASE-DR4-2, 1.6TBASE-DR8-2
• Two options shown for each
      • Option A (Type 1†): Use RS(544,514) FEC protection for PMD
      • Option B (Type 2†): Use RS(544,514)+Inner Code FEC protection for PMD

         † From brown_3dj_optx_adhoc_01a_230222





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

BER Requirements

• Option A: The BER of the PMD link shall be less than 2.4 x 10-4 provided that the
  error statistics are sufficiently random that this results in a frame loss ratio of less
  than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap when
  processed with an 800GBASE-R/1.6TBASE-R PCS.
• Option B: The BER of the PMD link shall be less than 4.85 x 10-3 provided that the
  error statistics are sufficiently random that this results in a frame loss ratio of less
  than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap when
  processed with an 800GBASE-R/1.6TBASE-R PCS and inner code FEC sublayer.
     • Note: Exact pre-FEC BER level for Option B may vary.





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

TDECQ reference equalizer

• Propose to continue the use of a 5-tap T-spaced FFE as the TDECQ
  reference equalizer
• Longer reference equalizers reduce the demand on the Tx but transfer this
  to the Rx, since the test signal for the stressed Rx sensitivity test is
  calibrated using the reference equalizer
• Longer reference equalizers may lead to interoperability issues, as they
 mask a wider range of Tx impairments
• Rx implementations may use significantly more capable equalization, even
 MLSE, to achieve margin relative to the specifications. A longer reference
  equalizer reduces the potential margin
• Target SER for TDECQ measurement: Option A = 4.8e-4, Option B = 9.7e-3




                                                                                                                                    5

## Page 6

Option A (Type 1): RS(544,514)





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  6

## Page 7

From brown_3dj_optx_adhoc_01a_230222

 Location in Ethernet Stack: Type 1
                               Optional MII extender if
                                 additional AUI(s) are required

           MAC/RS         MAC/RS         MAC/RS

             MII               MII               MII
           MII Extender      MII Extender      MII Extender
             MII               MII               MII
                                                          PCS based on RS(544,514) FEC                                            PCS (FEC)
                                   PMA
                            PCS (FEC)           AUI
PHY                     PMA         PMA
            PCS (FEC)           AUI              AUI
          PMA         PMA         PMA
          PMD         PMD         PMD                                 200G/L Optical PMD
            MDI           MDI           MDI
          Medium        Medium        Medium

        PHY with no AUI    PHY with one     PHY with two
                               AUI              AUI


                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  7

## Page 8

Proposed Transmitter Specifications

                         Option A: RS(544,514), Pre-FEC BER = 2.4e-4                            500m                     2km
                                                                                      200GBASE-DR1                 200GBASE-FR1
                                                                                      400GBASE-DR2                400GBASE-DR2-2
                                           Description                                                                                                                  Unit
                                                                                      800GBASE-DR4                800GBASE-DR4-2
                                                                                           1.6TBASE-DR8                  1.6TBASE-DR8-2
    Signaling rate, each lane (Range)                                                                106.25 ± 50 ppm                 106.25 ± 50 ppm             GBd
    Modulation Format                                                             PAM4                    PAM4
    Lane wavelengths (range)                                                                      1304.5 to 1317.5                 1304.5 to 1317.5            nm
    Side-mode suppression ratio (SMSR), (min)                                                        30                           30                    dB
    Average launch power, each lane (max)                                                            4                            4                 dBm
    Average launch power, each lane (min)                                                                            -1.9                                  -2.1                dBm
    Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                               4.2                                4.2                 dBm
    Outer Optical Modulation Amplitude (OMAouter), each lane(min)
     for TDECQ < 1.4dB                                                                                          0.2                                0.9                 dBm
    for 1.4 dB ≤ TDECQ ≤ 3.4 dB                                                                   -1.2+TDECQ                     -0.5+TDECQ              dBm
    Transmitter and dispersion eye closure (TDECQ), each lane (max)                                                 3.4†                                 3.4†                    dB
   TECQ (max)                                                                                                      3.4†                                 3.4†                    dB
    | TDECQ - TECQ| (max)                                                                                      2.5                                2.5                    dB
    Average launch power of OFF transmitter, each lane (max)                                                  -15                               -15                 dBm
    Extinction ratio, each lane, (min)                                                                             3.5                                3.5                    dB
    Transmitter transition time (max)                                                                            8.5                                8.5                        ps
    Transmitter over/under-shoot (max)                                                             22                           22               %
    RINx OMA (max)                                                                                     -137                            -137                    dB/Hz
    Optical return loss tolerance (max)                                                                21.4 (15.5 for DR1)                21.4 (17.1 for FR1)              dB
    Transmitter reflectance (max)                                                                            -26                               -26                    dB
     † Measured with FFE5 reference equalizer and SER = 4.8e-4                                                                                        400GBASE-DR2-2 is not an active 802.3dj objective



Option A: RS(544,514)
                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  8

## Page 9

Proposed Receiver Specifications


                      Option A: RS(544,514), Pre-FEC BER = 2.4e-4                           500m                    2km
                                                                                 200GBASE-DR1                200GBASE-FR1
                                                                                 400GBASE-DR2               400GBASE-DR2-2
                                        Description                                                                                                             Unit
                                                                                 800GBASE-DR4               800GBASE-DR4-2
                                                                                       1.6TBASE-DR8                 1.6TBASE-DR8-2
  Signaling rate, each lane (Range)                                                            106.25 ± 50 ppm                106.25 ± 50 ppm             GBd
  Modulation Format                                                          PAM4                   PAM4
  Lane wavelengths (range)                                                                  1304.5 to 1317.5                1304.5 to 1317.5           nm
  Damage threshold, each lane                                                                 5                           5                 dBm
  Average receive power, each lane (max)                                                        4                           4                 dBm
  Average receive power, each lane (min)                                                                       -4.9                                 -6.1                dBm

  Receive power, each lane (OMAouter) (max)                                                               4.2                               4.2                dBm
  Receiver reflectance (max)                                                                           -26                              -26                   dB
  Receiver sensitivity (OMAouter), each lane (max)
   for TECQ < 1.4dB                                                                                              -2.9                                 -3.5                dBm
   for 1.4 dB ≤ TECQ ≤ 3.4 dB                                                                    -4.3+TECQ                     -4.9+TECQ              dBm
  Stressed receiver sensitivity (OMAouter), each lane (max)†                                                      -0.9                                 -1.5                dBm

  Conditions of stressed receiver sensitivity test:
  SECQ                                                                                                        3.4†                                3.4†                   dB

  OMAouter of each aggressor lane                                                                          2.1                               2.1                dBm

    † Measured with FFE5 reference equalizer and SER= 4.8e-4                                                                                          400GBASE-DR2-2 is not an active 802.3dj objective




Option A: RS(544,514)
                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  9

## Page 10

Proposed Link Budget


                      Option A: RS(544,514), Pre-FEC BER = 2.4e-4                           500m                    2km
                                                                                 200GBASE-DR1                200GBASE-FR1
                                                                                 400GBASE-DR2               400GBASE-DR2-2
                                        Description                                                                                                             Unit
                                                                                 800GBASE-DR4               800GBASE-DR4-2
                                                                                       1.6TBASE-DR8                 1.6TBASE-DR8-2
  Power budget (for max TDECQ)                                                                          6.5                               7.8                   dB
  Operating distance                                                                       500                         2000             m
  Channel insertion loss                                                                      3                           4                    dB

  Maximum discrete reflectance                                                                        -35                              -35                   dB
  Allocation for penalties (for max TDECQ)                                                                  3.5                               3.8                   dB
  Additional insertion loss allowed                                                              0                           0                    dB

                                                                                                                                               400GBASE-DR2-2 is not an active 802.3dj objective





Option A: RS(544,514)
                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

Illustrative Spec

                          Option A : 500m                                                         Option A : 2km

   5                                                                                                    5



   4                                                                                                    4
                                                                                                      1.3 dB
   3                                  2 dB                         3



   2                                                                                                    2



   1                                                                                                    1(dBm)                                                                                                                                                                                                                                  (dBm)
OMA 0                                                                                                                                    OMA 0


    -1                                                                                                                            -1



    -2                                                                                                                            -2



    -3                                                                                                                            -3



    -4                                                                                                                            -4
      0           0.5         1           1.5         2           2.5         3           3.5         4           0           0.5         1           1.5         2           2.5         3           3.5         4

                                    TDECQ/TECQ (dB)                                                                         TDECQ/TECQ (dB)


                   OMA (max)      OMA (min)          Sensitivity (max)                                       OMA (max)      OMA (min)          Sensitivity (max)


                                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 11

## Page 12

Option B (Type 2):
RS(544,514)+Inner Code





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 12

## Page 13

From brown_3dj_optx_adhoc_01a_230222

   Location in Ethernet Stack: Type 2
                              Optional MII extender if
                                additional AUI(s) are required


          MAC/RS         MAC/RS         MAC/RS

            MII               MII               MII
          MII Extender      MII Extender      MII Extender
            MII               MII               MII
                                          PCS (FECO)            PCS based on RS(544,514) FEC
                                   PMA
                          PCS (FECO)           AUI
PHY                     PMA         PMA
                              AUI              AUI
          PCS (FECO)        PMA         PMA
                FECI                FECI                FECI                                              Inner Code†
          PMA         PMA         PMA
         PMD         PMD         PMD                                 200G/L Optical PMD
           MDI           MDI           MDI
          Medium        Medium        Medium
                                                                                          † A specific inner code is not part of this proposal
            PHY with no AUI       PHY with one AUI       PHY with two AUI

                                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 13

## Page 14

Proposed Transmitter Specifications


                    Option B: RS(544,514) + Inner Code, Pre-FEC BER = 3.85e-3                        500m                    2km
                                                                                       200GBASE-DR1                200GBASE-FR1
                                                                                       400GBASE-DR2               400GBASE-DR2-2
                                            Description                                                                                                                Unit
                                                                                       800GBASE-DR4               800GBASE-DR4-2
                                                                                             1.6TBASE-DR8                 1.6TBASE-DR8-2
    Signaling rate, each lane (Range)                                                              112.5 -113.4375 ± 50 ppm        112.5 -113.4375 ± 50 ppm          GBd
    Modulation Format                                                              PAM4                   PAM4
    Lane wavelengths (range)                                                                       1304.5 to 1317.5                1304.5 to 1317.5            nm
    Side-mode suppression ratio (SMSR), (min)                                                         30                          30                    dB
    Average launch power, each lane (max)                                                             4                           4                 dBm
    Average launch power, each lane (min)                                                                            -2                                 -2.2                dBm
    Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                                4.2                               4.2                dBm
    Outer Optical Modulation Amplitude (OMAouter), each lane(min)
     for TDECQ < 1.3dB                                                                                           0.1                               0.8                dBm
    for 1.3 dB ≤ TDECQ ≤ 2.8 dB                                                                    -1.2+TDECQ                    -0.5+TDECQ              dBm
    Transmitter and dispersion eye closure (TDECQ), each lane (max)                                                  2.8‡                                2.8‡                    dB
   TECQ (max)                                                                                                        2.8‡                                2.8‡                    dB
    | TDECQ - TECQ| (max)                                                                                       1.9                               1.9                    dB
    Average launch power of OFF transmitter, each lane (max)                                                   -15                              -15                dBm
    Extinction ratio, each lane, (min)                                                                               3.5                               3.5                    dB
    Transmitter transition time (max)                                                                              8.0                               8.0                       ps
    Transmitter over/under-shoot (max)                                                              22                          22               %
    RINx OMA (max)                                                                                      -137                           -137                   dB/Hz
    Optical return loss tolerance (max)                                                                 21.4 (15.5 for DR1)               21.4 (17.1 for FR1)              dB
    Transmitter reflectance (max)                                                                              -26                              -26                    dB

      ‡ Measured with FFE5 reference equalizer and SER = 9.7e-3                                                                                        400GBASE-DR2-2 is not an active 802.3dj objective


Option B: RS(544,514) + Inner Code
                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 14

## Page 15

Proposed Receiver Specifications

                                                                             500m                   2km
                                                                                   200GBASE-DR1               200GBASE-FR1
                                                                                   400GBASE-DR2              400GBASE-DR2-2
                                          Description                                                                                                           Unit
                                                                                   800GBASE-DR4              800GBASE-DR4-2
                                                                                        1.6TBASE-DR8               1.6TBASE-DR8-2
    Signaling rate, each lane (Range)                                                          112.5 -113.4375 ± 50 ppm       112.5 -113.4375 ± 50 ppm         GBd
   Modulation Format                                                          PAM4                  PAM4
   Lane wavelengths (range)                                                                   1304.5 to 1317.5               1304.5 to 1317.5           nm
   Damage threshold, each lane                                                                 5                          5                dBm
   Average receive power, each lane (max)                                                        4                          4                dBm
   Average receive power, each lane (min)                                                                       -4.9                               -6.1               dBm
    Receive power, each lane (OMAouter) (max)                                                                4.2                              4.2                dBm
    Receiver reflectance (max)                                                                            -26                            -26                   dB
    Receiver sensitivity (OMAouter), each lane (max)
    for TECQ < 1.3dB                                                                                             -3                                -3.6               dBm
    for 1.3 dB ≤ TECQ ≤ 2.8 dB                                                                    -4.3+TECQ                    -4.9+TECQ             dBm
    Stressed receiver sensitivity (OMAouter), each lane (max)†                                                      -1.5                               -2.1               dBm
    Conditions of stressed receiver sensitivity test:
   SECQ†                                                                                                        2.8‡                              2.8‡                   dB

    OMAouter of each aggressor lane                                                                          1.6                              1.6                dBm

     ‡ Measured with FFE5 reference equalizer and SER = 9.7e-3



                                                                                                                                              400GBASE-DR2-2 is not an active 802.3dj objective


Option B: RS(544,514) + Inner Code
                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 15

## Page 16

Proposed Link Budget


                 Option B: RS(544,514) + Inner Code, Pre-FEC BER = 3.85e-3                      500m                    2km
                                                                                  200GBASE-DR1               200GBASE-FR1
                                                                                  400GBASE-DR2              400GBASE-DR2-2
                                         Description                                                                                                            Unit
                                                                                  800GBASE-DR4              800GBASE-DR4-2
                                                                                        1.6TBASE-DR8                1.6TBASE-DR8-2
  Power budget (for max TDECQ)                                                                            5.9                              7.2                   dB
  Operating distance                                                                        500                        2000            m
  Channel insertion loss                                                                       3                          4                    dB

  Maximum discrete reflectance                                                                         -35                            -35                   dB
  Allocation for penalties (for max TDECQ)                                                                   2.9                              3.2                   dB
  Additional insertion loss allowed                                                               0                          0                    dB


                                                                                                                                              400GBASE-DR2-2 is not an active 802.3dj objective





Option B: RS(544,514) + Inner Code
                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 16

## Page 17

Illustrative Spec

                          Option B : 500m                                                        Option B : 2km

   5                                                                                                     5



   4                                                                                                     4

                                                                                                         1.9 dB
   3                                            2.6 dB                  3


   2                                                                                                     2



   1                                                                                                     1(dBm)                                                                                                                                                                                                                                    (dBm)

   0                                                                                                     0OMA                                                                                                                                         OMA


    -1                                                                                                                             -1



    -2                                                                                                                             -2



    -3                                                                                                                             -3



    -4                                                                                                                             -4
      0                0.5             1                1.5             2                2.5             3           0               0.5            1               1.5            2               2.5            3

                                     TDECQ/TECQ (dB)                                                                        TDECQ/TECQ (dB)


                    OMA (max)      OMA (min)          Sensitivity (max)                                       OMA (max)      OMA (min)          Sensitivity (max)


                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 17

## Page 18

Summary

• Baseline proposals are presented for 500m and 2km 200G/L single
 wavelength reach objectives, for two different FEC options
 [RS(544,514) only vs. RS(544,514) + inner code]
    • Options differ from each other in signaling rate and BER/SER specifications
     (and affiliated specifications).





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 18

## Page 19

Backup





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 19

## Page 20

From gustlin_3dj_optx_adhoc_01a_230222

  Relationship to 200G/L AUIs

                                                                  Link under consideration
                                                                                   Single RS544 FEC spanning the link


 M   P   P                    P                 P    F  P  P       P  P  F  P                  P                  P   P   M
                             AUI(1)                             AUI(2)                 PMD                           AUI(3)                           AUI(4)  A   C   M                M              M   E  M M     M M  E  M              M              M   C   A
 C   S   A                    A                 A   C  A  D      D  A  C  A                  A                  A   S   C
                    Medium Loss                Medium Loss                                         Medium Loss               Medium Loss
                         ~22dB                       ~22dB                                                   ~22dB                      ~22dB
                            ~1e-5                          ~1e-5                                                         ~1e-5                         ~1e-5

    Includes                                                   Possible use of Inner FEC code                                                Includes
 RS(544,514,10)                                                  Concatenation                                                 RS(544,514,10)
                                                                        (several candidates)


                                                                 Link under consideration
                          RS544 FEC segment 1                        RS544 FEC segment 2                             RS544 FEC segment 3


M   X   P                             P   X   PC  F  P  P        P  P  F  PC  X   P                            P   X   M                                       AUI(1)                                 PMD                                                     AUI(2)
 A   S   M                       M   S   S   E  M M      M M  E  S   S   M                      M   S   A
 C        A                             A           C  A  D       D  A  C           A                            A       C                                  High Loss                                                                                                     High loss
                                ~36dB                                                                                            ~36dB
                                    ~1e-4                                                                                                       ~1e-4

   Includes                                                   Possible use of Inner FEC code                                               Includes
RS(544,514,10)                                                   Concatenation                                                 RS(544,514,10)
                                                                       (several candidates)

                                                 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 20

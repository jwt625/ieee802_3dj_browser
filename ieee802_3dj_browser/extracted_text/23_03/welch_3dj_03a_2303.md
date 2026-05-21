# Baseline proposal for 200G/L PMD specification for 4 wavelengths over a single SMF in each direction with lengths up to at least 2km

## Page 1

Baseline proposal for 200G/L PMD
  specification for 4 wavelengths over a
single SMF in each direction with lengths
         up to at least 2km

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

• Compliment to welch_3dj_01_0323
      •  Baseline proposals for 200G/L PMD specifications for single wavelength 500m and 2km standards
• Two options shown
      • Option A (Type 1†): Use RS(544,514) FEC protection for PMD
      • Option B (Type 2†): Use RS(544,514)+Inner Code FEC protection for PMD
• Key differences vs. 400GBASE-FR4
      •  Increase in signaling rate to reflect higher data rate
      • 1.5dB upward shift in power budget
      •  Additional 0.2 dB to TDECQ budget (for Option A): Allocation for higher dispersion
               •  0.1 dB additional for Option B (Due to different target SER)


       † From brown_3dj_optx_adhoc_01a_230222




                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

BER Requirements

• Option A: The BER of the PMD link shall be less than 2.4 x 10-4 provided that the
  error statistics are sufficiently random that this results in a frame loss ratio of less
  than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap when
  processed with an 800GBASE-R PCS.
• Option B: The BER of the PMD link shall be less than 4.85 x 10-3 provided that the
  error statistics are sufficiently random that this results in a frame loss ratio of less
  than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap when
  processed with an 800GBASE-R PCS and inner code FEC sublayer.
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

CWDM TDECQ with chirp factor ranges

                 Si/LiNbO3 MZM                               EAM
       Horizontal box represents 0 < a < 0.2                     Horizontal box represents 0 < a < 0.5
    10                                                          10

     9                                             7             9                                             7

     8                                             6             8                                             6
                                                                                                       (dB)                                                                                                                    (dB)
     7                                             5             7                                             5
   (dB)                                                                                                                    (dB)     6                                             4             6                                             4                                                                                                                                                                                     penalty                                                                                                                                                                                                          penalty
     5                                             3             5                                             3   TDECQ                          α = 1                                    TDECQ                          α = 1
     4                                             2             4                                             2                                                                                                                                                                                                                                                                  Dispersion                                                                                                                                                                                                                                                                                                 Dispersion
     3                                             1             3                                             1

     2                        α = 0   0             2                        α = 0   0
     1                                                           1
    1260       1280       1300       1320       1340             1260       1280       1300       1320       1340
                     wavelength (nm)                                              wavelength (nm)

  106.25 GBd with TDECQ SER target of 4.8 x 10–4                               From ingham_3df_01_221011
  2 km SMF
  5-tap FFE reference equalizer                                                                                               6

## Page 7

Option A (Type 1): RS(544,514)





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  7

## Page 8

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


                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  8

## Page 9

Proposed Transmitter Specifications
                                 Option A: RS(544,514), Pre-FEC BER = 2.4e-4
                                                     Description                                                    800GBASE-FR4                      Unit
    Signaling rate, each lane (Range)                                                                                   106.25 ± 50 ppm                 GBd
   Modulation Format                                                                           PAM4
                                                                                                                   1264.5 to 1277.5
                                                                                                                   1284.5 to 1297.5
   Lane wavelengths (range)                                                                                         nm
                                                                                                                   1304.5 to 1317.5
                                                                                                                   1324.5 to 1337.5
   Side-mode suppression ratio (SMSR), (min)                                                                          30                        dB
   Average launch power, each lane (max)                                                                                            4.9                    dBm
   Average launch power, each lane (min)                                                                                                   -1.5                    dBm
   Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                                                     4.3                    dBm
   Outer Optical Modulation Amplitude (OMAouter), each lane(min)
     for TDECQ < 1.4dB                                                                                                                1.3                    dBm
    for 1.4 dB ≤ TDECQ ≤ 3.6 dB                                                                                      -0.1+TDECQ                 dBm
    Transmitter and dispersion eye closure (TDECQ), each lane (max)                                                                    3.6                        dB
   TECQ (max)                                                                                                                       3.6                        dB
   | TDECQ - TECQ| (max)                                                                                                            2.5                        dB
   Average launch power of OFF transmitter, each lane (max)                                                                       -15                    dBm
    Extinction ratio, each lane, (min)                                                                                                   3.5                        dB
    Transmitter transition time (max)                                                                                                  8.5                            ps
    Transmitter over/under-shoot (max)                                                                               22                  %
    RINx OMA (max)                                                                                                         -137                        dB/Hz
    Optical return loss tolerance (max)                                                                                           17.1                        dB
    Transmitter reflectance (max)                                                                                                 -26                        dB




    † Measured with FFE5 reference equalizer and SER = 4.8e-4


Option A: RS(544,514)
                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  9

## Page 10

Proposed Receiver Specifications


                               Option A: RS(544,514), Pre-FEC BER = 2.4e-4
                                                  Description                                                   800GBASE-FR4                      Unit
  Signaling rate, each lane (Range)                                                                                  106.25 ± 50 ppm                 GBd
  Modulation Format                                                                          PAM4
                                                                                                                1264.5 to 1277.5
                                                                                                                1284.5 to 1297.5
  Lane wavelengths (range)                                                                                       nm
                                                                                                                1304.5 to 1317.5
                                                                                                                1324.5 to 1337.5
  Damage threshold, each lane                                                                                                    5.9                    dBm
  Average receive power, each lane (max)                                                                                         4.9                    dBm
  Average receive power, each lane (min)                                                                                                -5.5                   dBm
  Receive power, each lane (OMAouter) (max)                                                                                       4.3                    dBm
  Receiver reflectance (max)                                                                                                  -26                        dB
  Receiver sensitivity (OMAouter), each lane (max)
  for TECQ < 1.4dB                                                                                                                        -3.1                   dBm
  for 1.4 dB ≤ TECQ ≤ 3.6 dB                                                                                                          -4.5 + TECQ                 dBm
  Stressed receiver sensitivity (OMAouter), each lane (max)†                                                                               -0.9                   dBm
  Conditions of stressed receiver sensitivity test:
  SECQ†                                                                                                                          3.6                        dB

  OMAouter of each aggressor lane                                                                                                 3.5                    dBm


    † Measured with FFE5 reference equalizer and SER= 4.8e-4




Option A: RS(544,514)
                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

Proposed Link Budget


                              Option A: RS(544,514), Pre-FEC BER = 2.4e-4
                                                 Description                                                    800GBASE-FR4                      Unit
Power budget (for max TDECQ)                                                                                    8                        dB
Operating distance                                                                                            2000                m
Channel insertion loss                                                                                            4                         dB
Maximum discrete reflectance                                                                                                 -35                        dB
Allocation for penalties (for max TDECQ)                                                                             4                         dB
Additional insertion loss allowed                                                                                   0                         dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 11

## Page 12

Illustrative Spec
                                                         Option A : 800G-FR4

   5

   4                                                                                             0.8 dB


   3



   2

(dBm) 1
OMA 0


    -1



    -2



    -3



    -4
      0                          0.5                     1                          1.5                     2                          2.5                     3                         3.5                     4

                                                                             TDECQ/TECQ (dB)


                                                        OMA (max)     OMA (min)          Sensitivity


                                                 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 12

## Page 13

Option B (Type 2):
RS(544,514)+Inner Code





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 13

## Page 14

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

                                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 14

## Page 15

Proposed Transmitter Specifications

                          Option B: RS(544,514) + Inner Code, Pre-FEC BER = 3.85e-3
                                                    Description                                                      800GBASE-FR4                       Unit
 Signaling rate, each lane (Range)                                                                                     112.5 -113.4375 ± 50 ppm              GBd
 Modulation Format                                                                               PAM4
                                                                                                                    1264.5 to 1277.5
                                                                                                                     1284.5 to 1297.5
 Lane wavelengths (range)                                                                                            nm
                                                                                                                     1304.5 to 1317.5
                                                                                                                     1324.5 to 1337.5
 Side-mode suppression ratio (SMSR), (min)                                                                              30                         dB
 Average launch power, each lane (max)                                                                                                 4.9                    dBm
 Average launch power, each lane (min)                                                                                                        -1.6                    dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                                                         4.3                    dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(min)
 for TDECQ < 1.3dB                                                                                                                    1.2                    dBm
 for 1.3 dB ≤ TDECQ ≤ 2.9 dB                                                                                          -0.2+TDECQ                  dBm
 Transmitter and dispersion eye closure (TDECQ), each lane (max)                                                                         2.9                         dB
 TECQ (max)                                                                                                                           2.9                         dB
 | TDECQ - TECQ| (max)                                                                                                                1.9                         dB
 Average launch power of OFF transmitter, each lane (max)                                                                           -15                    dBm
 Extinction ratio, each lane, (min)                                                                                                        3.5                         dB
 Transmitter transition time (max)                                                                                      8                              ps
 Transmitter over/under-shoot (max)                                                                                   22                   %
 RINx OMA (max)                                                                                                             -137                         dB/Hz
 Optical return loss tolerance (max)                                                                                                17.1                        dB
 Transmitter reflectance (max)                                                                                                     -26                         dB



  ‡ Measured with FFE5 reference equalizer and SER = 9.7e-3



                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 15

## Page 16

Proposed Receiver Specifications
                        Option B: RS(544,514) + Inner Code, Pre-FEC BER = 3.85e-3
                                                 Description                                                   800GBASE-FR4                      Unit
Signaling rate, each lane (Range)                                                                                112.5 -113.4375 ± 50 ppm             GBd
Modulation Format                                                                           PAM4
                                                                                                               1264.5 to 1277.5
                                                                                                               1284.5 to 1297.5
Lane wavelengths (range)                                                                                        nm
                                                                                                               1304.5 to 1317.5
                                                                                                               1324.5 to 1337.5
Damage threshold, each lane                                                                                                     5.9                    dBm
Average receive power, each lane (max)                                                                                           4.9                    dBm
Average receive power, each lane (min)                                                                                                  -5.6                   dBm
Receive power, each lane (OMAouter) (max)                                                                                        4.3                    dBm
Receiver reflectance (max)                                                                                                    -26                       dB
Receiver sensitivity (OMAouter), each lane (max)
for TECQ < 1.3dB                                                                                                                         -3.3                   dBm
for 1.3 dB ≤ TECQ ≤ 2.9 dB                                                                                                           -4.6 + TECQ                 dBm
Stressed receiver sensitivity (OMAouter), each lane (max)†                                                                                -1.7                   dBm
Conditions of stressed receiver sensitivity test:
SECQ†                                                                                                                           2.9                        dB

OMAouter of each aggressor lane                                                                                                   2.4                    dBm




  ‡ Measured with FFE5 reference equalizer and SER = 9.7e-3





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 16

## Page 17

Proposed Link Budget

                        Option B: RS(544,514) + Inner Code, Pre-FEC BER = 3.85e-3
                                                 Description                                                    800GBASE-FR4                      Unit
Power budget (for max TDECQ)                                                                                                     7.3                        dB
Operating distance                                                                                            2000                m
Channel insertion loss                                                                                            4                        dB
Maximum discrete reflectance                                                                                                 -35                        dB
Allocation for penalties (for max TDECQ)                                                                                            3.4                        dB
Additional insertion loss allowed                                                                                   0                        dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 17

## Page 18

Illustrative Spec
                                                        Option B : 800G-FR4

   5



   4
                                                                                       1.6 dB

   3



   2



   1
(dBm)
OMA 0


    -1



    -2



    -3



    -4
      0                             0.5                        1                             1.5                        2                             2.5                        3                             3.5

                                                                            TDECQ/TECQ (dB)


                                                       OMA (max)     OMA (min)          Sensitivity


                                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 18

## Page 19

Summary

• Baseline proposals are presented for the 800G 2km four wavelength
 reach objective, for two different FEC options [RS(544,514) only vs.
 RS(544,514) + inner code]
    • Options differ from each other in signaling rate and BER/SER specifications
     (and affiliated specifications).





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 19

## Page 20

Backup





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 20

## Page 21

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

                                                 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 21

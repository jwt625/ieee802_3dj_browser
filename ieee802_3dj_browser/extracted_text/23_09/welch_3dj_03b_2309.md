# Baseline Proposals for 200G/L PMD Specifications for Single Wavelength 500m and 2km Standards

## Page 1

Baseline proposals for 200G/L PMD
specifications for single wavelength
    500 m and 2 km standards

                        Brian Welch (Cisco)
                   Jonathan Ingham (Huawei)
                          Eric Bernier (Huawei)
                          Piers Dawe (Nvidia)





                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  1

## Page 2

Supporters

• Upen Reddy Kareti (Cisco)
• Jeff Maki (Juniper Networks)
• Mark Kimber (Semtech)
• Sridhar Ramesh (Maxlinear)
• Frank Chang (Source Photonics)
• Rangchen Yu (SiFotonics)
• Phil Sun (Credo)
• Karen Liu (Nubis Communications)




                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  2

## Page 3

Caveats and Disclaimers


This presentation is only intended to present options for baseline
proposals for transmitter, receiver, and channel specifications. It is not
intended to recommend a specific PMD approach for accommodating
the two FEC modes (common PMD or separate PMD)





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

Overview


Revisions relative to Welch_3dj_01_2307:
• Updates to nomenclature around FEC operation modes: Next Slide

• Updates to BER for inner_FEC: Revised to 4.8e-3
    • Previously tentatively indicated as 3e-3

• Updates to Reference EQ depth: Revised to TBD
    • Previously tentatively indicated as FFE9





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

FEC Definitions

• Mode_FECo: Optical link runs with RS(544,514) FEC protection.

• Mode_FECi: Optical link runs with RS(544,514) FEC protection
 operating as an outer code, supplemented by Hamming(128,120) FEC
  protection operating as an inner code.





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  5

## Page 6

BER Requirements

• Mode_FECo : The BER of the PMD link shall be less than 2.4 x 10-4 provided that the
  error statistics are sufficiently random that this results in a frame loss ratio of less
  than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap when processed
  with an 800GBASE-R/1.6TBASE-R PCS.


• Mode_FECi : The BER of the PMD link shall be less than 4.8 x 10-3 provided that the
  error statistics are sufficiently random that this results in a frame loss ratio of less
  than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap when processed
  with an 800GBASE-R/1.6TBASE-R PCS and inner code FEC sublayer.





                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  6

## Page 7

Location in Ethernet Stack: Mode_FECo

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

Location in Ethernet Stack: Mode_FECi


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
                FECI                FECI                FECI                                  Hamming(128,120)
          PMA         PMA         PMA
         PMD         PMD         PMD                                 200G/L Optical PMD
           MDI           MDI           MDI
          Medium        Medium        Medium

            PHY with no AUI       PHY with one AUI       PHY with two AUI
                                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  8

## Page 9

Common Optical Specification
Single PMD





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  9

## Page 10

Common Optical Specification

• Transmitter is allowed to comply to either Mode_FECo or Mode_FECi
 operating condition

• Receiver is required to comply to both Mode_FECo and Mode_FECi
 operation conditions





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

Proposed Transmitter Specifications
                                                                     200GBASE-DR1                             200GBASE-FR1
                                                                     400GBASE-DR2                             400GBASE-DR2-2
                                                                     800GBASE-DR4                             800GBASE-DR4-2
                             Description                                                                                                                               Unit
                                                                          1.6TBASE-DR8                               1.6TBASE-DR8-2
                                                          Mode_FECo           Mode_FECi          Mode_FECo            Mode_FECi
 Signaling rate, each lane (range)                                      106.25 ± 50 ppm      113.4375 ± 50 ppm       106.25 ± 50 ppm        113.4375 ± 50 ppm      GBd
 Modulation Format                                                 PAM4                               PAM4
 Lane wavelengths (range)                                                      1304.5 to 1317.5                               1304.5 to 1317.5              nm
 Side-mode suppression ratio (SMSR), (min)                                          30                                        30                        dB
 Average launch power, each lane (max)                                             4                                         4                    dBm
 Average launch power, each lane (min)                                                         -2.8                                                  -2.1                   dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(max)                              4.2                                               4.2                   dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(min)
  for TDECQ < 1.4 dB                                                                       0.2                                               0.9                   dBm
  for 1.4 dB ≤ TDECQ ≤ TDECQ (max)                                                        -1.2 + TDECQ                                        -0.5 + TDECQ                dBm
 Transmitter and dispersion eye closure (TDECQ), each lane (max)                  3.4a                 TBDb                      3.4a                  TBDb            dB
 TECQ (max)                                                                        3.4a                 TBDb                      3.4a                  TBDb            dB
 |TDECQ - TECQ| (max)                                                             2.5a                 TBDb                      2.5a                  TBDb            dB
 Average launch power of OFF transmitter, each lane (max)                                  -15                                             -15                   dBm
 Extinction ratio, each lane, (min)                                                            3.5                                               3.5                       dB
 Transmitter transition time (max)                                                  8                                         8                            ps
 Transmitter over/under-shoot (max)                                               22                                        22                  %
 RINxOMA (max)                                                                     -139                                          -139                       dB/Hz
 Optical return loss tolerance (max)                                                21.4 (15.5 for DR1)                               21.4 (17.1 for FR1)                 dB
 Transmitter reflectance (max)                                                            -26                                             -26                       dB



   a Measured with FFETBD reference equalizer with SER = 4.8e-4
  b Measured with FFETBD reference equalizer with SER = 9.6e-3


                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 11

## Page 12

Proposed Receiver Specifications

                                                                  200GBASE-DR1                            200GBASE-FR1
                                                                  400GBASE-DR2                           400GBASE-DR2-2
                                                                  800GBASE-DR4                           800GBASE-DR4-2
                          Description                                                                                                                         Unit
                                                                       1.6TBASE-DR8                             1.6TBASE-DR8-2
                                                          Mode_FECo           Mode_FECi           Mode_FECo           Mode_FECi
Signaling rate, each lane (range)                                   106.25 ± 50 ppm      113.4375 ± 50 ppm      106.25 ± 50 ppm      113.4375 ± 50 ppm     GBd
Modulation Format                                               PAM4                             PAM4
Lane wavelengths (range)                                                    1304.5 to 1317.5                             1304.5 to 1317.5             nm
Damage threshold, each lane                                                   5                                       5                   dBm
Average receive power, each lane (max)                                          4                                       4                   dBm
Average receive power, each lane (min)                                                     -5.8                                                -6.1                  dBm
Receive power, each lane (OMAouter) (max)                                               4.2                                             4.2                  dBm
Receiver reflectance (max)                                                            -26                                           -26                      dB
Receiver sensitivity (OMAouter), each lane (max)
  for TECQ < 1.4 dB                                                                          -2.9                                                -3.5                  dBm
  for 1.4 dB ≤ TECQ ≤ SECQ                                                               -4.3 + TECQ                                        -4.9 + TECQ               dBm
Stressed receiver sensitivity (OMAouter), each lane (max)                         -0.9a                 TBDb                      -1.5a                 TBDb         dBm
Conditions of stressed receiver sensitivity test:
 SECQ                                                                         3.4a                 TBDb                     3.4a                 TBDb           dB
  OMAouter of each aggressor lanec                                                       4.2                                             4.2                  dBm




  a Measured with FFETBD reference equalizer with SER = 4.8e-4
  b Measured with FFETBD reference equalizer with SER = 9.6e-3
  C No aggressors needed for 200GBASE-DR1 or 200GBASE-FR1


                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                 12

## Page 13

Proposed Link Budget


                                                                  200GBASE-DR1                            200GBASE-FR1
                                                                  400GBASE-DR2                           400GBASE-DR2-2
                                                                  800GBASE-DR4                           800GBASE-DR4-2
                          Description                                                                                                                         Unit
                                                                       1.6TBASE-DR8                             1.6TBASE-DR8-2
                                                          Mode_FECo           Mode_FECi           Mode_FECo           Mode_FECi
Power budget (for max TDECQ)                                              6.5                TBD                     7.8                TBD            dB
Operating distance                                                          500                                     2000              m
Channel insertion loss                                                         3                                       4                      dB
Maximum discrete reflectance                                                        -35                                           -35                      dB
Allocation for penalties (for max TDECQ)                                     3.5                TBD                     3.8                TBD            dB
Additional insertion loss allowed                                                0                                       0                      dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 13

## Page 14

Separate Optical Specifications
Separate PMDs





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 14

## Page 15

Separate Optical Specifications

• Distinct PMD/PHY specifications for Mode_FECo and Mode_FECi
    • Each with unique transmitter, receiver, and link specifications

• No IEEE requirement for interoperability between the two
    • Ie, Mode_FECi receiver does not have to interoperate with Mode_FECo
      transmitters.
    • Informative interoperability specs may still be advantageous

• Note: This isn't a nomenclature presentation. As such "mode"
  designations are presently being used in the case of separate
 PMD/PHYs to avoid confusion.


                                                    IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   15
                                                                   Ethernet Task Force

## Page 16

Proposed Transmitter Specifications
                                                                     200GBASE-DR1                              200GBASE-FR1
                                                                     400GBASE-DR2                             400GBASE-DR2-2
                                                                     800GBASE-DR4                             800GBASE-DR4-2
                             Description                                                                                                                                Unit
                                                                          1.6TBASE-DR8                               1.6TBASE-DR8-2
                                                          Mode_FECo           Mode_FECi           Mode_FECo            Mode_FECi
 Signaling rate, each lane (range)                                      106.25 ± 50 ppm      113.4375 ± 50 ppm       106.25 ± 50 ppm        113.4375 ± 50 ppm      GBd
 Modulation Format                                         PAM4             PAM4              PAM4              PAM4
 Lane wavelengths (range)                                            1304.5 to 1317.5       1304.5 to 1317.5        1304.5 to 1317.5         1304.5 to 1317.5      nm
 Side-mode suppression ratio (SMSR), (min)                                30                  30                   30                    30             dB
 Average launch power, each lane (max)                                    4                   4                    4                     4           dBm
 Average launch power, each lane (min)                                             -2.8                      -2.8                       -2.1                        -2.1          dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(max)                  4.2                     4.2                      4.2                        4.2          dBm

 Outer Optical Modulation Amplitude (OMAouter), each lane(min)

  for TDECQ < 1.4 dB                                                            0.2                     0.2                      0.9                        0.9          dBm
  for 1.4 dB ≤ TDECQ ≤ TDECQ (max)                                           -1.2 + TDECQ             -1.2 + TDECQ              -0.5 + TDECQ               -0.5 + TDECQ       dBm
 Transmitter and dispersion eye closure (TDECQ), each lane (max)                  3.4a                 TBDb                       3.4a                   TBDb            dB
 TECQ (max)                                                                        3.4a                 TBDb                       3.4a                   TBDb            dB
 |TDECQ - TECQ| (max)                                                             2.5a                 TBDb                       2.5a                   TBDb            dB
 Average launch power of OFF transmitter, each lane (max)                       -15                    -15                     -15                      -15          dBm
 Extinction ratio, each lane, (min)                                                 3.5                     3.5                      3.5                        3.5             dB
 Transmitter transition time (max)                                        8                   8                    8                     8                ps
 Transmitter over/under-shoot (max)                                     22                  22                   22                    22          %
 RINxOMA (max)                                                           -139                  -139                   -139                    -139            dB/Hz
 Optical return loss tolerance (max)                                     21.4 (15.5 for DR1)      21.4 (15.5 for DR1)       21.4 (17.1 for FR1)        21.4 (17.1 for FR1)       dB
 Transmitter reflectance (max)                                                 -26                    -26                     -26                      -26             dB


   a Measured with FFETBD reference equalizer with SER = 4.8e-4
  b Measured with FFETBD reference equalizer with SER = 9.6e-3


                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 16

## Page 17

Proposed Receiver Specifications

                                                                  200GBASE-DR1                            200GBASE-FR1
                                                                  400GBASE-DR2                           400GBASE-DR2-2
                                                                  800GBASE-DR4                           800GBASE-DR4-2
                          Description                                                                                                                         Unit
                                                                       1.6TBASE-DR8                             1.6TBASE-DR8-2
                                                          Mode_FECo           Mode_FECi           Mode_FECo           Mode_FECi
Signaling rate, each lane (range)                                   106.25 ± 50 ppm      113.4375 ± 50 ppm      106.25 ± 50 ppm      113.4375 ± 50 ppm     GBd
Modulation Format                                       PAM4            PAM4             PAM4            PAM4
Lane wavelengths (range)                                         1304.5 to 1317.5       1304.5 to 1317.5       1304.5 to 1317.5       1304.5 to 1317.5     nm
Damage threshold, each lane                                         5                   5                   5                   5          dBm
Average receive power, each lane (max)                                4                   4                   4                   4          dBm
Average receive power, each lane (min)                                        -5.8                      -5.8                      -6.1                      -6.1          dBm
Receive power, each lane (OMAouter) (max)                                   4.2                     4.2                     4.2                     4.2          dBm
Receiver reflectance (max)                                                 -26                    -26                    -26                    -26            dB
Receiver sensitivity (OMAouter), each lane (max)
  for TECQ < 1.4 dB                                                             -2.9                      -2.9                      -3.5                      -3.5          dBm
  for 1.4 dB ≤ TECQ ≤ SECQ                                                  -4.3 + TECQ              -4.3 + TECQ              -4.9 + TECQ              -4.9 + TECQ       dBm
Stressed receiver sensitivity (OMAouter), each lane (max)                         -0.9a                 TBDb                      -1.5a                 TBDb         dBm
Conditions of stressed receiver sensitivity test:
 SECQ                                                                         3.4a                 TBDb                     3.4a                 TBDb           dB
  OMAouter of each aggressor lanec                                           4.2                     4.2                     4.2                     4.2          dBm



  a Measured with FFETBD reference equalizer with SER = 4.8e-4
  b Measured with FFETBD reference equalizer with SER = 9.6e-3
  C No aggressors needed for 200GBASE-DR1 or 200GBASE-FR1



                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                 17

## Page 18

Proposed Link Budget


                                                                  200GBASE-DR1                            200GBASE-FR1
                                                                  400GBASE-DR2                           400GBASE-DR2-2
                                                                  800GBASE-DR4                           800GBASE-DR4-2
                          Description                                                                                                                         Unit
                                                                       1.6TBASE-DR8                             1.6TBASE-DR8-2
                                                          Mode_FECo           Mode_FECi           Mode_FECo           Mode_FECi
Power budget (for max TDECQ)                                              6.5                TBD                     7.8                TBD            dB
Operating distance                                                500                 500                 2000                2000        m
Channel insertion loss                                               3                   3                   4                   4             dB
Maximum discrete reflectance                                             -35                    -35                    -35                    -35            dB
Allocation for penalties (for max TDECQ)                                     3.5                TBD                     3.8                TBD            dB
Additional insertion loss allowed                                      0                   0                   0                   0             dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 18

## Page 19

Summary

• Baseline proposals for all 200G/L single wavelength objectives at
 500m and 2km have been proposed.

• Proposals contain requirements for operation with and without an
  inner FEC





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 19

## Page 20

Thank You





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 20

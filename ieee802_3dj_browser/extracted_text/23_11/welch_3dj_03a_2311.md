# Potential optical baselines for new proposed objectives

## Page 1

Potential optical baselines
for new proposed objectives

                        Brian Welch (Cisco)

                          Piers Dawe (Nvidia)
                   John Johnson (Broadcom)





                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  1

## Page 2

Supporters

• Mark Gustlin (Cisco)
• Jim Theodoras (HG Genuine)
• Vishnu Balan (Nvidia)
• Zvi Rechtman (Nvidia)
• Craig Thompson (Nvidia)
• Sridhar Ramesh (Maxlinear)





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  2

## Page 3

Overview

• Presentation is an extension of welch_3dj_02_2311, with baseline changes for
 new proposed objectives:
• Define a physical layer specification that supports 200 Gb/s operation:
     • over 1 pair of SMF with lengths up to at least 250 m
• Define a physical layer specification that supports 400 Gb/s operation:
     • over 2 pairs of SMF with lengths up to at least 250 m
• Define a physical layer specification that supports 800 Gb/s operation:
     • over 4 pairs of SMF with lengths up to at least 250 m
• Define a physical layer specification that supports 800 Gb/s operation:
     • over 4 wavelengths over a single SMF in each direction with lengths up to at least 250 m
• Define a physical layer specification that supports 1.6 Tb/s operation:
     • over 8 pairs of SMF with lengths up to at least 250 m



                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

Changes vs. Welch_3dj_02_2311

• Changes to fiber plants to reflect
 reduced fiber reach.

• Dual link fiber plants still assumed.
    • Different connector loss budgets for
     duplex/breakout cases than parallel/non-
     breakout cases.





                                                        from kolesar_3bs_01_0514.pdf



                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

Location in Ethernet Stack: FECo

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


                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  5

## Page 6

BER Requirements

• FECo : The BER of the PMD link shall be less than 2.4 x 10-4 provided that the error
  statistics are sufficiently random that this results in a frame loss ratio of less than 1.7
  x 10-12 for 64-octet frames with minimum interpacket gap when processed with an
  800GBASE-R/1.6TBASE-R PCS.





                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  6

## Page 7

Changes to TDECQ/TECQ/SECQ Reference
Receiver – Tap Restrictions


                                                                         Symbol                                Value                          Units

Feedforward equalizer (FFE) length                                                 Nb                                 11                             UI

Maximum FFE pre-cursors                                                                                           3                             UI

Maximum FFE post-cursors                                                                                          9                             UI

Normalized FFE coefficient maximum limit                                                 bbmax(n)
      n = -3                                                                                                     TBD†
      n = -2                                                                                            TBD
      n = -1                                                                                            TBD
      n = 0                                                                                            TBD                                          -
      n = 1                                                                                            TBD
      n = 2                                                                                            TBD
      n ≥ 3                                                                                                      TBD†

Normalized FFE coefficient minimum limit                                                   bbmin(n)
      n = -3                                                                                                     TBD†
      n = -2                                                                                            TBD
      n = -1                                                                                            TBD
      n = 0                                                                                            TBD                                          -
      n = 1                                                                                            TBD
      n = 2                                                                                            TBD
      n ≥ 3                                                                                                      TBD†

Sum of all tap weights                                                                   bbsum                                1

                                                                                                  † Coefficients beyond +/- 3 expected to be small
                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    7
                                                                   Ethernet Task Force

## Page 8

Proposed Transmitter Specifications


                                                                               800GBASE-DR4-FECo      200GBASE-DR1-FECo
                                                                                                                               800GBASE-FR4-FECo
                                       Description                                      1.6TBASE-DR8-FECo      400GBASE-DR2-FECo                                Unit

 Signaling rate, each lane (range)                                                           106.25 ± 50 ppm          106.25 ± 50 ppm          106.25 ± 50 ppm      GBd
 Modulation Format                                                         PAM4               PAM4              PAM4
                                                                                                                                   1264.5 to 1277.5
                                                                                                                                   1284.5 to 1297.5
 Lane wavelengths (range)                                                                 1304.5 to 1317.5          1304.5 to 1317.5                        nm
                                                                                                                                   1304.5 to 1317.5
                                                                                                                                   1324.5 to 1337.5
 Side-mode suppression ratio (SMSR), (min)                                                   30                     30                    30             dB
 Average launch power, each lane (max)                                                       4                      4                        4.9          dBm
 Average launch power, each lane (min)                                                                      -2.8                          -2.1                        -1.8          dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                         4.2                         4.2                       4.8          dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(min)
  for MAX(TECQ,TDECQ) < 0.9 dB                                                                            -0.3                        0.4                       0.8          dBm
  for 0.9 dB ≤ MAX(TECQ,TDECQ) ≤ 3.4 dB                                                        -1.2 + MAX(TECQ,TDECQ)   -0.5 + MAX(TECQ,TDECQ)   -0.1+MAX(TECQ,TDECQ)   dBm
 Transmitter and dispersion eye closure (TDECQ), each lane (max)                                           3.4a                         3.4a                         3.6a             dB
 TECQ (max)                                                                                                 3.4a                         3.4a                         3.6a             dB
 |TDECQ - TECQ| (max)                                                                                      2.5a                         2.5a                         2.5a             dB
 Average launch power of OFF transmitter, each lane (max)                                             -15                       -15                       -15          dBm
 Extinction ratio, each lane, (min)                                                                        3.5                         3.5                         3.5             dB
 Transmitter transition time (max)                                                            8                      8                      8                ps
 Transmitter over/under-shoot (max)                                                        22                     22                     22          %
 RINxOMA (max)                                                                                -139                     -139                     -139            dB/Hz
 Optical return loss tolerance (max)                                                           21.4 (15.5 for DR1)         21.4 (17.1 for FR1)                17.1            dB
 Transmitter reflectance (max)                                                                       -26                       -26                       -26             dB

   a Measured with FFE11 reference equalizer with SER = 4.8e-4


                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  8

## Page 9

Proposed Receiver Specifications


                                                                          800GBASE-DR4-FECo       200GBASE-DR1-FECo
                                                                                                                              800GBASE-FR4-FECo
                                  Description                                    1.6TBASE-DR8-FECo        400GBASE-DR2-FECo                                  Unit


Signaling rate, each lane (range)                                                   106.25 ± 50 ppm           106.25 ± 50 ppm           106.25 ± 50 ppm       GBd
Modulation Format                                                   PAM4               PAM4               PAM4
                                                                                                                                  1264.5 to 1277.5
                                                                                                                                  1284.5 to 1297.5
Lane wavelengths (range)                                                         1304.5 to 1317.5           1304.5 to 1317.5                        nm
                                                                                                                                  1304.5 to 1317.5
                                                                                                                                  1324.5 to 1337.5
Damage threshold, each lane                                                        5                      5                          5.9           dBm
Average receive power, each lane (max)                                               4                      4                          4.9           dBm
Average receive power, each lane (min)                                                           -5.8                          -6.1                          -5.6          dBm
Receive power, each lane (OMAouter) (max)                                                     4.2                         4.2                         4.8           dBm
Receiver reflectance (max)                                                                  -26                        -26                        -26             dB
Receiver sensitivity (OMAouter), each lane (max)
  for TECQ < 0.9 dB                                                                                -3.4                          -4.0                          -3.7          dBm
  for 0.9 dB ≤ TECQ ≤ SECQ                                                                     -4.3 + TECQ                  -4.9 + TECQ                  -4.6 + TECQ        dBm

Stressed receiver sensitivity (OMAouter), each lane (max)                                           -0.9                          -1.5                          -1.0          dBm
Conditions of stressed receiver sensitivity test:
 SECQ                                                                                                        3.4a,b                            3.4a,b                         3.6a             dB
  OMAouter of each aggressor lanec                                                             2.9                         1.5                         1.9           dBm

  a Measured with FFE11 reference equalizer with SER = 4.8e-4
  b No aggressors needed for 200GBASE-DR1-FECo or 200GBASE-FR1-FECo




                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                  9

## Page 10

Proposed Link Budget



                                                                          800GBASE-DR4-FECo        200GBASE-DR1-FECo
                                                                                                                              800GBASE-FR4-FECo
                                  Description                                    1.6TBASE-DR8-FECo        400GBASE-DR2-FECo                                   Unit


Power budget (for max TDECQ)                                                               6.5                          7.8                          8.1              dB
Operating distance                                                              250                     250                     250         m
Channel insertion loss                                                                        2.9                          3.8                          3.8              dB
Maximum discrete reflectance                                                             -35                         -35                         -35              dB
Allocation for penalties (for max TDECQ)                                                      3.5                          3.8                          4.1              dB
Additional insertion loss allowed                                                              0.1                          0.2                          0.2              dB


 •  Revised channel insertion loss budgets derived from kolesar_3bs_01_0514.pdf
 •  Breakout (200G, 400G) and Duplex (FR4) solutions have higher connector loss budgets to accommodate
    aggregating to higher density fiber bundles: Up to 8 total connectors
 •  Non-breakout parallel (800G, 1.6T) do not aggregate to higher density fiber bundles: Up to 4 total
    connectors





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

Summary

• Baseline proposals for the proposed new objectives have been
 proposed.





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 11

## Page 12

Thank You





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 12

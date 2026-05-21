# Baseline proposals for 200G/L PMD 500m and 2km objectives

## Page 1

Baseline proposals for 200G/L PMD
   500 m and 2 km objectives

                                 Brian Welch (Cisco)
                           Jonathan Ingham (Huawei)
                                     Eric Bernier (Huawei)
                                    Piers Dawe (Nvidia)
                           John Johnson (Broadcom)





                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  1

## Page 2

Contributors and Supporters

• Greg D Le Cheminant (Keysight)
• Mark Gustlin (Cisco)
• Jim Theodoras (HG Genuine)
• Vishnu Balan (Nvidia)
• Zvi Rechtman (Nvidia)
• Craig Thompson (Nvidia)
• Sridhar Ramesh (Maxlinear)





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  2

## Page 3

FEC Definitions

• FECo: Optical link runs with RS(544,514) FEC protection.

• FECi: Optical link runs with RS(544,514) FEC protection operating as
 an outer code, supplemented by Hamming(128,120) FEC protection
 operating as an inner code.





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

Overview


Revisions relative to Welch_3dj_03_2309 & Welch_3dj_04_2309:
• Integrates single wavelength and multi wavelength proposals (up to 2km) into
 a single presentation.

• Updates to Reference EQ depth: Revised to FFE15
     • Previously indicated as TBD

• Updates BER for FECi to 2e-3
     • Updates SER for FECi to 4e-3

• Updates to OMA Min to vary according to Max(TECQ,TDECQ)
     • Previously varied only according to TDECQ



                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

106GBD-PAM4 Measurements
                                                                                                                  Curve selection taken from
                                                                                                                  lecheminant_3dj_01b_2309.pdf
  TDECQ vs. SER (Different Transmitters)

                                                           11 tap FFE

                                                                                                                                                                                                                                   7.0



                                                                                                                                                                                                                                   6.0



                                              4.8                                                                                                                                                                                                                                   5.0


 (dB)                                                                             3.5                                                                                                                                                4.0


                                                                                                                   2.9  TDECQ                                                                                                                                                                                                                               3.0

                                                                                                                                                     2.3

                                                                                                                                                                                        1.9                                                                                                                                                                                                     1.8                                                                                                                                                                                                                                   2.0



                                                                                                                                                                                                                                   1.0
                                              1.1
                                                                                0.9                                                                                                                   0.8
                                                                                                                                                     0.6
                                                                                                                                                                                       0.5
                                                                                                                                                                                                     0.3                            0.0
2.00E-04                                                                                                   2.00E-03                                                                                                   2.00E-02

                                                                                         SER


                                                                  EZ low flat        EZ low steep       N98 mid flat        PZ mid steep         I2SR high


                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  5

## Page 6

106GBD-PAM4 Measurements

  TDECQ vs. FFE (Different SER)

                                I2SR high                                                     N98 mid flat

   7.0                                                                                                                           7.0
                     6.5


   6.0                                                                                                                           6.0


                                                5.1
                                                              4.8   5.0                                                                     4.7                                                   5.0
                                                                                          4.4

                     3.9                                                                               4.0
   4.0                                                                                                                           4.0                                                3.6                                                                                                3.6(dB)                                                           3.5           3.5                                                                         (dB)                                                                                                                                                                              3.4          3.4          3.4          3.4                                                                                          3.3                                                                                                                                      3.3
                                                                                                       3.1
                     3.0                                                2.9           2.9           2.9TDECQ 3.0                                                                                   2.7                                                                 TDECQ 3.0          2.9                                                                                                       2.5                                                                                                                            2.9
                     2.4                        2.3           2.3           2.4                                                                                          2.2                                                                                                       2.1                                     2.5                                                                                    2.5
                                                                                                                                               2.2                                                                                    2.2
   2.0           1.9                                                                                                              2.0                                                                                                                                               1.9
                 1.7                                                                                       1.7
                                                                                                                                                                                                                                   1.9                                                                                                           1.6                                     1.8

   1.0                                                                                                                           1.0



   0.0                                                                                                                           0.0
       3          5          7          9          11         13         15         17         19            3          5          7          9          11         13         15         17         19

                                               FFE Depth                                                                                             FFE Depth


              4.80E-04        9.60E-04        1.92E-03        3.80E-03        7.70E-03        1.00E-02                            4.80E-04        9.60E-04        1.92E-03        3.80E-03        7.70E-03        1.00E-02



                                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  6

## Page 7

Changes to TDECQ/TECQ/SECQ Reference
Receiver - Trends
• Higher TDECQ transmitters see improvements due to increasing SER
 or increasing FFE depth, however the combined effect of both is
 minimal.
    • Ie, TDECQ for high SER relatively flat even with increased FFE depth

• Lower TDECQ transmitters see improvements due to increasing of
 SER, however increasing of FFE depth seems to have minimal effect.
• Reference FFE depth of 15 taps seems to be a good depth
    • Provides greater absolute depth than FFE5 does for 100G/L
    • Early test results for 800G-LR4 transmitter with FFE15 reference show TDECQ
     values < 1 dB (liu_3dj_optx_01a_231019.pdf)




                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  7

## Page 8

Changes to TDECQ/TECQ/SECQ Reference
Receiver – Tap Restrictions


                                                                         Symbol                                Value                          Units

Feedforward equalizer (FFE) length                                                 Nb                                 15                             UI

Maximum FFE pre-cursors                                                                                           3                             UI

Maximum FFE post-cursors                                                                                         13                             UI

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

                                                                                            † Coefficients at +/- 3 and beyond expected to be small

                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   8

## Page 9

Changes to BER for FECi

• BER of 4.8e-3 represents the best-case SD-FEC performance for the
 adopted Hamming(128,120) code with 12-way convolutional
  interleaving.
    • This would correlate to a target SER of 9.6e-3

• Actual implementation may have a lower level of performance (and
 can afford to for 500m and 2km links).

• Proposal is to use a BER of 2e-3 for 500m and 2km objectives, with a
  corollary target SER of 4e-3 for TDECQ/TECQ/SECQ measurements.




                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     9

## Page 10

Changes to OMA Min

• In 802.3bs original effective lower limit for 400GBASE-DR4 TDECQ was 0.9 dB.
• This was later revised up to 1.4 dB during comment resolution.
     • P802d3bs_D3p3_comments_final_Cl.pdf (Page 18)
• This was predicated by the change in reference EQ type from T/2 to T-spaced, and
  the scaling of the reference filter bandwidth from 75% baud rate to 50% baud
  rate (king_3cd_01a_0717.pdf).
     •  It was expected that a reference transmitter would be no better than 1.4 dB
• With the introduction of overshoot/undershoot limits and TECQ (to prevent over-
  emphasis in non-dispersive links) and in light of the TDECQ vs. Sensitivity results
  shared in lecheminant_3dj_01b_2309.pdf, the suggestion for 200G/L standards is
  to revise back to 0.9 dB.
• Applies to FECo and FECi.




                                         IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                   10

## Page 11

Separate Optical Specifications

• Distinct PMD/PHY specifications being presented for FECo and FECi
    • Each with unique transmitter, receiver, and link specifications

• No IEEE requirement for interoperability between the two
    • Ie, FECi receiver does not have to interoperate with FECo transmitters.
    • Informative interoperability methods may still be advantageous





                                           IEEE P802.3dj 200Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 11

## Page 12

Temporary Nomenclature

• Appending suffix FECo or FECi to existing nomenclature.

• Example: 800GBASE-DR4 becomes 800GBASE-DR4-FECo and
 800GBASE-DR4-FECi.

• Expectation is that final nomenclature may vary.





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 12

## Page 13

Optical Specifications for FECo
Single PMD





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 13

## Page 14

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


                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 14

## Page 15

BER Requirements

• FECo : The BER of the PMD link shall be less than 2.4 x 10-4 provided that the error
  statistics are sufficiently random that this results in a frame loss ratio of less than 1.7
  x 10-12 for 64-octet frames with minimum interpacket gap when processed with an
  800GBASE-R/1.6TBASE-R PCS.


• Question: While FLR has been the norm for 802.3, end users tend to look at FEC bin
  distributions/probabilities instead of FLR (expecting lower error counts at higher bin
  counts), do we need to replace or augment the FLR spec?





                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 15

## Page 16

Proposed Transmitter Specifications
                                                                               200GBASE-DR1-FECo      200GBASE-FR1-FECo
                                                                               400GBASE-DR2-FECo     400GBASE-DR2-2-FECo
                                                                                                                               800GBASE-FR4-FECo
                                       Description                                    800GBASE-DR4-FECo     800GBASE-DR4-2-FECo                                Unit
                                                                                   1.6TBASE-DR8-FECo      1.6TBASE-DR8-2-FECo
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

   a Measured with FFE15 reference equalizer with SER = 4.8e-4


                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 16

## Page 17

Proposed Receiver Specifications

                                                                          200GBASE-DR1-FECo        200GBASE-FR1-FECo
                                                                          400GBASE-DR2-FECo       400GBASE-DR2-2-FECo
                                                                                                                              800GBASE-FR4-FECo
                                  Description                                  800GBASE-DR4-FECo       800GBASE-DR4-2-FECo                                 Unit
                                                                              1.6TBASE-DR8-FECo        1.6TBASE-DR8-2-FECo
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
Stressed receiver sensitivity (OMAouter), each lane (max)                                            -0.9a                          -1.5a                          -1.0          dBm
Conditions of stressed receiver sensitivity test:
 SECQ                                                                                                        3.4a,b                            3.4a,b                         3.6a             dB
  OMAouter of each aggressor lanec                                                             2.9                         1.5                         1.9           dBm

  a Measured with FFE15 reference equalizer with SER = 4.8e-4
  b No aggressors needed for 200GBASE-DR1-FECo or 200GBASE-FR1-FECo




                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                 17

## Page 18

Proposed Link Budget


                                                                          200GBASE-DR1-FECo        200GBASE-FR1-FECo
                                                                          400GBASE-DR2-FECo       400GBASE-DR2-2-FECo
                                                                                                                              800GBASE-FR4-FECo
                                  Description                                  800GBASE-DR4-FECo       800GBASE-DR4-2-FECo                                  Unit
                                                                              1.6TBASE-DR8-FECo        1.6TBASE-DR8-2-FECo
Power budget (for max TDECQ)                                                               6.5                          7.8                          8.1              dB
Operating distance                                                              500                    2000                    2000         m
Channel insertion loss                                                             3                       4                       4              dB
Maximum discrete reflectance                                                             -35                         -35                         -35              dB
Allocation for penalties (for max TDECQ)                                                      3.5                          3.8                          4.1              dB
Additional insertion loss allowed                                                    0                       0                       0              dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 18

## Page 19

Optical Specifications for FECi
Single PMD





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 19

## Page 20

Location in Ethernet Stack: FECi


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
                                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 20

## Page 21

BER Requirements

• FECi : The BER of the PMD link shall be less than 2 x 10-3 provided that the error
  statistics are sufficiently random that this results in a frame loss ratio of less than 1.7
  x 10-12 for 64-octet frames with minimum interpacket gap when processed with an
  800GBASE-R/1.6TBASE-R PCS and inner code FEC sublayer.


• Question: Can/should pre-FECi BER be specified at all?
     • No universal value: depends on SD-FEC implementation
     • Likely not measurable in optical modules
     • Target SER value required (for TDECQ/TECQ/SECQ) even if pre-FECi BER not specified.





                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 21

## Page 22

Proposed Transmitter Specifications

                                                                                    200GBASE-DR1-FECi      200GBASE-FR1-FECi
                                                                                    400GBASE-DR2-FECi     400GBASE-DR2-2-FECi
                                                                                                                                     800GBASE-FR4-FECi
                                         Description                                      800GBASE-DR4-FECi     800GBASE-DR4-2-FECi                               Unit
                                                                                        1.6TBASE-DR8-FECi       1.6TBASE-DR8-2-FECi
 Signaling rate, each lane (range)                                                           113.4375 ± 50 ppm       113.4375 ± 50 ppm       113.4375 ± 50 ppm     GBd
 Modulation Format                                                           PAM4               PAM4              PAM4
                                                                                                                                    1264.5 to 1277.5
                                                                                                                                    1284.5 to 1297.5
 Lane wavelengths (range)                                                                   1304.5 to 1317.5          1304.5 to 1317.5                       nm
                                                                                                                                    1304.5 to 1317.5
                                                                                                                                    1324.5 to 1337.5
 Side-mode suppression ratio (SMSR), (min)                                                     30                    30                   30            dB
 Average launch power, each lane (max)                                                         4                     4                        4.9          dBm
 Average launch power, each lane (min)                                                                        -2.8                         -2.1                        -1.8          dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                            4.2                        4.2                       4.8          dBm

 Outer Optical Modulation Amplitude (OMAouter), each lane(min)

  for MAX(TECQ,TDECQ) < 0.9 dB                                                                              -0.3                       0.4                       0.8          dBm
  for 0.9 dB ≤ MAX(TECQ,TDECQ) ≤ TBD dB                                                         -1.2 + MAX(TECQ,TDECQ)   -0.5 + MAX(TECQ,TDECQ)  -0.1 + MAX(TECQ,TDECQ)  dBm
 Transmitter and dispersion eye closure (TDECQ), each lane (max)                                    TBDa                   TBDa                   TBDa            dB
 TECQ (max)                                                                                TBDa                   TBDa                   TBDa            dB
 |TDECQ - TECQ| (max)                                                                TBD                  TBD                  TBD            dB
 Average launch power of OFF transmitter, each lane (max)                                               -15                       -15                       -15          dBm
 Extinction ratio, each lane, (min)                                                                          3.5                        3.5                        3.5            dB
 Transmitter transition time (max)                                                              8                     8                     8               ps
 Transmitter over/under-shoot (max)                                                          22                    22                    22          %
 RINxOMA (max)                                                                                  -139                     -139                     -139           dB/Hz
 Optical return loss tolerance (max)                                                             21.4 (15.5 for DR1)         21.4 (17.1 for FR1)               17.1            dB
 Transmitter reflectance (max)                                                                         -26                       -26                       -26            dB

a Measured with FFE15 reference equalizer with SER = 4e-3

                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 22

## Page 23

Proposed Receiver Specifications

                                                                                  200GBASE-DR1-FECi      200GBASE-FR1-FECi
                                                                                  400GBASE-DR2-FECi     400GBASE-DR2-2-FECi
                                                                                                                             800GBASE-FR4-FECi
                                     Description                                     800GBASE-DR4-FECi     800GBASE-DR4-2-FECi                              Unit
                                                                                      1.6TBASE-DR8-FECi      1.6TBASE-DR8-2-FECi
Signaling rate, each lane (range)                                                     113.4375 ± 50 ppm      113.4375 ± 50 ppm      113.4375 ± 50 ppm      GBd
Modulation Format                                                      PAM4              PAM4              PAM4
                                                                                                                                  1264.5 to 1277.5
                                                                                                                                  1284.5 to 1297.5
Lane wavelengths (range)                                                             1304.5 to 1317.5        1304.5 to 1317.5                      nm
                                                                                                                                  1304.5 to 1317.5
                                                                                                                                  1324.5 to 1337.5
Damage threshold, each lane                                                            5                    5                        5.9          dBm
Average receive power, each lane (max)                                                   4                    4                        4.9          dBm
Average receive power, each lane (min)                                                                 -5.8                        -6.1                        -5.6          dBm
Receive power, each lane (OMAouter) (max)                                                          4.2                       4.2                       4.8          dBm
Receiver reflectance (max)                                                                      -26                      -26                      -26            dB
Receiver sensitivity (OMAouter), each lane (max)
  for TECQ < 0.9 dB                                                                                      -3.4                        -4.0                        -3.7          dBm
  for 0.9 dB ≤ TECQ ≤ SECQ                                                                          -4.3 + TECQ                -4.9 + TECQ                -4.6 + TECQ       dBm

Stressed receiver sensitivity (OMAouter), each lane (max)                                  TBD                 TBD                 TBD          dBm

Conditions of stressed receiver sensitivity test:

 SECQ                                                                                            TBDa,b                    TBDa,b                 TBDa            dB
  OMAouter of each aggressor lanec                                                  TBD                 TBD                 TBD          dBm


  a Measured with FFE15 reference equalizer with SER = 4e-3
  b No aggressors needed for 200GBASE-DR1-FECi or 200GBASE-FR1-FECi

                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                 23

## Page 24

Proposed Link Budget

                                                                                200GBASE-DR1-FECi        200GBASE-FR1-FECi
                                                                                400GBASE-DR2-FECi       400GBASE-DR2-2-FECi      800GBASE-FR4-FECi
                                    Description                                     800GBASE-DR4-FECi       800GBASE-DR4-2-FECi                                Unit
                                                                                    1.6TBASE-DR8-FECi        1.6TBASE-DR8-2-FECi
Power budget (for max TDECQ)                                                   TBD                  TBD                  TBD             dB
Operating distance                                                                 500                   2000                   2000        m
Channel insertion loss                                                                3                      4                      4              dB
Maximum discrete reflectance                                                                -35                       -35                       -35             dB
Allocation for penalties (for max TDECQ)                                            TBD                  TBD                  TBD             dB
Additional insertion loss allowed                                                       0                      0                      0              dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 24

## Page 25

Summary

• Baseline proposals for all 200G/L objectives at 500m and 2km have
 been proposed.

• Proposals contain requirements for operation with and without an
  inner FEC





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 25

## Page 26

Open Questions – Call for Data

• TDECQ max values for FECi left open pending full link stress testing
  (ie, max TDECQ for functional link). Do we know when such data
 might become available?

• How much margin is needed (above BER) for clock recovery/lock for
 FECi?
    • IE, If data recovery occurs at BER 2e-3 at what level must clock recovery occur
     (and does that require any additional specifications)?





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 26

## Page 27

Thank You





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 27

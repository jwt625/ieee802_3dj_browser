# Baseline Proposals for 800GBASE-FR4

## Page 1

Baseline proposals for 800GBASE-FR4

                           Brian Welch (Cisco)





                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  1

## Page 2

Supporters

• Upen Reddy Kareti (Cisco)
• Jeff Maki (Juniper Networks)
• Mark Kimber (Semtech)
• Sridhar Ramesh (Maxlinear)
• Rangchen Yu (SiFotonics)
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


Revisions relative to welch_3dj_02_2307 and welch_3dj_03_2307:
• Consolidation of proposals for different FEC modes into a common
  presentation.

• Updates to nomenclature around FEC operation modes: Next Slide

• Updates to BER for inner FEC: Revised to 4.8e-3
    • Previously tentatively indicated as 3e-3





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

BER Requirements

• Mode_FECo : The BER of the PMD link shall be less than 2.4 x 10-4 provided that the
  error statistics are sufficiently random that this results in a frame loss ratio of less
  than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap when processed
  with an 800GBASE-R/1.6TBASE-R PCS.


• Mode_FECi : The BER of the PMD link shall be less than 4.8 x 10-3 provided that the
  error statistics are sufficiently random that this results in a frame loss ratio of less
  than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap when processed
  with an 800GBASE-R/1.6TBASE-R PCS and inner code FEC sublayer.





                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  5

## Page 6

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


                                                IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  6

## Page 7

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

                                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  7

## Page 8

Common Optical Specification
Single PMD





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  8

## Page 9

Common Optical Specification

• Transmitter is allowed to comply to either Mode_FECo or Mode_FECi
 operating condition

• Receiver is required to comply to both Mode_FECo and Mode_FECi
 operation conditions





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  9

## Page 10

Proposed Transmitter Specifications
                                                                                                  800GBASE-FR4
                                          Description                                                                                                                Unit
                                                                                Mode_FECo                 Mode_FECi
 Signaling rate, each lane (range)                                                                 106.25 ± 50 ppm             113.4375 ± 50 ppm           GBd
 Modulation Format                                                                        PAM4
                                                                                                          1264.5 to 1277.5
                                                                                                          1284.5 to 1297.5
 Lane wavelengths (range)                                                                                               nm
                                                                                                          1304.5 to 1317.5
                                                                                                          1324.5 to 1337.5
 Side-mode suppression ratio (SMSR), (min)                                                                      30                                 dB
 Average launch power, each lane (max)                                                                                       4.9                           dBm
 Average launch power, each lane (min)                                                                                              -1.8                           dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                                                 4.8                           dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(min)
  for TDECQ < 1.4 dB                                                                                                        1.3                           dBm
  for 1.4 dB ≤ TDECQ ≤ TDECQ (max)                                                                           -0.1+TDECQ                        dBm
 Transmitter and dispersion eye closure (TDECQ), each lane (max)                                                     3.6a                         TBDb                   dB
 TECQ (max)                                                                                                           3.6a                         TBDb                   dB
 | TDECQ - TECQ| (max)                                                                                               2.5a                         TBDb                   dB
 Average launch power of OFF transmitter, each lane (max)                                                                      -15                           dBm
 Extinction ratio, each lane, (min)                                                                                                  3.5                                dB
 Transmitter transition time (max)                                                                                  8                                       ps
 Transmitter over/under-shoot (max)                                                                              22                         %
 RINxOMA (max)                                                                                                        -139                                 dB/Hz
 Optical return loss tolerance (max)                                                                                           17.1                                dB
 Transmitter reflectance (max)                                                                                                -26                                dB

   a Measured with FFETBD reference equalizer with SER = 4.8e-4
  b Measured with FFETBD reference equalizer with SER = 9.6e-3



                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

Proposed Receiver Specifications

                                                                                                 800GBASE-FR4
                                        Description                                                                                                          Unit
                                                                                Mode_FECo                Mode_FECi
Signaling rate, each lane (range)                                                                106.25 ± 50 ppm            113.4375 ± 50 ppm          GBd
Modulation Format                                                                       PAM4
                                                                                                          1264.5 to 1277.5
                                                                                                          1284.5 to 1297.5
Lane wavelengths (range)                                                                                          nm
                                                                                                          1304.5 to 1317.5
                                                                                                          1324.5 to 1337.5
Damage threshold, each lane                                                                                                5.9                         dBm
Average receive power, each lane (max)                                                                                     4.9                         dBm
Average receive power, each lane (min)                                                                                            -5.6                         dBm
Receive power, each lane (OMAouter) (max)                                                                                   4.8                         dBm
Receiver reflectance (max)                                                                                              -26                              dB
Receiver sensitivity (OMAouter), each lane (max)
  for TECQ < 1.4 dB                                                                                                                 -3.2                         dBm
  for 1.4 dB ≤ TECQ ≤ SECQ                                                                                                     -4.6 + TECQ                       dBm

Stressed receiver sensitivity (OMAouter), each lane (max)                                                           -1.1                     TBD              dBm
Conditions of stressed receiver sensitivity test:
 SECQ                                                                                                            3.6a                       TBDb                 dB

  OMAouter of each aggressor lane                                                                                            1.9                         dBm

a Measured with FFETBD with SER = 4.8e-4
b Measured with FFETBD with SER = 9.6e-3





                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                 11

## Page 12

Proposed Link Budget


                                                                                                   800GBASE-FR4
                                         Description                                                                                                          Unit
                                                                                 Mode_FECo                Mode_FECi
Power budget (for max TDECQ)                                                                   8                      TBD                  dB
Operating distance                                                                                        2000                    m
Channel insertion loss                                                                                       4                               dB
Maximum discrete reflectance                                                                                            -35                              dB
Allocation for penalties (for max TDECQ)                                                                       3.6                     TBD                  dB
Additional insertion loss allowed                                                                               0                               dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 12

## Page 13

Separate Optical Specifications
Separate PMDs





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 13

## Page 14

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
                                                                                                                                   14
                                                                   Ethernet Task Force

## Page 15

Proposed Transmitter Specifications
                                                                                                  800GBASE-FR4
                                          Description                                                                                                                 Unit
                                                                                Mode_FECo                 Mode_FECi
 Signaling rate, each lane (range)                                                                 106.25 ± 50 ppm             113.4375 ± 50 ppm           GBd
 Modulation Format                                                             PAM4                  PAM4
                                                                                            1264.5 to 1277.5               1264.5 to 1277.5
                                                                                            1284.5 to 1297.5               1284.5 to 1297.5
 Lane wavelengths (range)                                                                                               nm
                                                                                            1304.5 to 1317.5               1304.5 to 1317.5
                                                                                            1324.5 to 1337.5               1324.5 to 1337.5
 Side-mode suppression ratio (SMSR), (min)                                                         30                         30                   dB
 Average launch power, each lane (max)                                                                       4.9                              4.9                dBm
 Average launch power, each lane (min)                                                                             -1.8                               -1.8               dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(max)                                                 4.8                              4.8                dBm
 Outer Optical Modulation Amplitude (OMAouter), each lane(min)
  for TDECQ < 1.4 dB                                                                                        1.3                              1.3                dBm
  for 1.4 dB ≤ TDECQ ≤ TDECQ (max)                                                             -0.1+TDECQ                  -0.1+TDECQ             dBm
 Transmitter and dispersion eye closure (TDECQ), each lane (max)                                                     3.6a                         TBDb                  dB
 TECQ (max)                                                                                                           3.6a                         TBDb                  dB
 | TDECQ - TECQ| (max)                                                                                                2.5a                         TBDb                  dB
 Average launch power of OFF transmitter, each lane (max)                                                      -15                              -15                dBm
 Extinction ratio, each lane, (min)                                                                                 3.5                               3.5                   dB
 Transmitter transition time (max)                                                                    8                           8                       ps
 Transmitter over/under-shoot (max)                                                                 22                          22               %
 RINxOMA (max)                                                                                         -139                           -139                   dB/Hz
 Optical return loss tolerance (max)                                                                           17.1                            17.1                   dB
 Transmitter reflectance (max)                                                                                -26                              -26                   dB

   a Measured with FFETBD reference equalizer with SER = 4.8e-4
  b Measured with FFETBD reference equalizer with SER = 9.6e-3



                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 15

## Page 16

Proposed Receiver Specifications

                                                                                                 800GBASE-FR4
                                        Description                                                                                                          Unit
                                                                                Mode_FECo                Mode_FECi
Signaling rate, each lane (range)                                                                106.25 ± 50 ppm            113.4375 ± 50 ppm          GBd
Modulation Format                                                             PAM4                  PAM4
                                                                                            1264.5 to 1277.5              1264.5 to 1277.5
                                                                                            1284.5 to 1297.5              1284.5 to 1297.5
Lane wavelengths (range)                                                                                          nm
                                                                                            1304.5 to 1317.5              1304.5 to 1317.5
                                                                                            1324.5 to 1337.5              1324.5 to 1337.5
Damage threshold, each lane                                                                                5.9                             5.9              dBm
Average receive power, each lane (max)                                                                      4.9                             4.9              dBm
Average receive power, each lane (min)                                                                           -5.6                              -5.6              dBm
Receive power, each lane (OMAouter) (max)                                                                   4.8                             4.8              dBm
Receiver reflectance (max)                                                                                -26                           -26                 dB
Receiver sensitivity (OMAouter), each lane (max)
  for TECQ < 1.4 dB                                                                                                -3.2                              -3.2              dBm
  for 1.4 dB ≤ TECQ ≤ SECQ                                                                                    -4.6 + TECQ                      -4.6 + TECQ            dBm

Stressed receiver sensitivity (OMAouter), each lane (max)                                                           -1.1                     TBD              dBm
Conditions of stressed receiver sensitivity test:
 SECQ                                                                                                            3.6a                       TBDb                 dB

  OMAouter of each aggressor lane                                                                            1.9                             1.9              dBm

a Measured with FFETBD with SER = 4.8e-4
b Measured with FFETBD with SER = 9.6e-3





                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                 16

## Page 17

Proposed Link Budget


                                                                                                   800GBASE-FR4
                                         Description                                                                                                          Unit
                                                                                 Mode_FECo                Mode_FECi
Power budget (for max TDECQ)                                                                   8                      TBD                  dB
Operating distance                                                                           2000                      2000            m
Channel insertion loss                                                                          4                         4                   dB
Maximum discrete reflectance                                                                             -35                           -35                  dB
Allocation for penalties (for max TDECQ)                                                                       3.6                     TBD                  dB
Additional insertion loss allowed                                                                  0                         0                   dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 17

## Page 18

Summary

• Baseline proposals for 800GBASE-FR4 have been presented.

• Proposals contain requirements for operation with and without an
  inner FEC





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 18

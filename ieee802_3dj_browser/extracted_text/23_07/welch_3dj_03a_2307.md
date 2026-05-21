# 800GBASE-FR4 with Inner FEC bypass

## Page 1

800GBASE-FR4 with Inner FEC Bypass

                           Brian Welch (Cisco)





                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  1

## Page 2

Supporters

• Drew Guckenburger (Maxlinear)
• Ed Ulrichs (Intel)
• Sridhar Ramesh (Maxlinear)
• John Johnson (Broadcom)
• Mark Kimber (Semtech)
• Tom Palkert (Samtech/Macom)





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  2

## Page 3

Overview

• Expansion of work in welch_3dj_02_2307:
• Addition of Inner_FEC Bypass Mode





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

BER Requirements

This contribution does not recommend a specific option on the FEC architecture.
FEC options are under study and still require more information
 • Inner_FEC Bypassed: The BER of the PMD link shall be less than 2.4 x 10-4
  provided that the error statistics are sufficiently random that this results in a
  frame loss ratio of less than 1.7 x 10-12 for 64-octet frames with minimum
  interpacket gap when processed with an 800GBASE-R/1.6TBASE-R PCS.
 • Inner_FEC Enabled: The BER of the PMD link shall be less than 3 x 10-3 provided
  that the error statistics are sufficiently random that this results in a frame loss
  ratio of less than 1.7 x 10-12 for 64-octet frames with minimum interpacket gap
  when processed with an 800GBASE-R/1.6TBASE-R PCS and inner code FEC
  sublayer.
      • Note: Exact pre-FEC BER level for Option B is not finalized.





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

TDECQ/TECQ/SECQ Reference Receiver

• TDECQ reference filter expanded from FFE5 (1 main + 4 pre/post
  cursors) to FFETBD (1 main + TBD pre/post cursors)
    • Introduce tap weight limits → Mitigate concerns of extreme TX BW restriction
     that could have deleterious effects on receiver performance/design

                Tap Limits           Min       Max
              Main Cursor          TBD        TBD
                First Pre/Post Cursor       TBD        TBD
          Second Pre/Post Cursor      TBD        TBD
                       All Other           TBD        TBD
           Sum off all taps           1          1
• Note: TECQ/TDECQ/SECQ values and target SER revised to TBD,
 pending resolution of the questions raised in:
  https://www.ieee802.org/3/dj/public/adhoc/optics/0623_OPTX/leyba_3dj_optx_01_230629.pdf




                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  5

## Page 6

Location in Ethernet Stack: Inner FEC Bypassed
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

Location in Ethernet Stack: Inner FEC Enabled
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

Proposed Transmitter Specifications
                                                                                                  800GBASE-FR4
                                          Description                                                                                                                Unit
                                                                                                           RS(544,514) | +Hamming(128,120)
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
  b Measured with FFETBD reference equalizer with SER = TBD



                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  8

## Page 9

Proposed Receiver Specifications

                                                                                                 800GBASE-FR4
                                        Description                                                                                                          Unit
                                                                                                           RS(544,514) | +Hamming(128,120)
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
  b Measured with FFETBD with SER = TBD





                                           IEEEIEEE P802.3djP802.3dj 200200 Gb/s,Gb/s, 400400 Gb/s,Gb/s, 800800 Gb/s,Gb/s, andand 1.61.6 Tb/sTb/s EthernetEthernet TaskTask ForceForce                                  9

## Page 10

Proposed Link Budget


                                                                                                   800GBASE-FR4
                                         Description                                                                                                          Unit
                                                                                                            RS(544,514) | +Hamming(128,120)
Power budget (for max TDECQ)                                                                   8                      TBD                  dB
Operating distance                                                                                        2000                    m
Channel insertion loss                                                                                        4                               dB
Maximum discrete reflectance                                                                                            -35                              dB
Allocation for penalties (for max TDECQ)                                                                       3.6                     TBD                  dB
Additional insertion loss allowed                                                                               0                               dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

Summary

• A Baseline proposal for 800GBASE-FR4 with FEC bypass has been
 presented.
• Proposal contain requirements for operation with inner FEC bypassed
 or enabled.
• For inner FEC enabled operation parameters derived from a target
 SER (including TDECQ, TECQ, SECQ, and SRS) have been indicated as
 TBD





                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 11

# Practical C2M Loss Limit

## Page 1

Practical C2M Loss Limit




                  Ali Ghiasi
        Ghiasi Quantum/Marvell



      IEEE 802.3dJ Plenary Meeting
              Montreal


               July 15, 2024

## Page 2

Overview


COM settings and configurations
Highlights of Kareti and Weaver channels
COM results by adding PCB trace
Module plug losses
C2M limits
Summary.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            2

## Page 3

COM Key Settings


Analysis is preliminary based on recently released COM 4.6Beta4
   –  All results with MMSE local search taking ~5 min each by constraining CTLE and TX FFE tap ranges
Key COM parameters
   – TX FFE configuration: 2 pre taps with one post, for configuration investigated pre/post taps were all 0
   – ASIC 45 mm Package B (high loss)
   – CDR package 8 mm
COM equalizer as adopted in lusted_3dj_01a_2406 (items in blue below indicates parameters adopted by
   lusted contribution)
   – Eta0=1.0E-8
   – A_v=A_fe=0.413, A-ne=0.45
   – RX FFE 6 pre-cursors, 8 post cursors, 2 banks of 4T floating with 50 UI span
   – COM limit 3 dB
   – DER0=2E-5
   – gDC≤5 dB with g_DC_HP≤5 dB, total CTLE gain was ~ 6 dB
   – DFE max tap =0.75 (did not reach max for any of the cases).




     A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            3

## Page 4

COM Config File





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            4

## Page 5

Channels for This Study


Kareti SL. No 8 and 10 channels higher loss used for Weaver 9” OSFP channels vendor X and Y used for
   the study                                         the study





                                                                          OSFP Vendor X



                                                                                SL. No 8
                                                                                SL. No 10





                                                                           OSFP Vendor Y





     A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            5

## Page 6

Highlighted Channel Parameters for This Study


Key difference between Kareti and Weaver channels are:
    – FOM ILD is much higher on Kareti channels
    – ICN is much higher on the Weaver OSFP vendor X channel.


 Channel                Trace     Channel IL (dB)    ICN (mV)   FOM ILD     ERL11     ERL22      IL b-b with PKG B 30     IL b-b with PKG B 45
                     Length (in)                                            mm+8mm CDR (dB)   mm+8mm CDR (dB)

  Kareti SL No 8      Unknown         17.9           1.37        0.147       16.8       15.9             26.4                   29.1


  Kareti SL No 10     Unknown         21.2           1.12        0.147       17.2       16.1             29.5                   32.2


 Weaver Vendor         9            15.7           1.83        0.080       21.5       15.3             24.5                   27.1
 “X” OSFP Tx7

 Weaver Vendor         9            16.1           1.03        0.074       21.8       15.8             24.6                   27.2
 “Y” OSFP Tx7





      A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                                6

## Page 7

COM and VEO as Function of Loss
On Weaver 9” vendor Y OSFP (lower ICN) 32.5 dB loss can be support but on Kareti channel only
  ~30 dB can be supported!

                   4                                                                                                              14


                     3.8                                                                                                              13

                                                                        Loss Range
                     3.6                                                                                                              12


                     3.4                                                                                                              11


                     3.2                                                                                                              10
                          (dB)                                                                                                                                                                                                          (mV)                   3                                                                                                              9
                   COM                                                                                                                                                       VEO
                     2.8                                                                                                              8                                                                                                                                                                                                                                                                                Range
                     2.6                                                                                                                                         VEO   7

                     2.4                                                                                                              6                       Original Weaver and Kareti channel
                       losses before adding PCB traces                     2.2                                                                                                              5


                   2                                                                                                              4
                     27           28           29           30           31           32           33           34           35
                                                 Bump-Bump Loss (dB)

                              9" Y COM       SL10 COM       SL8 COM      9" X COM       9" Y VEO       SL8 VEO      9" X VEO      SL10 VEO
      A. Ghiasi                                                                                                                                                7                                                                             IEEE 802.3dJ Task Force

## Page 8

Module Plug Losses
Most module use 1 mm PCB except OSFP-XD that uses 1.2 mm plug PCB
    – Typical module plug PCB/mSAP trace lengths expect to be < 20 mm
    – Adopted 3.8 dB HCB loss is sufficient to for both conventional plug with 10 mm package trace and
      mSAP implementation, see ghiasi_3dj_02_2401 .




           Module Trace    Loss (Class A)   Loss (dB)   DC Block    Total Loss
            Ranges          (dB/mm)                  Loss (dB)      (dB)

            15 mm              0.15          2.25         0.5         2.8
                                                mSAP Construction
            20 mm              0.15           3.0          0.5         3.6

              22.5 mm            0.15           3.4          0.5         3.9


           Module Trace   PC Loss    Loss    DC Block    Loss (Class B)   CDR PKG   CDR PKG     Total
            Ranges          (dB/in)     (dB)     Loss (dB)     (dB/mm)     Trace (mm)   Loss (dB)   Loss (dB)

            15 mm            1.5       0.9        0.5          0.195          10         1.95       3.35
                                                                                      Conventional Construction
            20 mm            1.5       1.2        0.5          0.195          10         1.95       3.65

              25.4 mm          1.5       1.5        0.5          0.195          10         1.95       3.95



mSAP, A. Ghiasi et. al.                                                       IEEE 802.3dj Task Force                                                            8

## Page 9

C2M Application Reference Model

The task force shouldn’t specify C2M loss where only the best of the best channels will pass COM
   – Based on the above criteria 30 will be a safe C2M target loss
   – Allow host plus package Ildd up to 24.2 dB
Limits at TP1d and TP5d far-end
   – COM=3 dB/VEC=10.7 dB and VEO=8 mV.



                                         Host PCB Plus Package                Module
                                    Host plus package Ildd up to 24.2 dB     Module Ildd up to 3.8 dB


                               Transmitter                                                                                                                        Receiver
                      Bump     TP0d                                                TP1d Bump
                   Host                                                                                                              Module
              C2M                                                                                              C2M
                Component                                                                                                           Component
                               TP5d                                Receiver                                                     TP4d
                                                                                                                           Transmitter
                       Bump
                                    Bump-TP1d/TP4d Loss 30 dB                             Bump

                                                                   Connector
                                                                     Ildd up to 2.0 dB (with one via 2.8 dB)



   AUI, A. Ghiasi et. al.                                                                                                                               9
                                                                                IEEE 802.3dj Nov 2023 Plenary

## Page 10

Summary

COM analysis with version 4.6Beta4 with adopted C2M reference equalizer with 5 pre-cursors,
  8 post-cursors, and 2 banks of floating taps with a span of 50 UI
   – Results are comparable to ghiasi_3dj_02a_2405 contribution with fixed 25 tap equalizer on Kareti and
      Weaver high loss channels
Current 3.8 dB HCB loss is sufficient to support both conventional plug PCB with 10 mm
   package and mSAP implementation without a package
   – Analysis here included 8 mm core-less package
Weaver OSFP vendor Y OSFP (ILD=0.074 and ICB=1.03 mV) with addition of 125 mm PCB trace
   has a loss of 32.5 dB and passes 3 dB COM
   – But at 32.5 dB Weaver vendor X OSFP and Kareti channels will fail 3 dB COM
The expectation of C2M target loss is a high confidence limit of at least 95% success then
  bump-bump loss of 30 dB is the right value, but > 32 dB is possible with extra care
Proposed limits based on 30 dB loss
   – COM=3 dB/VEC=10.7 dB
   – VEO=8 mV.



   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                             10

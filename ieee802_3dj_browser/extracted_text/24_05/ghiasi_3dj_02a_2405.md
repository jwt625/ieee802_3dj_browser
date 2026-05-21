# C2M Analysis on Select Channels with COM 4.5

## Page 1

C2M Analysis on Select Channels with COM 4.5




                                         Ali Ghiasi
                            Ghiasi Quantum/Marvell



                        IEEE 802.3dJ Task Force Meeting
                             Annapolis, Maryland


                       May 13, 2024

## Page 2

Overview


 COM settings and configurations
 Highlights of Kareti and Weaver channels
 COM results at DER0=2E-5 with Eta0=1.25E-8
     – Some results with DER0=2E-4
 COM results with increasing PCB loss
 CR support
 C2M/CR loss budget
 Summary.



Note of cautions: results provided here are based on just released COM 4.5Beta3 and this is work in progress.





   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            2

## Page 3

COM Key Settings


Analysis is preliminary based on recently released COM 4.5Beta3
   – COM C2M is work in progress
   –  All results with MMSE local search taking ~5 min each
   – Compared to COM 4.3 results are ~0.1 to 0.25 dB better
Key COM parameters
   – TX FFE configuration: 2 pre taps with one post, for configuration investigated pre/post taps were all 0
   – ASIC is 30 or 45 mm Package B (high loss)
   – CDR package 8 mm
   – Eta0=1.25E-8 (considering CK Eta0=4.1E-8, dj C2M Eta0 shouldn’t be tighter than 1.25E-8)
   – DER0=2E-5, some results with DER0=2E-4
   – gDC≤5 dB with g_DC_HP≤5 dB, total CTLE gain was ~ 6 dB
   – DFE max tap =0.75 (did not reach max for any of the cases)
   – RX FFE configuration: 6 pre taps and with total of (25, 30, 35, 40, 45, 50, 55, and 60) FFE taps.



     A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            3

## Page 4

COM Config File





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            4

## Page 5

Issue with COM 4.5Beta3

                         COM 4.5Beta3 doesn’t read the NEXT parameters
                                             from the RX package
                                            –  If you have long package trace in the TX NEXT field
                                                      then NEXT and contribution will be substantially
                                                       lower
                                            – Depending on the case channel/package
                                                       combination there could be ~0.2 dB less penalty
                                                         reported for limited set of channel considered
                                                       here
                                                     Identical  – Short term workaround assuming ClassB PKG used
                                                                  for TX and Module PKG used for RX
                                                                                    • Use identical TL parameters for PKG B and Module
                                                        PKG
                                                                                    • Copy z_p(NEXT) from Module PKG to ClassB PKG
                                                                                    •  Alternatively, don’t use two package models
                                            –  Results in this contribution correctly accounts for
                                               NEXT and would be somewhat more pessimistic
                                                     because COM results include full impact of NEXT
                                                        with the above workaround.




A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            5

## Page 6

Channels for This Study


Kareti SL. No 8 and 10 channels higher loss used for Weaver 9” OSFP channels vendor X and Y used for
   the study                                         the study





                                                                          OSFP Vendor X



                                                                                SL. No 8
                                                                                SL. No 10





                                                                           OSFP Vendor Y





     A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            6

## Page 7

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





      A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                                7

## Page 8

COM Results

Results shown are with Eta0=1.25E-8, Eta0=6E-9 only improves COM by ~0.2 dB
Kareti SL No 8 with 45 mm package passes 3 dB COM for ≥ 45 taps, Kareti No 10 with 45 mm package
   doesn’t pass 3 dB COM even with 60 tap FFE
    –  Considering diminishing return increasing FFE taps, the higher loss Kareti channels require MLSE or terminating the FEC.





                                                                                 5   Kareti SL No. 8 and 10 Channels

                                                                                           4.75
  Weaver 9” OSFP with                                                                                                 4.5
  Connector X and Y                                                4.25          Weaver Channels

                                                                                 4

                                                                                           3.75
                                                                                                                                    (dB)
                                                                                                 3.5
                                                                                                   COM
                                                                                           3.25

                                                                                 3

                                                                                           2.75                                        Kareti Channels
                                                                                                 2.5

                                                                                           2.25

                                                                                 2
                                                                                    25                30                35                40                45                50                55                60
                                                                                                                            # of FFE Taps

                                                                                                  9in X 30 mm        9in X 45 mm       SL10 30 mm       SL10 45 mm        9in Y 30 mm        9in Y 45 mm       SL8 30 mm       SL8 45 mm


      A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                                8

## Page 9

COM Results

Kareti channel COM results with addition of results for Kareti SL No 10 channel at DER0=2E-4
   – The more challenging Kareti channel SL No 10 with DER0=2E-4 has COM > 4 dB even with 25 taps FFE!

                                                                                                      5

          Kareti SL No. 8 and 10 Channels                                   4.5
           All results are with Eta0=1.25E-8

                                                                                                      4                            DER0=2E-4


                                                                                                                                                                          (dB)
                                                                                                                          3.5
                                                                                                                                COM



                                                                                                      3

                                                                                                                          2.5                       DER0=2E-5





                                                                                                      2
                                                                                                         25           30           35           40           45           50           55           60
                                                                                                                               # of FFE Taps


                                                                                                                                                          SL10 30 mm       SL10 45 mm       SL10 30 mm DER0=2E-4      SL10 45 mm DER0=2E-4      SL8 30 mm      SL8 45 mm      SL8 45 mm

      A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                                9

## Page 10

Impact of Increasing Channel Loss on COM at DER 2E-5
Use one of the best channel the Weaver 9” with vendor Y OSFP (lower ICN) to study loss impact
  on COM by adding (25, 50, 75, 100, and 125 mm) PCB loss to the channel
   – Even for the best Weaver channel 3 dB COM is at 31.2 dB loss with ~77% of penalties dominated by
      System Noise/Jitter accounting!



                                                                      4                                                                                                                                14




                                                                                   3.8                                                                                                                                13




                                                                                   3.6                                                                                                                                12




                                                                                   3.4                                                                                                                                11




                                                                                   3.2                                                                                                                                10
                                                                                                                  (dB)                                                                                                                                                                                                                                         (mV)
   Weaver 9” vendor X OSFP                         COM                                                                                                                                                                              VEO
   Without any added PCB                          3                                                                                                                               9


                                                                                   2.8                                                                                                                               8




                                                                                   2.6                                                                                                                               7
  Kareti SL No. 8 and 10 Channels
  Without any added PCB loss                        2.4                                                                                                                               6
                                                                                            DFE was 0.7233


                                                                                   2.2                                                                                                                               5
                                                                        26            27            28            29            30            31            32            33            34            35
                                                                                             Bump-Bump Loss (dB)


                                                                                       9" Y COM 40 Taps        SL.10 COM 40 Taps        SL.8 COM 40 Taps       9" X COM 40 Taps       9" Y VEO 40 Taps
      A. Ghiasi                                                                                                                                               10                                                                             IEEE 802.3dJ Task Force

## Page 11

Revisiting C2M Application

In 802.3ck max C2M PCB length assumed was 9” per recommendation stone_3ck_01a_0518
   – In CL120G max host PCB loss was only 11.9 dB with assumed PCB loss ~1.2 dB/in
   – weaver_3dj_elec_01_230831 C2M channels go up to 9” and was stated during Q&A the upper limit for
      512 lane switch PCB length is <10”
           • Any application needing more than 10” has the option to use cabled host or retimers
   – PCB length of 10 ” expect to cover common 512 lanes C2M switch implementations!
            Stone Hypothetical 256 Lane Switch                              Hypothetical 512 lane (102T) Switch
                      Package ~69x69                                                   Package ~90x90

                                                                         ≤11”





      A. Ghiasi      Copyright © 2024 OIF                                   OIF 2024.192.00                                 11                              11                                                                                                                                                11                                                                              IEEE 802.3dJ Task Force

## Page 12

Half of the Switch Ports Must Support CR

A key takeaway from OFC 2024 was that Cu power            802.3 dJ CR Host and Cable Assembly Losses
    is lowest and offer the lowest cost
    –  Near Margalit (Broadcom), Cu offer lowest power if
       meets the reach, OFC 2024 Rump Session
    – Mark Nowell (Cisco), Lowering Power for AI/Ml is
          critical and require maximizing Cu use in the rack, OFC
       2024 DCS Panel II
    –  Craig Thomson (NVidia), NVL72 Rack backplane based
       on 1.5 m passive Cu cable by maximizing single rack
        density with liquid cooling allow more nodes
       connected with Cu to lower PD, OFC 2024 DCS Panel I
Pushing C2M/VSR bump-bump loss >30 dB is a
    futile effort as such product unlikely to support CR
   on 50% of the ports and will not have broad market
   potential but will increase C2M/VSR power
    – CR high loss port TP0d-connector loss must be ≤16.5
      dB (TP0d-TP2≤22.35 dB) to support any Cu cable, see
        tracy_3dj_01a_2311.




       A. Ghiasi      Copyright © 2024 OIF                                   OIF 2024.192.00                                 12                              12
                                                                              IEEE 802.3dJ Task Force

## Page 13

C2M Loss Budgets
Weaver 9” OSFP channels with package B (9.5 dB) have loss < 28 dB
    –   If one avoid connecting longest PCB trace to package trace then host PCB reach can be > 11”
The requirement to support CR on 50% of ports is much more challenging than limiting C2M loss to ≤28 dB
    –  Limiting C2M loss budget to 28 dB then it will also be aligned with the OIF EEI 224G-TRO half retime.

106 GBd PAM4                      200G-C2M          200G-C2M          200G-C2M          200G-C2M           200G-CR
                                                                                                                            Host-High

Channel IL C2M Bump-Bump (dB)            28                 30                 32                 34                 22.35
Channel IL CR Bump-TP2 (dB)

TP0-TP1a IL (dB)                          23                 25                 27                 29                 17.35
Package A 33 mm (5 dB)

TP0-TP1a IL (dB)                             18.5                  20.5                  22.5                  24.5                12.85
Package B 45 mm (9.5 dB)

Host PCB Loss (dB) Package A               16.4*                18.4*                20.4*                22.4*                11.5*

Host PCB Loss (dB) Package B                11.9*                13.9*                15.9*                17.9*               7*

Host PCB Length (in) Package A              11.7 ✓                13.1 ✓               14.6 ✓              16 ✓                  8.2
Assuming 1.4 dB/in
Host PCB Length (in) Package B               8.5 ✓                  9.9 ✓              11.4✓              12.8✓               5
Assuming 1.4 dB/in

  * Assumes connector loss=2 dB, HCB/Plug board loss=3.6 dB, 1 dB excess host via loss.
  ** CR High Loss of 16.5 dB was used to determine host PCB losses.                      This is not the classic C2M Application!

    A. Ghiasi      Copyright © 2024 OIF                                   OIF 2024.192.00                                 13                                                                                                                                              13                                                                           IEEE 802.3dJ Task Force

## Page 14

AUI C2M Application Reference Model

  AUI C2M total loss for DJ proposed to be from TP0d(bump) -TP1d
     – Recommend to use TP0d for host ASIC Tx bump and TP1d for HCB output test point
     – Recommend to use TP5d for host ASIC Rx bump and TP4d for HCB input test point
     – C2M max bump-bump TP0d -TP1d (TP4d-TP5d) loss ≤ 28 dB at 53.125 GHz.





                                       Host PCB Plus Package                Module
                                  Host plus package Ildd up to 21.4 dB     Module Ildd up to 3.8 dB


                             Transmitter                                                                                                                      Receiver
                    Bump     TP0d                                                TP1d Bump
                Host                                                                                                            Module
            C2M                                                                                             C2M
              Component                                                                                                         Component
                             TP5d                              Receiver                                                     TP4d
                                                                                                                        Transmitter
                      Bump
                                  Bump-TP1d/TP4d Loss 28 dB                             Bump

                                                                 Connector
                                                                   Ildd up to 2.0 dB (with one via 2.8 dB)



AUI, A. Ghiasi et. al.                                                                                                                              14
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 15

C2M Straw Proposal

Transmitter 4 tap FFE (pre/post taps are all zero with current COM code)
   – C(0)min=0.65, C(-1)=[-0.2:0.02:0], C(-2)=[0:0.02:0.16], C(1)=[-0.16:0.02:0]
Receiver 25 tap FFE+ 1T DFE
   – With up to 6 pre-cursor
   – DFE(max) ≤ 0.75
   – G_DC_HP ≤ -5 dB
   – G_DC ≤ -5 dB (generally zero)
   – Eta0=1.25E-8
Informative bump-bump channel loss ≤28 dB
   – Exceeding 28 dB recommended loss budget is acceptable as long as TP1a VEO/VEC are compliant, and
       host tolerate TP4 signal
TP1a specifications with loss less than 30 dB and Eta0=1.25E-8 can remain based on VEO/VEC but
  EECQ is alternate option that require more investigation
   – VEO ≥ 8 mV
   – VEC≤ 10.7 dB (COM= 3dB).


 A. Ghiasi                                                                                                                                    15
                                                                        IEEE 802.3dJ Task Force

## Page 16

Summary

Some preliminary results from COM 4.5Beta3 with MMSE evaluating two sets of dj submitted C2M
   channels targeting 102.4T switches
   – Compared to ghiasi_3dj_03a_2403 results with COM4.3, results from COM 4.5 are about 0.1-0.3 dB better
   – For channels evaluated TX FFE taps were all zero for nFFE+1TDFE receiver
C2M operating at DER0 of 2E-5 compared to KR at DER0 of 2E-4 adds about 2 dB of COM penalty
   – As the loss increases > 30 dB at DER 2E-5 over 75% of penalties are due to noise and jitter so increasing
       equalizer length provide negligible improvement
   – Segmented FEC is best option for high loss channels
Solution space for practical FFE/DFE equalizers that operates at C2M DER0 of 2E-5 with > 30 dB of loss
   are limited
   – Even Weaver OSFP vendor Y OSFP (ILD=0.074, ICN=1.03 mV) with added PCB loss starting failing ~32 dB
   – Weaver 9” channels with Package B (9.5 dB) has bump-bump loss of 27.2 dB, so is there a reason to go
      beyond 28 dB loss considering option of not connecting longest package trace to longest PCB trace exist
   – Considering strong demand to support CR with much more challenging loss budget on 50% of host ports
       there is no reason to push C2M loss >28 dB
Propose to adopt low power SerDes based on 25T-FFE/1TDFE reference receiver for C2M with
   informative bump-bump loss ≤28 dB
   – With advances in PCB material, availability of high-volume material with DF<0.001, and HVLP4 foil with
      s~0.5 mm, Weaver PCB loss of 1.4 dB/in loss at 70 ºC can be reduced to 1 dB/in.


   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                                                                                                             16

## Page 17

Contribution Addressing Following D1.0 Comments


Comments 130 – CL 176E Loss budget
Comments 132 – CL 176E VEC/VEO
Comments 134 – CL 176E loss at Nyquist
Comments 138 – CL 176E TX FFE taps/range
Comments 140 – CL 176E reference equalizer
Comments 585 – CL 179A MCB loss.
Comments 586 – CL 179A HCB loss.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           17

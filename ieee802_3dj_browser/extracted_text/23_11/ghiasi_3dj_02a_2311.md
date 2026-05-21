# Proposed C2M AUI Loss Budget

## Page 1

Proposed C2M AUI Loss Budget



          Ali Ghiasi – Ghiasi Quantum/Marvell
            Henry Wong – Alphawave
            David Cassan – Alphawave





               IEEE 802.3dj Task Force
                 Plenary Meeting
                      Waikiki, Hi


               Nov 14, 2023

## Page 2

List of Supporters


 Matt Brown – Alphawave
 Jim Weaver – Arista
  Arash Farhoodfar – Marvell
 Mike Dudek – Marvell.





AUI, A. Ghiasi et. al.                                                                                                                               2
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 3

Overview


 C2M reference application model
  Defining two host packages
 C2M hosts loss considering package A and B
 Bottom C2M loss with package A and B
  Increasing C2M loss doesn’t come for free
  Proposed C2M loss budget
  Summary.





AUI, A. Ghiasi et. al.                                                                                                                               3
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 4

Most Common Switch Implementation

In 802.3ck max C2M PCB length assumed was 9” per recommendation stone_3ck_01a_0518
    –  In CL120G max host PCB loss was 11.9 dB based on above recommendation for PCB with loss ~1.2 dB/in
    – weaver_3dj_elec_01_230831 C2M channel go up to 9” and was stated during Q&A the upper limit of <10”
            • Any application needing more than 10” has the option to use cabled host or retimers
    – PCB length 10 to 11” expect to cover most common 512 lanes switch implementations!

           Stone Hypothetical 256 Lane Switch                               Hypothetical 512 lane (102T) Switch
                    Package ~69x69                                                   Package ~90x90

                                                                        ≤11”





AUI, A. Ghiasi et. al.                                                                                                                               4
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 5

DJ Host Package Type A and Type B

  Class A package loss is 0.15 dB/mm @ 90 ºC and Class B loss is 0.21 dB/mm @ 90 ºC
     – See lim_3dj_02_2307 and the consensus presentation lusted_3dj_elec_01_230817
     – lusted_3dj_04_2309 assume 6 dB for class A package and 9.0 dB for class B, but this analysis
        assumes 6.75 dB loss for class A and 9.45 dB loss for class B based on 90 ºC assumption





                                                                                                  Package Trace     Class A      Class B
                                                                                                                            Loss (dB)    Loss(dB)

                                                                                             15 mm             2.25        3.15

                                                                                             30 mm              4.5         6.3

                                                                                             45 mm             6.75        9.45





AUI, A. Ghiasi et. al.                                                                                                                               5
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 6

HCB and MCB Losses

                                                           CR
Motion #5 during September 2023 Interim
   – Move to adopt the the CR host and cable
      assembly insertion loss budget proposed in
      diminico_3dj_01a_2309, slide 7 for the
      symmetrical CR use case
   – Slide 7 defines the CR channel loss and allocates
       3.4 dB to the HCB loss as shown here
Next will construct the C2M channel with
   addition of test points based on adopted HCB
   loss and proposed diminico_3dj_01_2311 MCB
   loss of 2.7 dB.


                                                          MTF




     A. Ghiasi                                                                                                                                    6
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 7

Summary of AUI C2M Test Points and Losses



                                                                                          Host Channel bump-bump200G CDR/DSPs dies are mounted directly
                                                                                                                    Connector
                                                                                TP0d                          TP1d   on the module plug HDI board without

                                                                      200G                                        200G  BGA package
                                                             C2M                                  CDR
   – The end of HCB CR test point TP2 is also          ASIC
       the AUI test point TP1d/TP4d for
                                                                               TP5d           30 dB            TP4d
       compliance
                                                                                             Host Under Test                                Module Under Test
                                                                                         HCB                  MCB      CDR Bump   – Proposal is to make the module plug                      TP0d
                                                                                                                  TP1d
                                                                                                                        TP1      board loss equal to HCB loss (3.4 dB)              200G                                                                                                                                                 200G
                                                             C2M
                                                                          ASIC                                      TP4d     TP4   – HCB loss being equal to plug board would                                                                      CDR
      be an ideal test point for measurement at             TP5d                                                                            3.4 dB                                                                                                                                                                     2.7 dB
                                                                                                                                                                                               (Informative)
       the CDR/DSP bump TP1d/TP4d                                                                          3.4 dB

                                                                                                  MTFMeasurement at TP1d/TP4d with HCB will                                                                                        MCB   HCB
   have the correct loss but will not include                                       TP1                    TP1d

                                                                                                   TP4                    TP4d  DC block pads/via transition degradation
   – Need to allocate some margin for DC
       blocks in COM (0.25-0.5 dB?)/VEC.                                                                  2.7 dB                                                                                                                                                         3.4 dB

      A. Ghiasi                                                               IEEE 802.3dj Task Force                                                            7

## Page 8

DC Blocks Loss in the Module

Does 3.4 dB HCB/module plug loss sufficient to support a short module PCB and DC blocks?
Following companies have ultra-broadband DC blocks with following loss property that may
  be suitable for optical module DC blocks
   – Vendor A offer RF/Microwave ceramic 0.1 mF in 0201 size with loss of <0.6 dB up to 60 GHz
   – Vendor B offers silicon 0.047 mF in 0201 with loss of 0.3 dB up to 60 GHz
   – Vendor C offer ceramic 0.1 mF in 0201 and 0402 size with loss of <0.5 dB up to 50 GHz
Capacitors suppliers above offer specialized broadband DC blocks for optical modules
   – Based on the above 3 suppliers offering DC blocks estimated loss for 802.3dj PMDs is < 0.6 dB up to
       Nyquist frequency
   – Some of the capacitors offered operate up to 110 GHz
   – Increasing low frequency corner frequency above 50 kHz (require 0.1 mF) increases supply option
      and may allow using smaller capacitor sizes.





A. Ghiasi                                                                                                                                    8
                                                                          IEEE 802.3dj Nov 2023 Plenary

## Page 9

AUI Bottom-Up Analysis with Package Class A and B

Updated bottom-up analysis include
   PKG A (0.15 dB/mm) with updated
                                                                                                                                        Length   Length         AUI              AUI              AUI              AUI
                                                                                       Loss Parameters @ 53 GHz         Host1 with  Host2 with   package type B loss (0.195 dB/mm)                                                                     or #      or #    Conventional PCB  Conventional PCB     Cabled Host       Cabled Host
                                                                                       A. Ghiasi - Rev 1.4 11/7/2023       PKG A      PKG B
   per benartsi_3dj_01_2311                                                                     PKG A   PKG B       PKG A          PKG B          PKG A          PKG B
                                                                                 Host PCB Loss (dB/in)                    1.4           1.4        12       10.6           16.8              14.84          NA           NA
    –  Previously extracted package type B    Cabled Host PCB Loss (dB/in)            1.4           1.4        2        2         NA           NA                 2.8                 2.8
        loss was 0.21 dB/mm                              Cable Loss (dB/in)                       0.3                   18       18        NA           NA                 5.4                 5.4
    – 1 dB excess via loss is added on top     Plug Board/PIC/HCB Loss (dB/in)       1.55         1.55         2.2        2.2            3.41               3.41               3.41               3.41
        of weaver_3dj_elec_01_230831 1.4    AUI Connector Loss (dB)               2          2      NA     NA           2                2                2                2
                                                                                       Excess Host Via Loss (dB)              1          1      NA     NA           1                1                1                1
       dB/in channel loss @80 ºC for > 3
                                                                                 Host Package Loss (dB/mm)            0.15        0.195       45       45
    mm vias                                                    Host PKG Mode Con. Loss (dB)         0          0      NA     NA

                                                                     CDR Package Loss (dB/mm)            0          0         10       10    –  With 30 dB bump-bump loss PKG A

                                                                     CDR PKG Mode Con. Loss (dB)          0          0      NA     NA        support 12” of PCB and PKG B
        supports 10.6” of PCB                                 Total Host PKG Loss (dB)                                                                 6.75              8.775               6.75              8.775
   – Proposed common AUI                          Total CDR PKG Loss (dB)                                                          0                0                0                0
                                                                   TGA Connector Loss (dB)                0.3           0.3      NA     NA        NA           NA                 0.3                 0.3
        application for all front pluggable     Socket Loss (dB)                         0.2           0.2      NA     NA        NA           NA                 0.2                 0.2
      TP0b-TP1b loss ≤30 dB.                       TP0-TP1a Loss (dB)              NA       NA      NA     NA           23.21              21.25              15.11              15.11

                                                                        Bump-TP1a* (dB)               NA       NA      NA     NA           29.96             30.025             21.86             23.885

                                                                  Bump-Bump Loss (dB)            NA       NA      NA     NA           29.96             30.025             21.86             23.885

                                                 * TP1a=TP1d since there is no CDR package.

     AUI, A. Ghiasi et. al.                                                                                                                               9
                                                                                  IEEE 802.3dj Nov 2023 Plenary

## Page 10

AUI C2M at 30 dB Bump-Bump Loss has Greater Reach than CL120G

AUI C2M at 30 dB on 45 mm package supports ~12.0” with PKG A and ~10.6” with PKG B
   – With modest care avoiding to connect longest PCB and package trace 12+ inches is feasible !



                                                      36



                                                      34



                                                      32



                                                      30

                                                                                         (dB) 28
                                                                                         Loss
                                                      26



                                                      24                                                                                                                                                                                                       Bump-Bump
                                                                  C2M                                                      22                                                                       Any Combinations of These
                                                                               Host PCB-PKG Meets 30 dB
                                                      20
                                                                 Bump-bump loss

                                                      18



                                                      16



                                                      14
                                                         5                6                7                8                9                10               11               12               13               14               15
                                                                                                                        Host PCB Length(Inches)


                                                                                                       45 mm PKG A         45 mm PKG B         35 mm PKG A         35 mm PKG B         25 mm PKG A         25 mm PKG B        C2M B-B Loss Limit

AUI, A. Ghiasi et. al.                                                                                                                             10
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 11

Unless the 100G Channels Improve the 200G AUI Link Would
                   be Too Power Hungary!

mellitz_3dj_elec_01_231026
  COM analysis indicates
                                        COM Results for 15, 24, 60, and 120 taps FFE + 1T DFE
    –  Steep penalty beyond 30 dB bump
        to bump loss with COM failing
    –  At 30 dB the AUI equalizer can be
       24-30 taps FFE+1T DFE
    –  Pushing the loss to 32-36 dB would
        require 60-120 taps FFE+1T DFE and
      MLSE
    –  For number of kareti_3dj_01_2309
       channels (black open triangle) there
           is no conventional equalizer solution
        unless these channels improve
             •  kareti_3dj_01_2309 channels up to
           30 GHz have much higher ILD
           compared to lim_3ck_02_0719
           100G channel!


     AUI, A. Ghiasi et. al.                                                                                                                             11
                                                                                  IEEE 802.3dj Nov 2023 Plenary

## Page 12

AUI C2M Application Reference Model

  AUI C2M total loss for DJ proposed to be from TP0b(bump) -TP1a
     – Recommend to use TP0d for host ASIC Tx bump and TP1b for HCB output test point
     – Recommend to use TP5d for host ASIC Rx bump and TP4b for HCB input test point
     – Max TP0-TP1d (TP4d-TP5) including two vias ≤ 23.25 dB (package A) and ≤ 21.25 dB (package B)
               • CL120G 100G-AUI equivalent loss defined to be ≤ 16 dB
     – C2M max bump-bump TP0d -TP1d (TP4d-TP5d) loss ≤ 30 dB at 53.125 GHz.


                                       Host PCB Plus Package                Module
                                  Host plus package Ildd up to 24.6 dB     Module Ildd up to 3.4 dB


                             Transmitter                                                                                                                      Receiver
                    Bump     TP0d                                                TP1d Bump
                Host                                                                                                            Module
            C2M                                                                                             C2M
              Component                                                                                                        Component
                             TP5d                              Receiver                                                     TP4d
                                                                                                                       Transmitter
                      Bump
                                  Bump-TP1b/TP4b Loss 30 dB                             Bump

                                                                 Connector
                                                                   Ildd up to 2.0 dB (with one via 2.8 dB)



AUI, A. Ghiasi et. al.                                                                                                                             12
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 13

Summary


Proposed AUI C2M with max bump-bump loss of 30 dB on 45 mm package trace supports 12”
   of PCB with PKG A and 10.6” with PKG B assuming worst PCB-PKG pair combination
    – At 30 dB bump-bump the DJ C2M AUI will provide greater PCB length than CK CL 120G
    – AUI C2M at 30 allow increasing PCB traces beyond 12” with modest pairing of PKG traces with PCB
        traces
    – Assumed package type A loss is 6.75 dB and for Type B 8.75 dB lusted_3dj_04_2309 assume (6 dB for
       Type A and 9 dB for Type B)
Proposed AUI C2M to have max bump-bump loss of ≤30 dB
    – Informative C2M loss specifications from TP0d-TP1d and TP4d-TP5d with a loss of ≤30 dB
Pushing the C2M AUI loss to 36 dB with about an order of magnitude lower BER than KR then
    for all practical purpose the C2M SerDes technology is the same as 40 dB KR
    – mellitz_3dj_elec_01_231026 data show that there is no solution for many of the 32-36 dB channels
Back up slide show 32 dB budget extending host PCB to 12” with package B (8.75 dB) so there
     is no reason to go beyond 32 dB!

AUI, A. Ghiasi et. al.                                                                                                                             13
                                                                              IEEE 802.3dj Nov 2023 Plenary

## Page 14

AUI Bottom-Up Analysis with Package Class A and B
                        (Back up)
Based on 32 dB channel assuming
  CDR die direct attach to HDI board
                                                                                                                                        Length   Length         AUI              AUI              AUI              AUI
                                                                                       Loss Parameters @ 53 GHz         Host1 with  Host2 with    – 1 dB excess via loss is added on top                                                                  or #      or #    Conventional PCB  Conventional PCB     Cabled Host       Cabled Host                                                                                       A. Ghiasi - Rev 1.4 11/7/2023       PKG A      PKG B
                                                                                                                PKG A   PKG B       PKG A          PKG B          PKG A          PKG B
        of weaver_3dj_elec_01_230831 1.4
                                                                                 Host PCB Loss (dB/in)                    1.4           1.4        13.5      12            18.9               16.8           NA           NA
       dB/in channel loss @80 ºC for > 3        Cabled Host PCB Loss (dB/in)            1.4           1.4        2        2         NA           NA                 2.8                 2.8
    mm vias                                                      Cable Loss (dB/in)                       0.3                   18       18        NA           NA                 5.4                 5.4

                                                                                    Plug Board/PIC/HCB Loss (dB/in)       1.55         1.55         2.2        2.2            3.41               3.41               3.41               3.41    –  With 32 dB bump-bump loss PKG A
        support 13.5” of PCB and PKG B             AUI Connector Loss (dB)               2          2      NA     NA           2                2                2                2
        supports 12” of PCB                                    Excess Host Via Loss (dB)              1          1      NA     NA           1                1                1                1
                                                                                 Host Package Loss (dB/mm)            0.15        0.195       45       45
   – 32 dB loss budget supports 12” of    Host PKG Mode Con. Loss (dB)         0          0      NA     NA
       host PCB over worst case package    CDR Package Loss (dB/mm)            0          0         10       10

                                                                     CDR PKG Mode Con. Loss (dB)          0          0      NA     NA      B (45 mm @ high temp) so there
          is no justification to push the loss      Total Host PKG Loss (dB)                                                                 6.75              8.775               6.75              8.775
       to 36 dB!                                                      Total CDR PKG Loss (dB)                                                          0                0                0                0
                                                                   TGA Connector Loss (dB)                0.3           0.3      NA     NA        NA           NA                 0.3                 0.3

                                                                                 Socket Loss (dB)                         0.2           0.2      NA     NA        NA           NA                 0.2                 0.2

                                                                              TP0-TP1a Loss (dB)              NA       NA      NA     NA           25.31              23.21              15.11              15.11

                                                                        Bump-TP1a* (dB)               NA       NA      NA     NA           32.06             31.985             21.86             23.885

                                                                  Bump-Bump Loss (dB)            NA       NA      NA     NA           32.06             31.985             21.86             23.885

                                                 * TP1a=TP1d since there is no CDR package.

     AUI, A. Ghiasi et. al.                                                                                                                             14
                                                                                  IEEE 802.3dj Nov 2023 Plenary

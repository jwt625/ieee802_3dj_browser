# 200 Gb/s PAM4 Channel sweeps for "Near Package Connector (NPC) KR Cabled Backplane" and "C2C with 1 connector" Topologies

## Page 1

200 Gb/s PAM4 Channel Sweep Designs for “Near Package Connector
(NPC) KR Cabled Backplane” and “C2C with 1 Connector” Topologies



Richard Mellitz, Samtec
Brandon Gore, Samtec

 Atlanta, March 2023





   IEEE P802.3dj Ethernet Task Force

## Page 2

Contents

KR NPC Cabled Backplane & Chip to Chip (C2C) Mezzanine topologies
Modeling details
File lists (s4p’s) and keys
TP0-TP5 loss
Die to Die (D2D) loss





IEEE P802.3dj Ethernet Task Force                                                                                            2

## Page 3

200 Gb/s PAM4 Channel Topologies
L e n g t h v a r i a t i o n s p r o v i d e a n a m a l g a m a t i o n o f p r o d u c t s a w i t h  r a n g e o f  l o s s e s





IEEE P802.3dj Ethernet Task Force                                                                                            3

## Page 4

BGA Ball Out*
 U s e d p i n o u t  f o r 2 2 4 G p u b l i s h e d a t D e s i g n C o n 2 0 2 2





                                                       1 mm ball pitch





* “ 224Gbps-PAM4 End-to-End Channel Solutions for High-Density Networking System”
J X Jiang, M P Li, E Milligan, Y L Ong, J Medina, Q Ding, H Wu, M Shimanouchi, K Aygun, S Litski, S Mada,
DesignCon 2022, page 13

 IEEE P802.3dj Ethernet Task Force                                                                                            4

## Page 5

KR Cabled TP0 to TP5 topology

F l y o v e r C a b l e d L i n e C a r d s w i t h C a b l e d B a c k p l a n e


         Twin Ax                                                                    Twin Ax
          Length: 100mm, 200mm, 300 mm                          Length: 100mm, 200mm, 300 mm
       AWG: 33 Zo: 92.5 Ω                                       AWG: 33 Zo: 92.5 Ω




                            Cabled Host
                                         Twin-ax Cable
                                Length: 200mm, 500mm, 1000 mm
                                  AWG: 27
 PCB Trace                           Zo : 92.5 Ω                        PCB Trace
                                                                               Layer Count: 30  Layer Count: 30
                                                                            Routing Layer: 11  Routing Layer: 11
                                                                       Routing Depth: 1.6 mm  Routing Depth: 1.6 mm
                                                                            1.5 dB per inch @ 53.125 GHz  1.5 dB per inch @ 53.125 GHz
                                                                   Length: 25 mm, 50mm, 75 mm  Length: 25 mm, 50mm, 75 mm
                                                                           *Via Stub: 6 mil (4mil +/- 2mil)  *Via Stub: 6 mil (4mil +/- 2mil)
                          *Via structures include actual breakout and escape routing.

IEEE P802.3dj Ethernet Task Force                                                                                            5

## Page 6

KR Channel List Key for Tp0-Tp5

                                                                                         next1    fext1

                                                                                         next2    fext2
     KRCA_wXTALK_LD_1_PCB-25-25_mm_FO-100-100_mm_CA-200_mm_thru.s4p     next3    fext3
                                                                                                              fext4

                                                                                                              fext5





                                  Mated                                                Mated
BGA           End 2   End 2          End 1-          End 1-          End 2   End 2         BGA
    BOR trace                   cable             cable            cable                    trace BOR
VIA              Via  Connector       Connector       Connector       Connector  Via             VIA
                                       To cable                                                       To cable




     IEEE P802.3dj Ethernet Task Force                                                                                            6

## Page 7

KR Channel List (thru) for Tp0-Tp5

KRCA_wXTALK_1_PCB-25-25_mm_FO-100-100_mm_CA-200_mm_thru.s4p       KRCA_wXTALK_18_PCB-75-75_mm_FO-300-300_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_2_PCB-50-50_mm_FO-100-100_mm_CA-200_mm_thru.s4p       KRCA_wXTALK_19_PCB-25-25_mm_FO-100-100_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_3_PCB-75-75_mm_FO-100-100_mm_CA-200_mm_thru.s4p       KRCA_wXTALK_20_PCB-50-50_mm_FO-100-100_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_4_PCB-25-25_mm_FO-200-200_mm_CA-200_mm_thru.s4p       KRCA_wXTALK_21_PCB-75-75_mm_FO-100-100_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_5_PCB-50-50_mm_FO-200-200_mm_CA-200_mm_thru.s4p       KRCA_wXTALK_22_PCB-25-25_mm_FO-200-200_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_6_PCB-75-75_mm_FO-200-200_mm_CA-200_mm_thru.s4p      KRCA_wXTALK_23_PCB-50-50_mm_FO-200-200_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_7_PCB-25-25_mm_FO-300-300_mm_CA-200_mm_thru.s4p       KRCA_wXTALK_24_PCB-75-75_mm_FO-200-200_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_8_PCB-50-50_mm_FO-300-300_mm_CA-200_mm_thru.s4p       KRCA_wXTALK_25_PCB-25-25_mm_FO-300-300_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_9_PCB-75-75_mm_FO-300-300_mm_CA-200_mm_thru.s4p       KRCA_wXTALK_26_PCB-50-50_mm_FO-300-300_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_10_PCB-25-25_mm_FO-100-100_mm_CA-500_mm_thru.s4p      KRCA_wXTALK_27_PCB-75-75_mm_FO-300-300_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_11_PCB-50-50_mm_FO-100-100_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_12_PCB-75-75_mm_FO-100-100_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_13_PCB-25-25_mm_FO-200-200_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_14_PCB-50-50_mm_FO-200-200_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_15_PCB-75-75_mm_FO-200-200_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_16_PCB-25-25_mm_FO-300-300_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_17_PCB-50-50_mm_FO-300-300_mm_CA-500_mm_thru.s4p

IEEE P802.3dj Ethernet Task Force                                                                                            7

## Page 8

KR Channel List LD (thru) for Tp0-Tp5
C r o s s t a l k  f o r a L o w e r D e n s i t y


KRCA_wXTALK_LD_1_PCB-25-25_mm_FO-100-100_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_16_PCB-25-25_mm_FO-300-300_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_LD_2_PCB-50-50_mm_FO-100-100_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_17_PCB-50-50_mm_FO-300-300_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_LD_3_PCB-75-75_mm_FO-100-100_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_18_PCB-75-75_mm_FO-300-300_mm_CA-500_mm_thru.s4p

KRCA_wXTALK_LD_4_PCB-25-25_mm_FO-200-200_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_19_PCB-25-25_mm_FO-100-100_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_5_PCB-50-50_mm_FO-200-200_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_20_PCB-50-50_mm_FO-100-100_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_6_PCB-75-75_mm_FO-200-200_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_21_PCB-75-75_mm_FO-100-100_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_7_PCB-25-25_mm_FO-300-300_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_22_PCB-25-25_mm_FO-200-200_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_8_PCB-50-50_mm_FO-300-300_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_23_PCB-50-50_mm_FO-200-200_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_9_PCB-75-75_mm_FO-300-300_mm_CA-200_mm_thru.s4p    KRCA_wXTALK_LD_24_PCB-75-75_mm_FO-200-200_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_10_PCB-25-25_mm_FO-100-100_mm_CA-500_mm_thru.s4p   KRCA_wXTALK_LD_25_PCB-25-25_mm_FO-300-300_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_11_PCB-50-50_mm_FO-100-100_mm_CA-500_mm_thru.s4p   KRCA_wXTALK_LD_26_PCB-50-50_mm_FO-300-300_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_12_PCB-75-75_mm_FO-100-100_mm_CA-500_mm_thru.s4p   KRCA_wXTALK_LD_27_PCB-75-75_mm_FO-300-300_mm_CA-1000_mm_thru.s4p

KRCA_wXTALK_LD_13_PCB-25-25_mm_FO-200-200_mm_CA-500_mm_thru.s4p
KRCA_wXTALK_LD_14_PCB-50-50_mm_FO-200-200_mm_CA-500_mm_thru.s4p         •  Lower density (LD) are pin and path allocations
KRCA_wXTALK_LD_15_PCB-75-75_mm_FO-200-200_mm_CA-500_mm_thru.s4p         •   All other geometries and IL thru loss are the same
                                                            as previous page


IEEE P802.3dj Ethernet Task Force                                                                                            8

## Page 9

KR Cabled Backplane loss vs channel (TP0 - TP5)
        I L R a n g e : 1 6 . 2 d B  t o 3 3 . 8 d B



                                                                            TP0-TP6
Channel                                                                            Loss (dB)

KRCA_wXTALK_1_PCB-25-25_mm_FO-100-100_mm_CA-200_mm_thru.s4p                   16.02

KRCA_wXTALK_2_PCB-50-50_mm_FO-100-100_mm_CA-200_mm_thru.s4p                   20.11

KRCA_wXTALK_3_PCB-75-75_mm_FO-100-100_mm_CA-200_mm_thru.s4p                   22.81

KRCA_wXTALK_4_PCB-25-25_mm_FO-200-200_mm_CA-200_mm_thru.s4p                   18.64

KRCA_wXTALK_5_PCB-50-50_mm_FO-200-200_mm_CA-200_mm_thru.s4p                   22.38

KRCA_wXTALK_6_PCB-75-75_mm_FO-200-200_mm_CA-200_mm_thru.s4p                   25.11

KRCA_wXTALK_7_PCB-25-25_mm_FO-300-300_mm_CA-200_mm_thru.s4p                   21.27

KRCA_wXTALK_8_PCB-50-50_mm_FO-300-300_mm_CA-200_mm_thru.s4p                   25.00

KRCA_wXTALK_9_PCB-75-75_mm_FO-300-300_mm_CA-200_mm_thru.s4p                   27.85

KRCA_wXTALK_10_PCB-25-25_mm_FO-100-100_mm_CA-500_mm_thru.s4p                  18.17

KRCA_wXTALK_11_PCB-50-50_mm_FO-100-100_mm_CA-500_mm_thru.s4p                  22.19

KRCA_wXTALK_12_PCB-75-75_mm_FO-100-100_mm_CA-500_mm_thru.s4p                  24.95

KRCA_wXTALK_13_PCB-25-25_mm_FO-200-200_mm_CA-500_mm_thru.s4p                  20.82

KRCA_wXTALK_14_PCB-50-50_mm_FO-200-200_mm_CA-500_mm_thru.s4p                  24.61

KRCA_wXTALK_15_PCB-75-75_mm_FO-200-200_mm_CA-500_mm_thru.s4p                  27.34

KRCA_wXTALK_16_PCB-25-25_mm_FO-300-300_mm_CA-500_mm_thru.s4p                  23.45

KRCA_wXTALK_17_PCB-50-50_mm_FO-300-300_mm_CA-500_mm_thru.s4p                  27.20

KRCA_wXTALK_18_PCB-75-75_mm_FO-300-300_mm_CA-500_mm_thru.s4p                  30.04

KRCA_wXTALK_19_PCB-25-25_mm_FO-100-100_mm_CA-1000_mm_thru.s4p                 21.87

KRCA_wXTALK_20_PCB-50-50_mm_FO-100-100_mm_CA-1000_mm_thru.s4p                 25.78

KRCA_wXTALK_21_PCB-75-75_mm_FO-100-100_mm_CA-1000_mm_thru.s4p                 28.53

KRCA_wXTALK_22_PCB-25-25_mm_FO-200-200_mm_CA-1000_mm_thru.s4p                 24.51

KRCA_wXTALK_23_PCB-50-50_mm_FO-200-200_mm_CA-1000_mm_thru.s4p                 28.29

KRCA_wXTALK_24_PCB-75-75_mm_FO-200-200_mm_CA-1000_mm_thru.s4p                 31.07

KRCA_wXTALK_25_PCB-25-25_mm_FO-300-300_mm_CA-1000_mm_thru.s4p                 27.19

KRCA_wXTALK_26_PCB-50-50_mm_FO-300-300_mm_CA-1000_mm_thru.s4p                 30.96

KRCA_wXTALK_27_PCB-75-75_mm_FO-300-300_mm_CA-1000_mm_thru.s4p                 33.81
  IEEE P802.3dj Ethernet Task Force                                                                                            9

## Page 10

KR Cabled Backplane
   I L , R L , P S T,  I C R
   ( K R C A _ w X T A L K _ 1 _ P C B - # # - # # _ m m _ F O - # # - # # _ m m _ C A - # # _ m m … )





  IEEE P802.3dj Ethernet Task Force                                                                                          10

## Page 11

KR Cabled Backplane Lower Density
    I L , R L , P S T,  I C R
     ( K R C A _ w X T A L K _ L D _ x _ P C B - # # - # # _ m m _ F O - # # - # # _ m m _ C A - # # _ m m … )





  IEEE P802.3dj Ethernet Task Force                                                                                          11

## Page 12

Chip 2 Chip (C2C) Mezzanine
  O n l y  t h r u c h a n n e l s p r o v i d e d
                                                                 PCB Trace
                                                                                 Layer Count: 22
                                                                              Routing Layer: 11
                                                                          Routing Depth: 1.6 mm
                                                                               1.5 dB per inch @ 53.125 GHz
                                                     Length: 25 mm, 60mm, 95 mm, 130 mm, 200 mm
                                                                              *Via Stub: 6 mil (4mil +/- 2mil)



PCB Trace
Layer Count: 30
Routing Layer: 11
Routing Depth: 1.6 mm
1.5 dB per inch @ 53.125 GHz
Length: 25 mm, 60mm, 95 mm, 130 mm, 200 mm
*Via Stub: 6 mil (4mil +/- 2mil)

                             *Via structures include actual breakout and escape routing.

   IEEE P802.3dj Ethernet Task Force                                                                                          12

## Page 13

C2C File Syntax Key
C r o s s t a l k w i l l b e p r o v i d e d  i n a  l a t e r c o n t r i b u t i o n



                C2C_Mezz_10_PCB-200mm_60mm_thru.s4p





    BGA                              Mezzanine                         BGA
         BOR         trace          Via                Via          trace      BOR
      VIA                                Connector                                VIA





IEEE P802.3dj Ethernet Task Force                                                                                          13

## Page 14

C2C Channel List (thru) for Tp0-Tp5

C2C_Mezz_1_PCB-25mm_25mm_thru.s4p      C2C_Mezz_14_PCB-130mm_95mm_thru.s4p
C2C_Mezz_2_PCB-60mm_25mm_thru.s4p      C2C_Mezz_15_PCB-200mm_95mm_thru.s4p
C2C_Mezz_3_PCB-95mm_25mm_thru.s4p      C2C_Mezz_16_PCB-25mm_130mm_thru.s4p
C2C_Mezz_4_PCB-130mm_25mm_thru.s4p     C2C_Mezz_17_PCB-60mm_130mm_thru.s4p
C2C_Mezz_5_PCB-200mm_25mm_thru.s4p     C2C_Mezz_18_PCB-95mm_130mm_thru.s4p
C2C_Mezz_6_PCB-25mm_60mm_thru.s4p      C2C_Mezz_19_PCB-130mm_130mm_thru.s4p
C2C_Mezz_7_PCB-60mm_60mm_thru.s4p      C2C_Mezz_20_PCB-200mm_130mm_thru.s4p
C2C_Mezz_8_PCB-95mm_60mm_thru.s4p      C2C_Mezz_21_PCB-25mm_200mm_thru.s4p
C2C_Mezz_9_PCB-130mm_60mm_thru.s4p     C2C_Mezz_22_PCB-60mm_200mm_thru.s4p
C2C_Mezz_10_PCB-200mm_60mm_thru.s4p    C2C_Mezz_23_PCB-95mm_200mm_thru.s4p
C2C_Mezz_11_PCB-25mm_95mm_thru.s4p     C2C_Mezz_24_PCB-130mm_200mm_thru.s4p
C2C_Mezz_12_PCB-60mm_95mm_thru.s4p     C2C_Mezz_25_PCB-200mm_200mm_thru.s4p
C2C_Mezz_13_PCB-95mm_95mm_thru.s4p


     IEEE P802.3dj Ethernet Task Force                                                                                          14

## Page 15

C2C Loss vs channel (TP0 TP5)
 I L : 7 . 7 d B a n d 2 9 d B



       Channel                               TP0-TP5 Loss (dB)
      C2C_Mezz_1_PCB-25mm_25mm_thru                       7.69
      C2C_Mezz_2_PCB-60mm_25mm_thru                      10.16
      C2C_Mezz_3_PCB-95mm_25mm_thru                      12.34
      C2C_Mezz_4_PCB-130mm_25mm_thru                    14.32
      C2C_Mezz_5_PCB-200mm_25mm_thru                    18.30

      C2C_Mezz_6_PCB-25mm_60mm_thru                      10.04
      C2C_Mezz_7_PCB-60mm_60mm_thru                      12.52
      C2C_Mezz_8_PCB-95mm_60mm_thru                      14.73
      C2C_Mezz_9_PCB-130mm_60mm_thru                    16.71
      C2C_Mezz_10_PCB-200mm_60mm_thru                   20.68
      C2C_Mezz_11_PCB-25mm_95mm_thru                    12.28
      C2C_Mezz_12_PCB-60mm_95mm_thru                    14.78
      C2C_Mezz_13_PCB-95mm_95mm_thru                    16.99
      C2C_Mezz_14_PCB-130mm_95mm_thru                   18.97
      C2C_Mezz_15_PCB-200mm_95mm_thru                   22.94
      C2C_Mezz_16_PCB-25mm_130mm_thru                   14.33
      C2C_Mezz_17_PCB-60mm_130mm_thru                   16.84
      C2C_Mezz_18_PCB-95mm_130mm_thru                   19.05
      C2C_Mezz_19_PCB-130mm_130mm_thru                  21.02
      C2C_Mezz_20_PCB-200mm_130mm_thru                  24.98
      C2C_Mezz_21_PCB-25mm_200mm_thru                   18.31
      C2C_Mezz_22_PCB-60mm_200mm_thru                   20.81
      C2C_Mezz_23_PCB-95mm_200mm_thru                   23.02
      C2C_Mezz_24_PCB-130mm_200mm_thru                  24.99
      C2C_Mezz_25_PCB-200mm_200mm_thru                  28.96

IEEE P802.3dj Ethernet Task Force                                                                                          15

## Page 16

C2C channel (TP0 TP5)
R L ,  I L : C 2 C _ M e z z _ x _ P C B - # # m m _ # # m m _ t h r u . s 4 p





IEEE P802.3dj Ethernet Task Force                                                                                          16

## Page 17

Summary: KR & C2C Topologies

Provide a wide range of losses
KR NPC Cabled Backplane … 27 channels
    • 16.2 dB to 33.8 dB @ 53.125 GHz
    • Two flavors of crosstalk
Chip to Chip (C2C) Mezzanine … 25 channels
    • 7.7 dB and 29 dB @ 53.125 GHz
    • Crosstalk not available yet





IEEE P802.3dj Ethernet Task Force                                                                                          17

## Page 18

Thank You!





IEEE P802.3dj Ethernet Task Force

## Page 19

Back Up Extra





IEEE P802.3dj Ethernet Task Force                                                                                          19

## Page 20

Computation of Die-to-die (D2D) Losses

  R a n g e o f p a c k a g e s d e r i v e d  f r o m b e n a r t s i _ 3 d f _ 0 1 a _ 2 2 11


Package parameters               Package 1        Package 2        Package3         Package 4

Pkg length ( mm)                    6              18              30              45

Package loss (dB @ 53.125 GHz)         2.1                4.6               7.15              10.3

Pmax/Vf @ TP0 (with die load*)       0.6471           0.5730           0.5074            0.4378


       Tx                          Rx
               TP0-TP5 Channels
    Packages                      Packages



                                                                        *mli_3df_02_220316

   IEEE P802.3dj Ethernet Task Force                                                                                          20

## Page 21

KR: D2D loss w/package & TP0-TP5 loss
T P 0 – T P 5 : 1 6 d B  t o 3 3 . 8 d B  ; D 2 D : 2 0 . 4 d B  t o 5 4 d B





                               .3ck loss
                          paradigm





IEEE P802.3dj Ethernet Task Force                                                                                          21

## Page 22

C2C: D2D loss w/package & TP0-TP5 loss
T P 0 – T P 5 : 7 . 7 d B  t o 2 9 d B  ; D 2 D : 1 2 . 5 d B  t o 4 9 d B





                              .3ck loss
                         paradigm





IEEE P802.3dj Ethernet Task Force                                                                                          22

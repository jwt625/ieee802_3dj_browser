# Analysis of C2M updated Channels for 200Gbps - Targeting Loss up to 34dB channels

## Page 1

Analysis of C2M updated
   Channels for 200Gbps
    - up to 34dB channels
Upen Reddy Kareti, David Nozadze, Pirooz Tooyserkani, Yi Tang
                     Cisco Systems Inc.





                                    IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                              1

## Page 2

C2M Channel Analysis -Goals

• Find a minimal reference Serdes without MLSE feature that
 meets the needs of updated channels based on 2 RU, 64 port,
 512 Radix , 1.6T/port system design
    - Cover both Cabled_host and PCB_host channels with “Max feasible”
   skew version
    - No Skew and Excessive skew for comparison only





                                                        IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                              2

## Page 3

C2M Channel Analysis - Setup

• Simulation setup Includes
   Both types of packages ( Type A and Type B)
   Mixing of Package types for
   Package variations
         Host Silicon package trace lengths – 8 mm to 45 mm      o
        Module Silicon package trace lengths – 4 mm -12 mm      o
   Cover all Cabled_host and PCB_host channels
            All skew version(s)      o
   Refer included COM table for other details of Reference Serdes.





                                                        IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                              3

## Page 4

C2M Channel Analysis – PKG B


   6

                                                                                                                        Includes:   5
                                                                                                             Packages B
                                                                                                           Host side: 45 mm
   4                                                                                           Module side: 8 mm
dB                                                                                                                                                            all Skew versions of channels :
in 3                                                                                  No skew, Max_tolerable and excessive,
COM

   2
                                                                                                              Ref Serdes:
                                                                                                                     TX:
   1                                                                                                               A_v: 0.45V with Rd =50 Ohm
                                                                                                  4 pre-tap
   0                                                                                                              CTLE:
                21.0935    23.1048    24.9567    27.6996    31.2319    22.5113    24.5083    26.2488    28.8512    32.3109    23.6008    25.5588   27.251    29.8721    33.3227    21.7879    23.6423    24.5681    30.2167    32.7768   21.814    23.8252    24.9065    30.4384    33.0011    23.8608    25.6754    26.8706    32.5001    35.0918     RX:gDC =-10 dB; gDC_HP = -4 dB
                                                                                                  1 Tap DFE                0                    0.32                   0.43                  0                    0.21                   0.43
                                                                                                  40 post tap FFE: 8 fixed+ 8 banks of 4 floating up to 80UI
                                              cbl                                                            pcb
                                                                                                  4 pre-tap                                         Host_Type, Intrpair skew in UI, Bump to Bump Loss in dB

                                                 Ch COM       Min of COM_target



                                IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                4

## Page 5

C2M Channel Analysis – All conditions

                  C2M channels with Pkg A and Pkg B variations
   6                                                                                                                    Includes:
                                                                                                         Packages A and B
                                                                                                        Host side: 8mm - 45 mm
   5                                                                                           Module side: 4mm – 12 mm
                                                                                                                                                          all Skew versions of channels :
                                                                                  No skew, Max_tolerable and excessive,
   4
                                                                                                           Ref Serdes:
dB                                                                                                               TX:   3
                                                                                                           A_v: 0.45V with Rd =50 OhmCOM,
                                                                                               4 pre-tap
                                                                                                              CTLE:   2
                                                                                         gDC =-10 dB; gDC_HP = -4 dB
                                                                                                             RX:
                                                                                               1 Tap DFE
   1
                                                                                               40 post tap FFE: 8 fixed+ 8 banks of 4 floating up to 80UI
                                                                                               4 pre-tap

   0
     10.00                 15.00                 20.00                 25.00                 30.00                 35.00                 40.00
                                           Bump_Bump Loss, dB
                                                    COM_target       PCB        cable
                                       Observation: CTLE is adopting to lower range of capability. gDC: upto -7 dB


                                  IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                5

## Page 6

C2M Channel Analysis – all conditions for
   channels >30 dB
   6                                                                                                                                      C2M channels with Pkg A and Pkg B variations - Bump2 Bump Loss >30 dB
                                                                                                                                                                                                     6

   5
                                                                                                                                                                                                     5

   4
dB                                                                                                                                                                                                 4
in 3                                                                                                                                              dB
                                                                                                                                                                                                     3COM                                                                                                                                                                                                                                                                                               COM,
   2
                                                                                                                                                                                                     2

   1
                                                                                                                                                                                                     1

   0
                                                                                                                                                                                                     0
                                                                                                                                                                                                                           10.00           15.00           20.00           25.00           30.00           35.00           40.00
              30.0106 30.3043 30.8649 31.4135 31.8431 32.7115 33.7736 30.1913 30.5772 30.7856 31.2222 31.633 32.2469 32.6456 33.3227 34.1958 30.1983 30.3946 30.7687 31.166 31.6982 32.759 33.6927 30.0142 30.3326 30.4656 30.6924 31.3258 31.5153 31.6782 32.1558 32.3862 32.6441 33.0695 33.6259 34.7286 35.5994                                             Bump_Bump Loss, dB
                 0.32                         0.43                          0.21                                  0.43                                                                         COM_target         PCB            cable
                                       cbl                                                          pcb
                                       Host_Type, Intrpair skew in UI, Bump to Bump Loss in dB                            This type of ref. Serdes is covering up to 32
                                               Ch COM       Min of COM_target                            dB of cabled host channels and up to 34 dB
                                                      Cabled _host with Max                        PCB_host with Max         of PCB host channels
                                                                     feasible skew                                      feasible skew
                                                                    IL:32.34 dB                                       IL:33.83 dB
                                                     COM:2.95 dB                         COM: 3.04 dB


                                     IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                6

## Page 7

C2M Channel Analysis – PKG B with MLSE


   7
                                                                                                                Includes:
                                                                                                      Packages B   6
                                                                                                    Host side: 45 mm
                                                                                        Module side: 8 mm
   5                                                                                                                                                     all Skew versions of channels :
                                                                               No skew, Max_tolerable and excessive,
dB 4
in
COM 3
                                                                                                       Ref Serdes (with MLSE):
   2                                                                                                          TX:
                                                                                                     A_v: 0.413V with Rd =50 Ohm
                                                                                            4 pre-tap   1
                                                                                                          CTLE:
                                                                                      gDC =-10 dB; gDC_HP = -4 dB   0
                                                                                                         RX:
                                                                                            1 Tap DFE                21.0935   23.1048   24.9567   27.6996   31.2319   22.5113   24.5083   26.2488   28.8512   32.3109   23.6008   25.5588  27.251   29.8721   33.3227   21.7879   23.6423   24.5681   30.2167   32.7768  21.814   23.8252   24.9065   30.4384   33.0011   23.8608   25.6754   26.8706   32.5001   35.0918                                                                                            40 post tap FFE: 8 fixed+ 8 banks of 4 floating up to 60UI
               0                   0.32                 0.43                0                   0.21                 0.43         4 pre-tap
                                           cbl                                                       pcb
                                     Host Type, Intrapair Skew in UI, Bump-Bump Loss in dB

                          Ch COM         with MLSE        Min of COM_target       MLSE benefit if 1dB0.75dB



                               IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                7

## Page 8

C2M Channel Analysis with MLSE – All
conditions
             C2M channneels with Pkg A and Pkg B variations
   7                                                                                                          Includes:
                                                                                                    Packages A and B
                                                                                                  Host side: 8mm - 45 mm
   6                                                                                   Module side: 4mm – 12 mm
                                                                                                                                                  all Skew versions of channels :
   5                                                                           No skew, Max_tolerable and excessive,


   4
dB                                                                                                  Ref Serdes (with MLSE, max benefit capped at 0.75dB):
COM,                                                                                                        TX:
   3                                                                                               A_v: 0.413V with Rd =50 Ohm
                                                                                          4 pre-tap
   2                                                                                                    CTLE:
                                                                                    gDC =-10 dB; gDC_HP = -4 dB
                                                                                                       RX:
   1                                                                                       1 Tap DFE
                                                                                          40 post tap FFE: 8 fixed+ 8 banks of 4 floating up to 60UI
   0                                                                                       4 pre-tap
     10.00              15.00              20.00              25.00              30.00              35.00              40.00
                                      Bump_Bump Loss, dB
                                   COM_target       COM_orig       PCB        cable

                                     Observation: CTLE is adopting to lower range of capability. gDC : upto -7 dB


                            IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                8

## Page 9

C2M Channel Analysis w MLSE – all conditions
  for channels >30 dB
   8                                                                   C2M channneels with Pkg A and Pkg B
                                                                                                                             variations   7
                                                                                                                                     7
   6
                                                                                                                                     6
   5dB                                                                                                                                  5
in 4                                                                                      dB 4
COM                                                                                                                                  3   3                                                                                                                                                                           COM,
                                                                                                                                     2
   2
                                                                                                                                     1
   1
                                                                                                                                     0
   0                                                                                                                                               10.00    15.00    20.00    25.00    30.00    35.00    40.00
                                                                                                                      Bump_Bump Loss, dB

                                                                                                                                                                                      COM_target           COM_orig          PCB             cable              30.0106 30.3043 30.8649 31.4135 31.8431 32.7115 33.7736 30.1913 30.5772 30.7856 31.2222 31.633 32.2469 32.6456 33.3227 34.1958 30.1983 30.3946 30.7687 31.166 31.6982 32.759 33.6927 30.0142 30.3326 30.4656 30.6924 31.3258 31.5153 31.6782 32.1558 32.3862 32.6441 33.0695 33.6259 34.7286 35.5994
                 0.32                         0.43                          0.21                                  0.43
                                        cbl                                                          pcb                        This type of ref. Serdes is covering up
                                        Host Type, Intrapair Skew in UI, Bump-Bump Loss in dB                        to 32 dB of cabled host channels and
                            Ch COM         with MLSE        Min of COM_target       MLSE benefit if 1dB0.75dB                                                               up to 34 dB of PCB host channels





                                 IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                9

## Page 10

Ref Serdes without MLSE:Conclusions
                                                                                                        TX:
                                                                                                  A_v: 0.45V with Rd =50 Ohm
                                                                                       4 pre-tap

                                                                                  gDC =-10 dB; gDC_HP = -4 dB• For varying package conditions and max feasible         CTLE:
  system intrapair skew conditions, the same                  RX:1 Tap DFE
                                                                                       40 post tap FFE: 8 fixed+ 8 banks of 4 floating up to 80UI  reference Serdes can support:                                    4 pre-tap
     • Cabled_host channels up to 32 dB
     • PCB_host channels up to 34 dB
                                                                                                  Ref Serdes (with MLSE, max benefit capped at 0.75dB):
                                                                                                        TX:
                                                                                               A_v: 0.413V with Rd =50 Ohm
                                                                                       4 pre-tap• Recommend C2M Electrical Interfaces target max
                                                                                                     CTLE:  Loss up to 34dB.                                                                                  gDC =-10 dB; gDC_HP = -4 dB
                                                                                                    RX:• There is room for further simplification of Ref. Rx or
  additional noise margins based on future work – like        140TappostDFEtap FFE: 8 fixed+ 8 banks of 4 floating up to 60UI
  the implementation of MMSE algorithms etc..                 4 pre-tap





                           IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                               10

## Page 11

Backup





                           IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                               11

## Page 12

COM Configuration
file with Package B





                             IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                         12

## Page 13

COM Configuration
file with Package A





                             IEEE 802.3dj Interim Meetings , Jan 22 - 25, 2024                                         13

# 224G - CR/KR Channel Analysis

## Page 1

224G – CR/KR Channel
Analysis

- keeping up with updates from draft specification and COM




July 2024
Upen Reddy Kareti, Cisco Systems Inc.


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               1

## Page 2

CR/KR Channel Analysis - Setup


Phase 1 evaluations
•  COM tool version: 4.6 Beta 2.
•     All channels that were contributed to 802.3dj project for CR/KR interfaces.
       o    Includes PCB-host and Cabled-host channels
       o   Most CR channels are PCB host channels
       o   Most KR channels are Cabled Host channels
       o    Except Megha Shanbhag contributed channels have all combinations
•   Base configuration for simulation and test Configs Include:
           •   Both types of packages ( Type A and Type B)
                 o    But presenting here only with Package B
           •    Mixing of Package types for Package variations
                 o     Transmitter package trace lengths – 8 mm to 45 mm
                 o     Receiver package trace lengths – 8 mm to 45 mm
                 o     Presenting only Package B length variations – 36 combinations
           •   Cover all CR/KR channels contributed to IEEE C2M interface
                 o    Added skew variations by max tolerable skew for all channels ( Identifying basic skew profiles in freq. domain slide 13 of kareti_3dj_02_2401.pdf – actual                              step by step procedure is not shared)
                 o    Impedance variations
                 o    Temperature variations
           •    Receiver
                 o   Num of RX FFE pre-cursors : 6
                 o   Num of RX FFE fixed post cursors : 200; 8 to 16
                 o    Number of banks of floating up to 60 UI -100 UI: 1 to 3
                 o     Input Reference Noise (ETA_0) levels (V2/GHz) : 1e-8
           •   NEXT Voltage levels
                 o    A_ne = A_V



                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               2

## Page 3

Reference Receiver Options





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               3

## Page 4

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                    CR/KR                                                                                                                   Config: 1 - Intended for finding High side book-end
                                                                                                                                               Ref. Receiver solution
                                                                                                                                        Receiver
                                                                                                                                            Num of RX FFE pre-cursors : 6
                                                                                                                                            Num of RX FFE fixed post cursors : 200
                                                                                                       *Max Tolerable Skew cases included but separated the
                                                                                                                                                                  stats.



                                                                          1 tap DFE (No MLSE)
                                                                                      Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                           <=24          0    24-32            0      32-40           968     >40            3883
                                                                       Skew_Added Skew_0 Skew_Added Skew_0     Skew_Added Skew_0      Skew_Added Skew_0
                                                                               0        0         0           0         431        537         2427        1456
                                                                        MLSE - No Limit Placed
                                                                                           Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                                <=24          0   24-32            0     32-40               24       >40             1614
                                                                            Skew_Added Skew_0 Skew_Added  Skew_0    Skew_Added   Skew_0        Skew_Added  Skew_0
                                                                                    0        0         0           0           3            21            942         672
                                                                     Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 11 out of 153
    Total#cases    11190       9308         1882       1712     9478
                                                                          MLSE with max benefit limted to 1 dB   Cases <40 dB    6837     Cabled Host    PCB Host     CR      KR
                                                                                           Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                              <=24       0       24-32        0        32-40        146       >40           2685
                                                                        Skew_Added Skew_0 Skew_Added   Skew_0  Skew_Added    Skew_0      Skew_AddedSkew_0
                                                                                0        0         0          0         55          91           1652       1033
                                                                    Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 22
                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               4

## Page 5

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                    CR/KR                                                                                                                   Config: 2
                                                                                                                                        Receiver
                                                                                                                                            Num of RX FFE pre-cursors : 6
                                                                                                                                            Num of RX FFE fixed post cursors : 16
                                                                                                                                            Number of banks of floating up to 60 UI: 1

                                                                                                       *Max Tolerable Skew cases included but separated the
                                                                                                                                                                  stats.


                                                                         1 tap DFE (No MLSE)
                                                                                    Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                         <=24            10   24-32          359    32-40             4185    >40           4168
                                                                      Skew_Added   Skew_0 Skew_AddedSkew_0    Skew_Added    Skew_0     Skew_AddedSkew_0
                                                                               1         9       187       172         2166        2019       2617       1551
                                                                   MLSE - No Limit Placed
                                                                                    Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                         <=24             3    24-32           7    32-40             150                                                                                                                                             >40             2546
                                                                                                                                       Skew_Added    Skew_0                                                                      Skew_Added    Skew_0 Skew_Added  Skew_0  Skew_Added    Skew_0
                                                                               1          2         7         0          74          76           1537       1009
                                                               MLSE with max benefit limited to 1 dB
     Total#cases    11094       9222         1872       1656     9438    Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
    Cases <40 dB    6926     Cabled Host    PCB Host     CR      KR    <=24            3    24-32           29    32-40           944     >40             3821
                                                                   Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added    Skew_0
                                                                           1          2         29         0         506        438          2377       1444

                                                                  Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 99


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               5

## Page 6

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps
                  CR/KR
                                                                                                                                              Config: 3
                                                                                                                                        Receiver
                                                                                                                                            Num of RX FFE pre-cursors : 6
                                                                                                                                            Num of RX FFE fixed post cursors : 8
                                                                                                                                            Number of banks of floating up to 80 UI: 2

                                                                                                       *Max Tolerable Skew cases included but separated the
                                                                                                                                                                  stats.


                                                                          1 tap DFE (No MLSE)
                                                                                      Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                                                                                             >40            4067                                                                           <=24             7    24-32           230   32-40          3738
                                                                       Skew_Added   Skew_0   Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added Skew_0
                                                                                1          6         138        92        1991       1747       2552       1515
                                                                    MLSE - No Limit Placed
                                                                                      Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                           <=24             0    24-32            0    32-40           127    >40            2315
                                                                       Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added  Skew_0
                                                                                0          0          0          0         74         53         1396        919

                                                                    MLSE with max benefit limited to 1 dB
      Total#cases    10926       9054         1872       1656     9270      Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
     Cases <40 dB    6859     Cabled Host    PCB Host     CR      KR      <=24             1    24-32            5    32-40           790    >40             3628
                                                                       Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added  Skew_0
                                                                                1          0          5          0         434        356        2254       1374
                                                                     Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 80


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               6

## Page 7

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                                                                                                                                              Config: 4                   CR/KR
                                                                                                                                        Receiver
                                                                                                                                            Num of RX FFE pre-cursors : 6
                                                                                                                                            Num of RX FFE fixed post cursors : 8
                                                                                                                                            Number of banks of floating up to 80 UI: 3

                                                                                                       *Max Tolerable Skew cases included but separated the
                                                                                                                                                                  stats.


                                                                          1 tap DFE (No MLSE)
                                                                                     Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                          <=24             5    24-32           153   32-40          3215    >40            4065
                                                                       Skew_Added   Skew_0   Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added Skew_0
                                                                                1          4         105        48        1677       1538        2550       1515
                                                                    MLSE - No Limit Placed
                                                                                     Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                          <=24             0    24-32            0     32-40            76     >40            2211
                                                                       Skew_Added  Skew_0  Skew_Added   Skew_0   Skew_Added  Skew_0    Skew_Added Skew_0
                                                                                0          0          0          0         37         39         1323       888

                                                                    MLSE with max benefit limited to 1 dB
     Total#cases    10926       9054         1872       1656     9270      Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
    Cases <40 dB    6859     Cabled Host    PCB Host     CR      KR      <=24             0    24-32            0    32-40           587    >40            3522
                                                                       Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added Skew_0
                                                                                0          0          0          0         296        291        2174       1348

                                                                       Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 47


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               7

## Page 8

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                                                                                                                                            Config: 5
                    CR/KR                                                                                                                                      Receiver
                                                                                                                                           Num of RX FFE pre-cursors : 6
                                                                                                                                           Num of RX FFE fixed post cursors : 8
                                                                                                                                           Number of banks of floating up to 100 UI: 3

                                                                                                      *Max Tolerable Skew cases included but separated the
                                                                                                                                                                stats.


                                                                          1 tap DFE (No MLSE)
                                                                                      Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                                                                                             >40            3910                                                                           <=24             5    24-32           116   32-40          2707
                                                                       Skew_Added   Skew_0   Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added Skew_0
                                                                                1          4         94         22        1459       1248       2454       1456
                                                                    MLSE - No Limit Placed
                                                                                       Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                           <=24            0    24-32            0    32-40           63     >40             1886
                                                                        Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added  Skew_0
                                                                                 0          0          0          0         31         32         1126        760
                                                                     Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 8 out of 151
     Total#cases    10678       8832         1846       1630     9048                                                                     MLSE with max benefit limited to 1 dB
    Cases <40 dB    6735     Cabled Host    PCB Host     CR      KR                                                                                       Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                            <=24            0    24-32            0    32-40           440    >40            3164
                                                                        Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added  Skew_0
                                                                                 0          0          0          0         229        211        1946       1218
                                                                     Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 38

                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               8

## Page 9

Ref.RX comparison with Max MLSE Benefit limited to 1 B





Filter Settings
- Pkg_type: (BB)
                                                             802.3 dj Plenary Meetings , July 15th-19th, 2024                                               9

## Page 10

Reference Receiver Options Summary

• Config1 is only used for to high side book-end solution for Ref.
 Receiver
• Config 5 seems to be a solution for consideration
• Observations:
   Present COM code is reporting floating point location(s) are misaligned with
      positions in tap values field
      o When 1 bank is used 8 taps misalignment is observed
      o When 2 or 3 banks are used 16 taps misalignment is observed
      o E.g., when 100 UI span is used in Config 5 with 3 floating banks, floating taps are only up
           to max 84 UI (farthest 3rd bank was in positions 78-81 UI.
      o COM fixed these in code version 4.6 beta 4 and is used for Phase 2 evaluations


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             10

## Page 11

Floating Tap locations and Max
values





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             11

## Page 12

Floating tap Locations for each Ref, RX Type





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             12

## Page 13

Bank Max Value





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             13

## Page 14

Bank Location - Max Value table





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             14

## Page 15

Bank Location - Max Value table – config 5
                                                                                                                    Config: 5
                                                                                                               Receiver
                                                                                                                    Num of RX FFE pre-cursors : 6
                                                                                                                    Num of RX FFE fixed post cursors : 8
                                                                                                                    Number of banks of floating up to 100 UI: 3
                                                                                                                    Number of taps in each bank 4
                                                                                    *Max Tolerable Skew cases included but separated the
                                                                                                                                    stats.

    Channels < 40 dB and passing 3dB COM.       Channels < 40 dB and failing 3dB COM.





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             15

## Page 16

Package Combinations
- Class A and Class B





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             16

## Page 17

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                                                                                                                                            Config: 5                   CR/KR                                    Package Combination: BB    Receiver
                                                                                                                                           Num of RX FFE pre-cursors : 6
                                                                                                                                           Num of RX FFE fixed post cursors : 8
                                                                                                                                           Number of banks of floating up to 100 UI: 3

                                                                                                      *Max Tolerable Skew cases included but separated the
                                                                                                                                                                stats.


                                                                          1 tap DFE (No MLSE)
                                                                                      Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                                                                                             >40            3910                                                                           <=24             5    24-32           116   32-40          2707
                                                                       Skew_Added   Skew_0   Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added Skew_0
                                                                                1          4         94         22        1459       1248       2454       1456
                                                                    MLSE - No Limit Placed
                                                                                       Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                           <=24            0    24-32            0    32-40           63     >40             1886
                                                                        Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added  Skew_0
                                                                                 0          0          0          0         31         32         1126        760

                                                                     MLSE with max benefit limited to 1 dB
                                                                                       Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644     Total#cases    10678       8832         1846       1630     9048
                                                                            <=24            0    24-32            0    32-40           440    >40            3164    Cases <40 dB    6735     Cabled Host    PCB Host     CR      KR
                                                                        Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added  Skew_0
                                                                                 0          0          0          0         229        211        1946       1218

                                                                     Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 47


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             17

## Page 18

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                    CR/KR                                   Package Combination: AA   Config:Receiver5
                                                                                                                                           Num of RX FFE pre-cursors : 6
                                                                                                                                           Num of RX FFE fixed post cursors : 8
                                                                                                                                           Number of banks of floating up to 100 UI: 3

                                                                                                      *Max Tolerable Skew cases included but separated the
                                                                                                                                                                stats.


                                                                       1 tap DFE (No MLSE)
                                                                                  Loss Range /number of COM failures -- Loss Range: 20.0305 : 51.4992
                                                                        <=24            3    24-32           33    32-40         1980    >40             1854
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             3          0         33         0        1139       841         1272       582
                                                                 MLSE - No Limit Placed
                                                                                   Loss Range /number of COM failures -- Loss Range: 20.0305 : 51.4992
                                                                        <=24            0    24-32           0    32-40           39     >40             738
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             0         0         0         0         13        26          456        282

                                                                 MLSE with max benefit limited to 1 dB
 Total#cases    10745       8888         1857         1641       9104     Loss Range /number of COM failures -- Loss Range: 20.0305 : 51.4992
Cases <40 dB    8842     Cabled Host    PCB Host        CR        KR      <=24            0    24-32           0    32-40          295    >40             1330
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             0         0         0         0        147       148         879        451
                                                                     Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 28


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             18

## Page 19

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                                                  Package Combination: AB    Config:Receiver5                     CR/KR
                                                                                                                                           Num of RX FFE pre-cursors : 6
                                                                                                                                           Num of RX FFE fixed post cursors : 8
                                                                                                                                           Number of banks of floating up to 100 UI: 3

                                                                                                      *Max Tolerable Skew cases included but separated the
                                                                                                                                                                stats.


                                                                       1 tap DFE (No MLSE)
                                                                                  Loss Range /number of COM failures -- Loss Range: 20.8977 : 53.3318
                                                                        <=24            1    24-32           48    32-40         2024    >40             2851
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added   Skew_0
                                                                             1          0         48         0        1179       845         1860       991
                                                                 MLSE - No Limit Placed
                                                                                  Loss Range /number of COM failures -- Loss Range: 20.8977 : 53.3318
                                                                        <=24            0    24-32           0    32-40           43     >40             1128
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             0         0         0         0         19        24          694        434

                                                                 MLSE with max benefit limited to 1 dB
                                                                                   Loss Range /number of COM failures -- Loss Range: 20.8977 : 53.3318       Total#cases    10736       8880         1856       1640     9096
                                                                        <=24            0    24-32           0    32-40          288    >40             2063      Cases <40 dB    7789     Cabled Host    PCB Host     CR      KR                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             0         0         0         0        151       137         1318       745
                                                                     Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 25


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             19

## Page 20

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                                                                                                                                            Config: 5                   CR/KR                                                  Package Combination: BA   Receiver
                                                                                                                                           Num of RX FFE pre-cursors : 6
                                                                                                                                           Num of RX FFE fixed post cursors : 8
                                                                                                                                           Number of banks of floating up to 100 UI: 3

                                                                                                      *Max Tolerable Skew cases included but separated the
                                                                                                                                                                stats.


                                                                          1 tap DFE (No MLSE)
                                                                                      Loss Range /number of COM failures -- Loss Range: 20.9001 : 53.3318
                                                                           <=24             0    24-32           13    32-40          1931    >40             2819
                                                                       Skew_Added   Skew_0   Skew_Added  Skew_0   Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                                0          0         13         0        1030       901         1827       992
                                                                 MLSE - No Limit Placed
                                                                                   Loss Range /number of COM failures -- Loss Range: 20.9001 : 53.3318
                                                                        <=24            0    24-32           0    32-40           50     >40             1108
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             0         0         0         0         24        26          680        428

                                                                 MLSE with max benefit limited to 1 dB
     Total#cases    10736       8880         1856       1640     9096       Loss Range /number of COM failures -- Loss Range: 20.9001 : 53.3318
    Cases <40 dB    7789     Cabled Host    PCB Host     CR      KR       <=24            0    24-32           0    32-40          318    >40             2005
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             0         0         0         0        166       152         1263       742
                                                                     Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 25


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             20

## Page 21

Package class combination comparison for Ref. RX with Config 5 with
   MLSE benefit limited to max 1 dB





Filter Settings
- RX type: (Type5_8fixed3banks100)
                                                             802.3 dj Plenary Meetings , July 15th-19th, 2024                                             21

## Page 22

Package Combinations Summary
- Class A and Class B
• Package Combinations of Class B with Class B ( TX -> RX) seems to
  create most stress cases when multiple package trace lengths are
 considered
• Going forward we may be able to limit our focus on Package
 combination ( TX ->RX) BB.





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             22

## Page 23

Updates based on Draft 1.0 Comment
resolutions
Phase 2 Evaluations
• Consider updates from Comment resolution
   RDr and RDt  set to 46.25 ohms
   SNDR set to 33.5 dB
    F_r set to 0.55 *fbaud
    A_fe and A_ne set to 0.45v

• Focus on Config 5 from Phase 1 with TX->RX package combination : BB
• Use updated COM version 4.6 beta 4 which fixes
     Sampling point adaptation improvements
     Reporting of RXFFE Floating tap bank location
     Appropriate selection of Package length and voltages from TX and RX packages




                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             23

## Page 24

CR/KR Channel Analysis – Ethernet data rate -212.5 Gbps

                                                                                                                                                                Config: 5 with Package Combination: BB                   CR/KR                                                                    CR/KR
                                                                                                                                                         Receiver
                                                                                                                                                             Num of RX FFE pre-cursors : 6
                                                                                                                                                             Num of RX FFE fixed post cursors : 8
                                                                                                                                                             Number of banks of floating up to
                                                                                                                                              100 UI: 3

                                                                                                                     *Max Tolerable Skew cases included but separated
                                                                                                                                                        the stats.





MLSE - No Limit Placed                                                             MLSE with max benefit limited to 1 dB
Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644                                 Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
<=24           0    24-32           0    32-40           66    >40             1753     <=24           1    24-32           2    32-40          428     >40             3056
Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added Skew_0   Skew_Added   Skew_0    Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added Skew_0    Skew_Added   Skew_0
     0         0         0         0         32        34         1055        698          1         0         2         0        247       181         1894       1162
                                                                               Number unique channels (No skew added) failed COM 3 dB with loss <=40dB : 38
                                                                                                   Total#cases    10678       8832         1846       1630     9048
                                                                                            Cases <40 dB    6735     Cabled Host    PCB Host     CR      KR
                                                               802.3 dj Plenary Meetings , July 15th-19th, 2024                                             24

## Page 25

Failed channels and their characteristics





                                                          Only Partial tables displayed





                                                                   •  Difficult to eliminate channels from failed channel list,
                                                   based characteristics alone - like ICN, FOM_ILD and / or
                                                   ERL

                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             25

## Page 26

Floating Tap locations and Max
values for Phase 2 Evaluations





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             26

## Page 27

RX FFE Floating tap Bank(s) details





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             27

## Page 28

Phase 2 evaluation Summary


• Compared to Phase 1 evaluations
     Overall improved w.r.t number channels passing
    Short channel performance deteriorated while long channel performance improved
    In Loss range from 35-40 dB required improvement in COM is more than present MLSE can provide, even when no
        limited is placed
     Difficult to eliminate channels from failed channel list, based on ICN, FOM_ILD and / or ERL.
    For further improvement - we may need to Consider more reasonable option for MLSE implementation penalty
        (other than arbitrary MLSE limit like 1 dB) and possibility of increasing number of overall RXFFE post taps keeping in
       mind even with 200 fixed RXFFE taps some cases fail.





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             28

## Page 29

Backup





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             29

## Page 30

Sample COM Configuration Table –Phase 1


Table 93A-1 parameters                                                                                                       I/O control                                              Table 93A–3 parameters                                                                          SAVE_CONFIG2MAT                0
      Parameter                                    Setting                            Units      Information                 DIAGNOSTICS                1                logical             Parameter                   Setting                       Units                  Information                  Receiver testing
          f_b                                     106.25                      GBd                            DISPLAY_WINDOW              1                logical     package_tl_gamma0_a1_a2    [5e-4 0.00065 0.0003]                                                           RX_CALIBRATION                 0                          logical
        f_min                                      0.05                        GHz                               CSV_REPORT                1                logical            package_tl_tau              0.006141                ns/mm                                          Sigma BBN step                 5.00E-03                V
        Delta_f                                     0.01                        GHz                                  RESULT_DIR       .\results\CRKR_BB_{date}\                   package_Z_c         [92 92 ; 70100]70; 80 80; 100          Ohm                                            ICN parameters
        C_d                      [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]           nF          [TX RX]                  SAVE_FIGURES               0                logical              z_p (TX)          1[ 81 241 ;300.5450.5; 1 0.51 10.51; 1]        mm                   [test cases to run]                      f_v                        0.278                    Fb
          L_s                             [0.13 0.15 0.14; 0.13 0.15 0.14 ]              nH          [TX RX]                        Port Order                       [ 1 3 2 4 ]                            z_p (NEXT)         1[ 81 241 ;300.5450.5; 1 0.51 10.51; 1]        mm                       [test cases]                             f_f                        0.278                    Fb
        C_b                                    [0.3e-4 0.3e-4 ]                       nF          [TX RX]                  RUNTAG            CRKR_BB_eval_                         z_p (FEXT)         1[ 81 241 ;300.5450.5; 1 0.51 10.51; 1]        mm                       [test cases]                        f_n                        0.278                    Fb

        R_0                                  5.00E+01                  Ohm                                                                                                                                                                                                             logical              z_p (RX)          1[ 81 241 ;300.5450.5; 1 0.51 10.51; 1]        mm                       [test cases]                        f_2                       61.625                 GHz                                                                                                   COM_CONTRIBUTION             1
        R_d                                                      [ 50 50 ]                   Ohm         [TX RX]                                                                             C_p                   [0.4e-4 0.4e-4]                  nF                        [test cases]                        A_ft                       0.450                  V
    PKG_NAME                 PKG_HiR_CLASSB  PKG_HiR_CLASSB                         TX RX               TDR and ERL options                                               Operational                                                                                             A_nt                       0.450                  V
        A_v                                     0.413                        V                                   TDR                    1                logical         ERL Pass threshold               10                      dB
         A_fe                                     0.413                        V                                       ERL                    1                logical      COM Pass threshold               3                       db                                              Parameter                     Setting
       A_ne                                     0.608                        V                                  ERL_ONLY                 0               ns              DER_0                   2.00E-04                                                              board_tl_gamma0_a1_a2     [0 6.44084e-4 3.6036e-05]    1.4 db/in @ 53.125G
      z_p select            [1 2 3 4 5 246 7258 9261027112812291330143115321633173418351936]20 21 22 23                                         TR_TDR                   0.01                                   T_r                    0.00400                       ns                                                  board_tl_tau                 5.790E-03              ns/mm
           L                                    4                                                      N                   4000              logical            FORCE_TR                   1                              logical                                              board_Z_c                   100               Ohm
     M                                    32                                                                 TDR_Butterworth              1                           PMD_type                 C2C                                                                        z_bp (TX)                    32             mm
       filter and Eq                                                                                                             beta_x                   0                       EW                     1                                                                        z_bp (NEXT)                   32             mm
           f_r                                       0.58                              *fb                                       rho_x                   0.618                           MLSE                     3                              logical                                            z_bp (FEXT)                   32             mm
           c(0)                                       0.55                                     min                  TDR_W_TXPKG               0                UI                ts_anchor                   1                                                                         z_bp (RX)                    32             mm
           c(-1)                                   0                                         [min:step:max]                   N_bx                   20                           sample_adjustment                    [ -32 32 ]                                                                     C_0                        [0.2e-4 0]                  nF
           c(-2)                                   0                                         [min:step:max]                   fixture delay time                     [ 0 0 ]                                 Local Search                  0                                                                        C_1                        [0.2e-4 0]                  nF
           c(-3)                                   0                                         [min:step:max]               Tukey_Window               1                                         Filter: Rx FFE                                                                                                      Include PCB                   0                          logical
                                                                                                                                                                                                                                                                                                                          Seletions (rectangle,
           c(-4)                                   0                                         [min:step:max]                   Noise, jitter                                   UI             ffe_pre_tap_len                6                           UI                                              gaussian,dual_rayleigh,trian
                                                                                                                                                                                                                                                                                                                                                gle
           c(1)                                   0                                         [min:step:max]                   sigma_RJ                   0.01              UI             ffe_post_tap_len                8                           UI                                      Histogram_Window_Weight           gaussian                   selection
       N_b                                   1                                UI                                A_DD                    0.02          V^2/GHz         ffe_pre_tap1_max               1                       (normalized)                                            Qr                         0.02                      UI
      b_max(1)                                 1                                            As/dffe1                        eta_0                  1.00E-08          dB           ffe_post_tap1_max               1                       (normalized)
    b_max(2..N_b)                                    0.3                                        As/dfe2..N_b                  SNR_TX                  33                             ffe_tapn_max                 1                       (normalized)
       b_min(1)                                 0                                            As/dffe1                   R_LM                    0.95                      FFE_OPT_METHOD          MMSE                                      FV-LMS or MMSE
    b_min(2..N_b)                                    -0.15                              S       As/dfe2..N_b                                                                         num_ui_RXFF_noise             1024
       g_DC                                              [0]                          dB      [min:step:max]                             Batch control options                          RXFFE FLOAT CTL           FOM                                FOM o ISI
           f_z                                      42.50                        GHz                              BATCH_RUN                1                logical          Floating Tap Control
                                                                                                                                                               ..\Channels\IEEE
         f_p1                                     42.50                        GHz                               CHANNEL_DIR      channels\All_KRCR_skew4s                    N_bg                     3          0 1 2 or 3 groups
                                                                                                                                                         tds_channels\
         f_p2                                    106.25                       GHz                                                                                              N_bf                     4            taps per group
      g_DC_HP                                        [-10:1:0]                                     [min:step:max]                                                                               N_f                     100          UI span for floating taps
       f_HP_PZ                                1.328125                      GHz                                                                                     bmaxg                       0.2        max DFE value for floating taps
     Butterworth                                1                                    logical      include in fr                                                                          B_float_RSS_MAX                1             rss tail tap limit
                                                                                                                                        baseline                                                            N_tail_start                  25             (UI) start of tail taps limit

                                                  COM tool version: 4.6 Beta 2
                                                      802.3 dj Plenary Meetings , July 15th-19th, 2024                                             30

## Page 31

Host Package Test Cases – phase 1

                                                      .START                                                                            PKG_LowR_CLASSA                                                              [2.44 5.7] db
                                               Table 93A–3 parameters
                                                  Parameter                                                                                                   Setting                                                                             Units                          Information
                                          package_tl_gamma0_a1_a2                                                                                                                [ 0.0005 0.00089 0.0002 ]
                                                    package_tl_tau                                                                                     0.006141                                                        ns/mm
                                                  package_Z_c                                                                                    [87.5 87.5 ; 95 95 ; 100 100; 100 100]                                         Ohm
                                                 R_d                                                                                                                                           [ 50 50 ]                                                  Ohm                             [TX RX]
                                                                                                        [8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8
                                                    z_p (TX)                                  1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0       mm                                [test cases]
                                                                                                                  0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
                                                                                                        [8 8 8 8 8 8 15 15 15 15 15 15 24 24 24 24 24 24 30 30 30 30 30 30 40 40 40 40 40 40 45 45 45 45 45 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8
                                                   z_p (NEXT)                                1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0       mm                                [test cases]
                                                                                                                  0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
                                                                                                        [8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8
                                                   z_p (FEXT)                                 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0       mm                                [test cases]
                                                                                                                  0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
                                                                                                        [8 8 8 8 8 8 15 15 15 15 15 15 24 24 24 24 24 24 30 30 30 30 30 30 40 40 40 40 40 40 45 45 45 45 45 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8
                                                    z_p (RX)                                  1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0       mm                                [test cases]
                                                                                                                  0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
                                                  C_p                                                                                                    [0.4e-4 0.4e-4]                                                                  nF                              [TX RX]
                                                                                                [0.4049 0.4065                                                                                                         0.4114                                                                                                               0.4132                                                                                                                     0.4173                                                                                                                            0.4192                                                                                                                                  0.4049                                                                                                                                         0.4065                                                                                                                                               0.4114                                                                                                                                                     0.4132                                                                                                                                                            0.4173                                                                                                                                                                  0.4192                                                                                                                                                                         0.4049                                                                                                                                                                               0.4065                                                                                                                                                                                     0.4114                                                                                                                                                                                            0.4132                                                                                                                                                                                                  0.4173                                                                                                                                                                                                        0.4192 0.4049 0.4065           V                            Vf=0.400                                                   A_v                                                                                                        0.4114                                                                                                              0.4132                                                                                                                     0.4173                                                                                                                           0.4192                                                                                                                                  0.4049                                                                                                                                        0.4065                                                                                                                                              0.4114                                                                                                                                                     0.4132                                                                                                                                                           0.4173                                                                                                                                                                  0.4192                                                                                                                                                                        0.4049                                                                                                                                                                              0.4065                                                                                                                                                                                     0.4114                                                                                                                                                                                           0.4132                                                                                                                                                                                                 0.4173                                                                                                                                                                                                                  0.4192]
                                                                                                [0.4049 0.4065                                                                                                         0.4114                                                                                                               0.4132                                                                                                                     0.4173                                                                                                                            0.4192                                                                                                                                  0.4049                                                                                                                                         0.4065                                                                                                                                               0.4114                                                                                                                                                     0.4132                                                                                                                                                            0.4173                                                                                                                                                                  0.4192                                                                                                                                                                         0.4049                                                                                                                                                                               0.4065                                                                                                                                                                                     0.4114                                                                                                                                                                                            0.4132                                                                                                                                                                                                  0.4173                                                                                                                                                                                                        0.4192 0.4049 0.4065           V                            Vf=0.399                                                      A_fe                                                                                                        0.4114                                                                                                              0.4132                                                                                                                     0.4173                                                                                                                           0.4192                                                                                                                                  0.4049                                                                                                                                        0.4065                                                                                                                                              0.4114                                                                                                                                                     0.4132                                                                                                                                                           0.4173                                                                                                                                                                  0.4192                                                                                                                                                                        0.4049                                                                                                                                                                              0.4065                                                                                                                                                                                     0.4114                                                                                                                                                                                           0.4132                                                                                                                                                                                                 0.4173                                                                                                                                                                                                                  0.4192]
                                                                                                [0.4049 0.4049                                                                                                         0.4049                                                                                                               0.4049                                                                                                                     0.4049                                                                                                                            0.4049                                                                                                                                  0.4065                                                                                                                                         0.4065                                                                                                                                               0.4065                                                                                                                                                     0.4065                                                                                                                                                            0.4065                                                                                                                                                                  0.4065                                                                                                                                                                         0.4114                                                                                                                                                                               0.4114                                                                                                                                                                                     0.4114                                                                                                                                                                                            0.4114                                                                                                                                                                                                  0.4114                                                                                                                                                                                                        0.4114 0.4132 0.4132           V                            Vf=0.400                                                A_ne                                                                                                        0.4132                                                                                                              0.4132                                                                                                                     0.4132                                                                                                                           0.4132                                                                                                                                  0.4173                                                                                                                                        0.4173                                                                                                                                              0.4173                                                                                                                                                     0.4173                                                                                                                                                           0.4173                                                                                                                                                                  0.4173                                                                                                                                                                        0.4192                                                                                                                                                                              0.4192                                                                                                                                                                                     0.4192                                                                                                                                                                                           0.4192                                                                                                                                                                                                 0.4192                                                                                                                                                                                                                  0.4192]
                                                  .END

                                                      .START                                                                                PKG_HiR_CLASSB                                                                  [2.8 5.6 6.7 9.4] db
                                               Table 93A–3 parameters
                                                  Parameter                                                                                                   Setting                                                                             Units                          Information
                                          package_tl_gamma0_a1_a2                                                                                                               [ 0.0005 0.00065 0.000293 ]
                                                    package_tl_tau                                                                                     0.006141                                                        ns/mm
                                                  package_Z_c                                                                                      [87.5 87.5 ; 95 95 ; 100 100; 78 78]                                          Ohm
                                                 R_d                                                                                                                                           [ 50 50 ]                                                  Ohm                             [TX RX]
                                                                                                       [8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                                                    z_p (TX)                            2 2 2 2 2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3       mm                                [test cases]
                                                                                                                1.3;1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5]

                                                                                                       [8 8 8 8 8 8 15 15 15 15 15 15 24 24 24 24 24 24 30 30 30 30 30 30 40 40 40 40 40 40 45 45 45 45 45 45;2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                                                   z_p (NEXT)                           2 2 2 2 2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3       mm                                [test cases]
                                                                                                                1.3;1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5]

                                                                                                       [8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                                                   z_p (FEXT)                           2 2 2 2 2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3       mm                                [test cases]
                                                                                                                1.3;1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5]

                                                                                                       [8 8 8 8 8 8 15 15 15 15 15 15 24 24 24 24 24 24 30 30 30 30 30 30 40 40 40 40 40 40 45 45 45 45 45 45;2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                                                    z_p (RX)                            2 2 2 2 2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3       mm                                [test cases]
                                                                                                                1.3;1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5]
                                                  C_p                                                                                                    [0.4e-4 0.4e-4]                                                                  nF                              [TX RX]
                                                                                                [0.4049 0.4065                                                                                                         0.4114                                                                                                               0.4132                                                                                                                     0.4173                                                                                                                            0.4192                                                                                                                                  0.4049                                                                                                                                         0.4065                                                                                                                                               0.4114                                                                                                                                                     0.4132                                                                                                                                                            0.4173                                                                                                                                                                  0.4192                                                                                                                                                                         0.4049                                                                                                                                                                               0.4065                                                                                                                                                                                     0.4114                                                                                                                                                                                            0.4132                                                                                                                                                                                                  0.4173                                                                                                                                                                                                        0.4192 0.4049 0.4065           V                            Vf=0.400                                                   A_v                                                                                                        0.4114                                                                                                              0.4132                                                                                                                     0.4173                                                                                                                           0.4192                                                                                                                                  0.4049                                                                                                                                        0.4065                                                                                                                                              0.4114                                                                                                                                                     0.4132                                                                                                                                                           0.4173                                                                                                                                                                  0.4192                                                                                                                                                                        0.4049                                                                                                                                                                              0.4065                                                                                                                                                                                     0.4114                                                                                                                                                                                           0.4132                                                                                                                                                                                                 0.4173                                                                                                                                                                                                                  0.4192]
                                                                                                [0.4049 0.4065                                                                                                         0.4114                                                                                                               0.4132                                                                                                                     0.4173                                                                                                                            0.4192                                                                                                                                  0.4049                                                                                                                                         0.4065                                                                                                                                               0.4114                                                                                                                                                     0.4132                                                                                                                                                            0.4173                                                                                                                                                                  0.4192                                                                                                                                                                         0.4049                                                                                                                                                                               0.4065                                                                                                                                                                                     0.4114                                                                                                                                                                                            0.4132                                                                                                                                                                                                  0.4173                                                                                                                                                                                                        0.4192 0.4049 0.4065           V                            Vf=0.399                                                      A_fe                                                                                                        0.4114                                                                                                              0.4132                                                                                                                     0.4173                                                                                                                           0.4192                                                                                                                                  0.4049                                                                                                                                        0.4065                                                                                                                                              0.4114                                                                                                                                                     0.4132                                                                                                                                                           0.4173                                                                                                                                                                  0.4192                                                                                                                                                                        0.4049                                                                                                                                                                              0.4065                                                                                                                                                                                     0.4114                                                                                                                                                                                           0.4132                                                                                                                                                                                                 0.4173                                                                                                                                                                                                                  0.4192]
                                                                                                [0.4049 0.4049                                                                                                         0.4049                                                                                                               0.4049                                                                                                                     0.4049                                                                                                                            0.4049                                                                                                                                  0.4065                                                                                                                                         0.4065                                                                                                                                               0.4065                                                                                                                                                     0.4065                                                                                                                                                            0.4065                                                                                                                                                                  0.4065                                                                                                                                                                         0.4114                                                                                                                                                                               0.4114                                                                                                                                                                                     0.4114                                                                                                                                                                                            0.4114                                                                                                                                                                                                  0.4114                                                                                                                                                                                                        0.4114 0.4132 0.4132           V                            Vf=0.400                                                A_ne                                                                                                        0.4132                                                                                                              0.4132                                                                                                                     0.4132                                                                                                                           0.4132                                                                                                                                  0.4173                                                                                                                                        0.4173                                                                                                                                              0.4173                                                                                                                                                     0.4173                                                                                                                                                           0.4173                                                                                                                                                                  0.4173                                                                                                                                                                        0.4192                                                                                                                                                                              0.4192                                                                                                                                                                                     0.4192                                                                                                                                                                                           0.4192                                                                                                                                                                                                 0.4192                                                                                                                                                                                                                  0.4192]
                                                  .END

                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             31

## Page 32

Sample COM Configuration Table –Phase 2


                                     Table 93A-1 parameters                                                                               I/O control                                                                      Table 93A–3 parameters                                        SAVE_CONFIG2MAT                0
  Parameter                                    Setting                             Units      Information                DIAGNOSTICS                1                 logical             Parameter                    Setting                       Units                  Information                                            Receiver testing
     f_b                                    106.25                      GBd                           DISPLAY_WINDOW             1                 logical     package_tl_gamma0_a1_a2   [5e-4 0.00065 0.0003]                                                          RX_CALIBRATION                 0                          logical
    f_min                                      0.05                        GHz                               CSV_REPORT                1                 logical           package_tl_tau              0.006141               ns/mm                                          Sigma BBN step                 5.00E-03                V
    Delta_f                                     0.01                        GHz                                  RESULT_DIR       .\results\CRKR_BB_{date}\                   package_Z_c        2 92 ; 70 70; 80 80; 100 10         Ohm                                                                  ICN parameters
    C_d                     [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]          nF          [TX RX]                  SAVE_FIGURES               0                 logical              z_p (TX)                  ; 1 1 1 1; 1 1 1 1 ; 0.5 0        mm                   [test cases to run]                      f_v                        0.278                    Fb
      L_s                            [0.13 0.15 0.14; 0.13 0.15 0.14 ]              nH         [TX RX]                       Port Order                       [ 1 3 2 4 ]                           z_p (NEXT)                ; 1 1 1 1; 1 1 1 1 ; 0.5 0        mm                       [test cases]                             f_f                        0.278                    Fb
    C_b                                    [0.3e-4 0.3e-4 ]                      nF         [TX RX]                  RUNTAG            CRKR_BB_eval_                         z_p (FEXT)                 ; 1 1 1 1; 1 1 1 1 ; 0.5 0        mm                       [test cases]                        f_n                       0.278                    Fb
    R_0                                  5.00E+01                  Ohm                          COM_CONTRIBUTION            1                logical              z_p (RX)                  ; 1 1 1 1; 1 1 1 1 ; 0.5 0        mm                       [test cases]                        f_2                       58.438                GHz
    R_d                                                 [ 46.25 46.25 ]                Ohm        [TX RX]                                                                            C_p                   [0.4e-4 0.4e-4]                  nF                       [test cases]                        A_ft                       0.450                  V
 PKG_NAME                 PKG_HiR_CLASSB  PKG_HiR_CLASSB                        TX RX                            TDR and ERL options                                                          Operational                                                                    A_nt                       0.450                  V
     A_v                                     0.413                        V                                  TDR                    1                 logical         ERL Pass threshold               10                     dB
    A_fe                                     0.413                        V                                       ERL                    1                 logical      COM Pass threshold               3                      db                                             Parameter                     Setting
    A_ne                                    0.608                        V                                  ERL_ONLY                 0               ns              DER_0                   2.00E-04                                                             board_tl_gamma0_a1_a2    [0 6.44084e-4 3.6036e-05]    1.4 db/in @ 53.125G
  z_p select        0 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36]                         TR_TDR                   0.01                                   T_r                    0.00400                      ns                                                 board_tl_tau                 5.790E-03             ns/mm
       L                                    4                                                     N                   4000              logical           FORCE_TR                   1                              logical                                             board_Z_c                   100              Ohm
   M                                    32                                                                TDR_Butterworth              1                           PMD_type                 C2C                                                                       z_bp (TX)                    32             mm
                                                          filter and Eq                                                                    beta_x                   0                       EW                     1                                                                       z_bp (NEXT)                   32             mm
      f_r                                       0.55                              *fb                                      rho_x                   0.618                           MLSE                     3                              logical                                           z_bp (FEXT)                   32             mm
      c(0)                                       0.55                                     min                  TDR_W_TXPKG               0                UI               ts_anchor                   1                                                                        z_bp (RX)                    32             mm
      c(-1)                                   0                                       [min:step:max]                  N_bx                   20                          sample_adjustment                   [ -32 32 ]                                                                    C_0                       [0.2e-4 0]                  nF
      c(-2)                                   0                                       [min:step:max]                  fixture delay time                    [ 0 0 ]                                Local Search                  0                                                                       C_1                       [0.2e-4 0]                  nF
      c(-3)                                   0                                       [min:step:max]              Tukey_Window               1                                                                                           Filter: Rx FFE                                                               Include PCB                   0                          logical
      c(-4)                                   0                                       [min:step:max]                                Noise, jitter                       UI             ffe_pre_tap_len                6                           UI                                                             Seletions (rectangle, gaussian,dual_rayleigh,triangle
      c(1)                                   0                                       [min:step:max]                   sigma_RJ                   0.01              UI            ffe_post_tap_len                8                           UI                                     Histogram_Window_Weight           gaussian                   selection
    N_b                                   1                                UI                                A_DD                    0.02          V^2/GHz        ffe_pre_tap1_max               1                      (normalized)                                           Qr                         0.02                       UI
  b_max(1)                                 1                                           As/dffe1                       eta_0                  1.00E-08          dB          ffe_post_tap1_max               1                      (normalized)
b_max(2..N_b)                                   0.3                                       As/dfe2..N_b                  SNR_TX                   33.5                            ffe_tapn_max                 1                      (normalized)
   b_min(1)                                 0                                           As/dffe1                   R_LM                    0.95                      FFE_OPT_METHOD          MMSE                                      FV-LMS or MMSE
b_min(2..N_b)                                   -0.15                              S       As/dfe2..N_b                                                                        num_ui_RXFF_noise             1024
    g_DC                                              [0]                         dB      [min:step:max]                              Batch control options                          RXFFE FLOAT CTL           FOM                                FOM o ISI
      f_z                                      42.50                       GHz                             BATCH_RUN                1                 logical                                                  Floating Tap Control
     f_p1                                     42.50                       GHz                              CHANNEL_DIR     E channels\All_KRCR_skew4stds_channe         N_bg                     3           0 1 2 or 3 groups
     f_p2                                    106.25                       GHz                                                                                              N_bf                     4            taps per group
  g_DC_HP                                       [-10:1:0]                                    [min:step:max]                                                                                N_f                     100           UI span for floating taps
   f_HP_PZ                                1.328125                      GHz                               ENOB                   32            default 32           bmaxg                       0.2        max DFE value for floating taps
 Butterworth                                1                                    logical      include in fr                        trunc                   15           default 128       B_float_RSS_MAX               1             rss tail tap limit
                                                                                                                                baseline                                                            N_tail_start                  9              (UI) start of tail taps limit
                                                      COM tool version: 4.6 Beta 4
                                                               802.3 dj Plenary Meetings , July 15th-19th, 2024                                             32

## Page 33

Host Package Test Cases – Phase 2
                    .START                                                          PKG_LowR_CLASSA                                                                  [2.44 5.7] db
                                                                                           Table 93A–3 parameters
                   Parameter                                                                              Setting                                                                      Units   Information
            ackage_tl_gamma0_a1_a                                                                                    [ 0.0005 0.00089 0.0002 ]
                  package_tl_tau                                                                  0.006141                                                   ns/mm
                 package_Z_c                                                               [87.5 87.5 ; 95 95 ; 100 100; 100 100]                                     Ohm
                   R_d                                                                                                              [ 50 50 ]                                              Ohm     [TX RX]
                                        [8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8
                    z_p (TX)         1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0  mm     [test cases]
                                                                       0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
                                        [8 8 8 8 8 8 15 15 15 15 15 15 24 24 24 24 24 24 30 30 30 30 30 30 40 40 40 40 40 40 45 45 45 45 45 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8
                  z_p (NEXT)        1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0  mm     [test cases]
                                                                       0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
                                        [8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8
                   z_p (FEXT)        1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0  mm     [test cases]
                                                                       0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
                                        [8 8 8 8 8 8 15 15 15 15 15 15 24 24 24 24 24 24 30 30 30 30 30 30 40 40 40 40 40 40 45 45 45 45 45 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8
                    z_p (RX)         1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0  mm     [test cases]
                                                                       0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
                   C_p                                                                              [0.4e-4 0.4e-4]                                                           nF       [TX RX]
                                       [0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065                    A_v                                                                                                                        V      Vf=0.400
                                                   0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192]
                                        [0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45                     A_fe                                                                                                                        V      Vf=0.399
                                                                                                0.45 0.45 0.45 0.45 0.45]
                                        [0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45                   A_ne                                                                                                                        V      Vf=0.400
                                                                                                0.45 0.45 0.45 0.45 0.45]
                    .END

                    .START                                                              PKG_HiR_CLASSB                                                                      [2.8 5.6 6.7 9.4] db
                                                                                           Table 93A–3 parameters
                   Parameter                                                                              Setting                                                                      Units   Information
            ackage_tl_gamma0_a1_a                                                                                   [ 0.0005 0.00065 0.000293 ]
                  package_tl_tau                                                                  0.006141                                                   ns/mm
                 package_Z_c                                                                [87.5 87.5 ; 95 95 ; 100 100; 78 78]                                     Ohm
                   R_d                                                                                                              [ 50 50 ]                                              Ohm     [TX RX]
                                       [8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                    z_p (TX)        2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3;1.5 1.5   mm     [test cases]
                                                     1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5]
                                       [8 8 8 8 8 8 15 15 15 15 15 15 24 24 24 24 24 24 30 30 30 30 30 30 40 40 40 40 40 40 45 45 45 45 45 45;2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                  z_p (NEXT)       2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3;1.5 1.5   mm     [test cases]
                                                     1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5]
                                       [8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                   z_p (FEXT)        2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3;1.5 1.5   mm     [test cases]
                                                     1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5]
                                       [8 8 8 8 8 8 15 15 15 15 15 15 24 24 24 24 24 24 30 30 30 30 30 30 40 40 40 40 40 40 45 45 45 45 45 45;2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                    z_p (RX)        2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3;1.5 1.5   mm     [test cases]
                                                     1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5 1.5]
                   C_p                                                                              [0.4e-4 0.4e-4]                                                           nF       [TX RX]
                                       [0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065                    A_v                                                                                                                        V      Vf=0.400
                                                   0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192]
                                        [0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45                     A_fe                                                                                                                        V      Vf=0.399
                                                                                                0.45 0.45 0.45 0.45 0.45]
                                        [0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45                   A_ne                                                                                                                        V      Vf=0.400
                                                                                                0.45 0.45 0.45 0.45 0.45]
                    .END
                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             33

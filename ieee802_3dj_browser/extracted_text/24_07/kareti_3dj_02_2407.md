# MLSE Implementation Penalty

## Page 1

Comparison of different options
to account for
- ADC Quantization Noise and
- MLSE Implementation Penalty





July 2024
Upen Reddy Kareti, Cisco Systems Inc.


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               1

## Page 2

Contributor(s)          Supporter(s)

Hossein Shakiba, Huawei Technologies Canada       Hossein Shakiba, Huawei Technologies Canada





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               2

## Page 3

Overview

• Different options were presented so far in 802.3 dj in
  Electrical track to account for impact from ADC quantization
  noise and MLSE implementation penally

   ADC Quantization Noise consideration
               •  Adjust Input reference noise ETA_0 parameter in COM
               •  Include a separate parameter like ENOB in COM
               •  See presentation(s)
               Budgeting for receiver noise in Channel Operating Margin (COM)
                Significance of including Quantization Noise in COM Evaluation

    MLSE Implementation Penalty Consideration
               •  Arbitrary limit on MLSE benefit like 1dB max
               •  MLSE sequence truncation as a way to account for Implementation penalty
               •  See presentation
               MLSE Sequence Truncation Implementation Penalty

• Compare these options in CR/KR channel analysis


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               3

## Page 4

Compare ADC Quantization Noise
Options





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               4

## Page 5

ADC Quantization Noise – Option1: Adjust ETA_0
                                                                                                Config: 5 from kareti_3dj_01_2407 phase 2 settings
                                                                                     Package Combination: BB
                                                                                     Eta_0 is set to 1e-8 v2/GHz
                                                                           g_DC is set to 0.
                                                         COM version: 4.6 beta 4
                                                                                           Receiver
                                                                                                  Num of RX FFE pre-cursors : 6
                                                                                                  Num of RX FFE fixed post cursors : 8
                                                                                                  Number of banks of floating up to 100 UI: 3
                                                                      *Max Tolerable Skew cases included but separated the stats.

                                                                        1 tap DFE (No MLSE)
                                                                                  Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                        <=24            6    24-32          157   32-40         2651    >40            3887
                                                                    Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added Skew_0    Skew_Added  Skew_0
                                                                             1          5        108        49       1447      1204        2438       1449
                                                                 MLSE - No Limit Placed
                                                                                  Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                        <=24            0    24-32           0    32-40           66     >40             1753
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             0         0         0         0         32        34          1055       698

                                                                 MLSE with max benefit limited to 1 dB
                                                                                  Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                                                                                       >40             3056                                                                        <=24            1    24-32           2    32-40          428
                                                                                                                                  Skew_Added   Skew_0                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0
                                                                                                                                           1894       1162                                                                             1         0         2         0        247       181

                                                                                     Total#cases    10678       8832         1846       1630     9048
                                                                               Cases <40 dB    6735     Cabled Host    PCB Host     CR      KR

                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               5

## Page 6

ADC Quantization Noise – Option2: Add a separate Parameter

                                                                                                Config: 5 from kareti_3dj_01_2407 phase 2 settings( ENOB)                                                                 Package Combination: BB
                                                                                      Eta_0 is set to 4.1e-9 v2/GHz
                                                                           g_DC is set to adapt ( max limited to -20 dB).
                                                          COM version: 4.6 beta 4 with code update from Hossein Shakiba with a parameter ENOB added
                                                                             and set to 6
                                                                                            Receiver
                                                                                                  Num of RX FFE pre-cursors : 6
                                                                                                  Num of RX FFE fixed post cursors : 8
                                                                                                  Number of banks of floating up to 100 UI: 3
                                                                      *Max Tolerable Skew cases included but separated the stats.

                                                                       1 tap DFE (No MLSE)
                                                                                  Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                       <=24            13    24-32          510   32-40         4098    >40           3936
                                                                    Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added Skew_0
                                                                             1         12        240       270       2176      1922       2472      1464
                                                                 MLSE - No Limit Placed
                                                                                   Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                        <=24            1    24-32           23    32-40          186    >40             1886
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0    Skew_Added   Skew_0
                                                                             1         0         23         0        112        74         1167       719
                                                                 MLSE with max benefit limited to 1 dB
                                                                                   Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644
                                                                        <=24            5    24-32           80    32-40          1105                                                                                                                                       >40             3309
                                                                     Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0                                                                                                                                  Skew_Added   Skew_0
                                                                             1         4         71         9        712       393                                                                                                                                           2086       1223
                                                                                     Total#cases    10678       8832         1846       1630     9048
                                                                               Cases <40 dB    6735     Cabled Host    PCB Host     CR      KR

                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               6

## Page 7

ADC Quantization Noise – Comparison of Option1 and Option2:
COM_DFE ( No MLSE)





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               7

## Page 8

ADC Quantization Noise – Comparison of Option1 and Option2:
g_DC





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               8

## Page 9

ADC Quantization Noise Options Summary


• Comparison shows COM may have some deviation at low loss cases and
  aligns around 40 dB loss and slight deviation >40 dB loss cases
• While using g_DC max range is limited to -20 dB. Extending this range may
  close the gap a little.
• Simulation time : Option 2 takes about 20 times more time per channel
 compared to simulation time for Option 1
   Option1 : 0.9 min – 38 min ( average 20 min)
   Option2 : 25 min – 17 hrs. ( average 10 hours)
• Option1: using ETA_0 is a reasonable compromise than using Option 2:
  introducing a separate parameter to account for ADC quantization noise


                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                               9

## Page 10

Compare MLSE Implementation
Penalty Options





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             10

## Page 11

MLSE Implementation Penalty- Options: Arbitrary limit vs
  Seq. truncation                                                               Config: 5 from kareti_3dj_01_2407 phase 2 settings
MLSE - No Limit Placed ; trunc: 128                                                                      Package Combination: BB
Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644                                       Eta_0 is set to 1e-8 v2/GHz
<=24            0    24-32           0    32-40           66    >40             1753        g_DC is set to 0.
                                                                     COM version: 4.6 beta 4 with a code update from Hossein Shakiba with a parameterSkew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added   Skew_0
                                                                                                              “trunc” added and is set a values 10,12 or 15 ( a value of 128 represent no sequence     0         0         0         0         32        34         1055       698                                                                                                                 truncation)
                                                                                                              ReceiverMLSE with max benefit limited to 1 dB; trunc: 128                                                                                                                   Num of RX FFE pre-cursors : 6
Loss Range /number of COM failures -- Loss Range: 21.7672 : 55.1644                                                  Num of RX FFE fixed post cursors : 8
<=24            1    24-32           2    32-40          428    >40             3056                    Number of banks of floating up to 100 UI: 3
Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added   Skew_0        *Max Tolerable Skew cases included but separated the stats.
     1         0         2         0        247       181        1894       1162
MLSE - No Limit Placed; trunc:15
Loss Range /number of COM failures -- Loss Range: 21.7672 : 54.244
<=24            0    24-32           0    32-40           91    >40             1995
Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added   Skew_0
     0         0         0         0         51        40         1235       760
MLSE - No Limit Placed; trunc: 12
Loss Range /number of COM failures -- Loss Range: 21.7672 : 54.244
<=24            0    24-32           0    32-40          151    >40             2463
Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added   Skew_0
     0         0         0         0         90        61         1557       906

MLSE - No Limit Placed; trunc:10
Loss Range /number of COM failures -- Loss Range: 21.7672 : 54.244
<=24            0    24-32           0    32-40          281    >40             2932
Skew_Added  Skew_0  Skew_Added  Skew_0  Skew_Added  Skew_0   Skew_Added   Skew_0
     0         0         0         0        169       112        1846       1086

                                                           802.3 dj Plenary Meetings , July 15th-19th, 2024                                             11

## Page 12

MLSE Implementation Penalty-Options: Arbitrary limit
vs Seq. truncation
                                                                                                                                                          Trunc: 128

•  Most implementations concerned about complexity and latency of MLSE implementation limit
   Sequence processing and trace back length to minimum of 15 symbols
•  Using trunc = 15 for this analysis and compared with other trunc options 10 , 12 and limiting MLSE
   benefit to 1 dB
•  Q_trunc in the plot shows the penalty compared to No implementation penalty case ( trunc = 128)





                                        Trunc: 15                                                 Trunc: 12                                                 Trunc: 10





                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             12

## Page 13

MLSE Implementation Penalty Options
Summary

• Arbitrary limit to MLSE benefit is not a reasonable option as shown in
  analysis
• Increase in COM computation time per case is almost negligible
 when Seq. truncation code is added to COM code.
• Using sequence truncation method and seq. truncation of 15 PAM4
 symbols since most implementations concerned about complexity
 and latency use it as a minimum and recommend this option to
 account for MLSE Implementation Penalty



                                                     802.3 dj Plenary Meetings , July 15th-19th, 2024                                             13

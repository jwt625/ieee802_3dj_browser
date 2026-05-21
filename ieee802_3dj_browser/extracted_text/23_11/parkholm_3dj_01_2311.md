# Consideration of timestamp accuracy with MII-extender in coherent 800GBASE-ER1

## Page 1

Consideration of timestamp
accuracy with MII-extender in
coherent 800GBASE-ER1





 Ulf Parkholm – Ericsson

 IEEE 802.3dj Task Force





                                                                                                                  Ulf Parkholm          IEEE 802.3dj task force
| Ulf Parkholm X | 2023-11-06 | Open | Page 1 of 12

## Page 2

Purpose



 ●Consideration of timestamping accuracy of PTP with segmented FEC with Coherent technologies as
   presented in nicholl_3dj_02a_2307
 ●Exploration of techniques for achieving high precision PTP timestamping across 800GBASE-ER1 with
   segmented FEC





| Ulf Parkholm X | 2023-11-06 | Open | Page 2 of 12

## Page 3

Background

                                                   dekoos_3df_01_230130 contribution
                                                          regarding PTP in presence of MII-extenders





| Ulf Parkholm X | 2023-11-06 | Open | Page 3 of 12

## Page 4

IEEE 802.3cx





                                       ●To conform to a 800GMII presented by PHY XS
                                                        to 800GBASE-ER1 PHY, AM insertion/removal
                                           + rate adaptation is needed





| Ulf Parkholm X | 2023-11-06 | Open | Page 4 of 12

## Page 5

Sender                                                               Receiver

              Am insertion
                                             Am removal                    Rate adaptation
                                                                 Rate adaptation


              Am removal->
                    Rate adaptation                     Am insertion<-
                         Idle insertion                                  Rate adaptation
                                                                                Idle removal



                                                               Receiver AM                          Receiver AM                                          Sende idle
                                                                       insertion                                  insertion                                                        insertion
                                                                             Sende idle
                                                                                                       insertion
                             >10nse2e latency


                                                    Theslope is approximate and could be implementation
                                                       dependent, as well as timing dependent for insertion and
                                                         removal. Will look like a staircase dotted line

         | Ulf Parkholm X | 2023-11-06 | Open | Page 5 of 12                                         Time

## Page 6

Sender DTE XS RS(544,514) codeword and AM alignment != Reciver DTE XS (544,514)


 IEEE 802.3cx assumption on mirroring and usage of gRS RX/TX_num_bit_change not possible as it
 would give incorrect result



 Mitigation maintaining RS(544,514) codeword and AM alignment across optical link
               Pass MII-extender RS(544,514) codeword and AM alignment information





| Ulf Parkholm X | 2023-11-06 | Open | Page 6 of 12

## Page 7

Lane 0
                   51405140     3 AM 5140     3                                                                51405140     3 AM 5140     3
                               0             0                                                                           0             0                 Lane 1                               0             0                                                                           0             0





| Ulf Parkholm X | 2023-11-06 | Open | Page 7 of 12

## Page 8

51405140     3   1.1                                  3
               0                                       0   51405140     3   1.2                         5140     3
               0                                       0               0                                       0
               0                                       0
                           5140                                                A GMP payload area Contains                               0                      RS(544,514)RS(544,514)                                     5                                                               127,75 RS(544,514) codewords                                             10            codewordcodeword
                                                   15                           worth of data.
                                                          Codeword start would move by 5
                                                           x 257b per row
                                                       None trivial task to recreate
                                                             codewords on receiver side





       | Ulf Parkholm X | 2023-11-06 | Open | Page 8 of 12

## Page 9

Two methods for easyidentification ofcodeword
                                              GMP payload area contains   51405140     3   1.1                      51405140     3
                                                                 127,5 RS(544,514) codewords               0                                       0   51405140     3   1.2                      51405140     3
               0             10x257                   0      worth of data.               0                                       0
               0                                       0
                                5140                                           RS(544)RS(544)
                                         codewordcodeword



    51405140     3   1.1                      51405140     3
               0                                       0    51405140     3   1.2                      51405140     3
               0             15x257                   0               0                                       0
               0                                       0
                                          GMP payload area contains 127,75                             5140                                           RS(544)RS(544)                                                            RS(544,514) codewords worth of data.
                                          codewordcodeword                                                                   Indicate spillover in terms of 5 x 257b blocks
                                                          from lane previous GMP payload area



        | Ulf Parkholm X | 2023-11-06 | Open | Page 9 of 12

## Page 10

5140     3                              5140     3
             0                                       0
             0                                       0

  AM 4883     3                               AM 4883     3
              0                                           0
              0                                           0

    ●Pass AM as is from PHY XS to PCS <- No BW expansion
   ●Codeword with AM will move in GMP payload area across time, as GMP payload area is not a
      integer divisor
          81920/2555
          81920/2540




| Ulf Parkholm X | 2023-11-06 | Open | Page 10 of 12

## Page 11

5140     3                              5140     3
             0                                       0
             0                                       0

  AM 4883     3                               AM 4883     3
              0                                           0
              0                                           0



     5140     3                              5140     3
             0                                       0
             0                                       0

                                         Per Lane indication {Codeword spillover over
                                    2b ;AM / No AM 1b;
                           AM POS 0:127 7b}| Ulf Parkholm X | 2023-11-06 | Open | Page 11 of 12

## Page 12

Thank You





| Ulf Parkholm X | 2023-11-06 | Open | Page 12 of 12

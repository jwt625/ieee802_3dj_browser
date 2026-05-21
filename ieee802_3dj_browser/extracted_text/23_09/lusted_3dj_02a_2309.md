# 200 Gbps/lane AUI C2M Channel Selection Criteria Update – Sept 2023

## Page 1

v1p0a
 200 Gbps/lane AUI C2M
Channel Selection Criteria
  Update – Sept 2023

            Kent Lusted, Intel Corporation
              Tobey P.-R. Li, MediaTek
               Mau-Lin Wu, MediaTek





                                       IEEE P802.3dj Task Force, September 2023                                                    1

## Page 2

Contributors & Supporters


Contributors:
•  Rick Rabinovich, Keysight
•  Nathan Tracy, TE Connectivity
•  Megha Shanbhag, TE Connectivity
• Sam Kocsis, Amphenol
•  Femi Akinwale, Intel
•  Howard Heck, Intel
•  Adee Ran, Cisco
• Adam Healey, Broadcom
•  Matt Brown, Huawei
•  Mike Li, Intel
•  Jim Weaver, Arista
•  Jason Chan, Arista
•  Upen Reddy Kareti, Cisco



                                                           IEEE P802.3dj Task Force, September 2023                                                 2

## Page 3

Introduction

• This is an update to “200 Gbps/lane AUI C2M Channel Selection
  Criteria” from July 2023
    • https://www.ieee802.org/3/dj/public/23_07/lusted_3dj_05a_2307.pdf
• Includes revised and new channel contributions for AUI C2M
    • See P802.3dj Task Force Tools and Channel Website
     (https://www.ieee802.org/3/df/public/tools/index.html)





                                                           IEEE P802.3dj Task Force, September 2023                                                 3

## Page 4

Goals

• The goals of this contribution are to:
    • Provide a relative comparison using COM with a reduced channel set
    • Continue discussions in the Task Force on which contributed AUI C2M
     channels should pass versus which should fail
          • Discuss the ones that fall in the middle
• Provide results from COM 4.1 and the two package approaches (Class
 A and Class B)
• Not debating the C2M specification parameters at this time, including
 the reference receiver model, package parameters and COM, etc.
    • Please look for the high-level trends, not at the minutiae



                                                           IEEE P802.3dj Task Force, September 2023                                                 4

## Page 5

Reference EQ & Params Highlights – By Class

  • Class I/II/III
                                                                                                           802.3ck CR-like         Parameter    802.3ck C2M  802.3ck CR   802.3ck KR    802.3ck C2M-like      802.3ck CR-like                                                                                                      + MLSE
          DER_0          1E-5         1E-4         1E-4      1.33E-5/2E-5/2.67E-5  1.33E-5/2E-5/2.67E-5  1.33E-5/2E-5/2.67E-5
          SNR_TX          32.5         32.5         33              32.5                33                 33
         R_LM           0.95         0.95         0.95             0.95                  0.95                  0.95
          TxFIR Length     4 (2 pre)     5 (3 pre)     5 (3 pre)        6 (4 pre)            6 (4 pre)            6 (4 pre)
            eta_0         4.10E-08      9E-09       8.2E-09          1.25E-08             1.25E-08             1.25E-08
          N_b           4          12          12              1                  1                  1
        ffe_pre_tap_len           -                  -                  -              4                  4                  4
       ffe_post_tap_len           -                  -                  -              24                 24                 24
          N_bg           0           3           3              0                  6                  6
            N_bf                   -           3           3              3                  3                  3
            N_f                    -          40          40             60                 60                 60
          MLSE           0           0           0              0                  0                  1
        Ref TX/RX Class      I           II          III
Note: these classes are starting points,        (Mild)                                             (Spicy!)
not specific recommendations.
                                                                IEEE P802.3dj Task Force, September 2023                                                 5

## Page 6

Reducing the # of Channels

• Across the inventory of AUI C2M channels available, we attempted to
 reduce the total number of channels down to ~10-15 unique,
  representative channels
    • Decrease analysis time
    • Assess the outliers
    • Eliminate obviously bad channels
• Channel parameters that we used include: Fit IL, ERL, ICR





                                                           IEEE P802.3dj Task Force, September 2023                                                 6

## Page 7

802.3dj C2M Channel Contributions

     Contribution                     Channel List                                                 Host Type
     rabinovich_3df_01_2209 (3x)        Rabinovich_C2M_200G_Ortho_[19, 67, 93]mil_092122_Thru.s4p   CONV PCB
     rabinovich_3dj_02_230116 (1x)      Rabinovich_C2M_200G_Ortho_135mil_011723_Thru.s4p
     rabinovich_3df_02_2209 (3x)        Rabinovich_C2M_200G_Paral_[19, 67, 93]mil_092122_Thru.s4p    CONV PCB
     rabinovich_3dj_03_230116 (1x)      Rabinovich_C2M_200G_Paral_135mil_011723_Thru.s4p
                                  C2M_TP0TP1a_XpYdB_PCBHost_3p7dB_THRU                CONV PCB
    shanbhag_3dj_03_2305 (6x)
                                   C2M_TP0TP1a_XpYdB_CabledHost_7p85dB_THRU             NCC
     akinwale_3dj_02_2307 (28x)        C2M_PCB_85ohms_XpYin_20230620_v3_thru1               CONV PCB
     akinwale_3dj_03_2307 (27x)        C2M_PCB_93ohms_XpYin_20230620_v3_thru1               CONV PCB
     akinwale_3dj_04_2307 (28x)        C2M_PCB_100ohms_XpYin_20230620_v3_thru1              CONV PCB
                                    li_dj_C2M_DesignA_Rev1_THRU                         CONV PCB     lim_3dj_01_2307 (1x)
     lim_3dj_02_2307 (1x)                                    li_dj_C2M_DesignB_Rev1_THRU                         CONV PCB
     Weaver_3dj_elec_02_230831 (16X)  C2M_A_OSFP224_Xin_host_PCB_YC_thru_TP0_....s4p          CONV PCB
                                       PCB_Host_ball_ball_Xdb_set3                           CONV PCB     Kareti_3dj_02_2309 (12x)                                        Cable_Host_ball_ball_Xdb_set3                           NCC

https://www.ieee802.org/3/df/public/tools/index.html

                                                               IEEE P802.3dj Task Force, September 2023                                                 7

## Page 8

Max    Q3   Med    Q1    MIN
                                                                                                                                       IL (dB)   <= 16   16 < X <= 28    > 28     ERL   17.79   15.79   15.51   14.50    7.78Expanded List of Channels





                                                                                                             •    This presentation does not intend to propose any channel specifications
                                                                                                             •   The relative ERL, and ICR are compared under largely channel commonality:
                                                                                                                      •   OSFP connector (possibly from the same contributor)
IL on this page does not include package loss                                        •   Host type: CONV PCB/NCC

                                                                     IEEE P802.3dj Task Force, September 2023                                                 8

## Page 9

Relative COM Comparison with Reduced List
of Channels
• Evaluated with the AUI value of
 DER_0 = 1.33E-5, 2E-5, 2.67E-5
     • For division discussions
• Two package scenarios:
     • Class A: 30mm + 8mm (~7 dB IL)
     • Class B: 30mm + 8mm (~9.5 dB IL)
• Of course, the reported COM
  results will change depending on
                                                                                                                     https://www.ieee802.org/3/dj/public/23_07/motions_3cwdfdj_2307.pdf  the channel, Cd, Cp, host and
 module package trace lengths,
  reference receiver model
  architecture & settings, etc.


                                                           IEEE P802.3dj Task Force, September 2023                                                 9

## Page 10

IL (dB)     <= 16   16 < X <= 28    > 28 A Relative Comparison: Part 1                                                                                              COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5
                                                                                IL in these columns includes Class A pkg





IL
Channel
by
sorted
Channel





                                                                      IEEE P802.3dj Task Force, September 2023            IL in these columns includes Class B pkg        10

## Page 11

IL (dB)     <= 16   16 < X <= 28    > 28 A Relative Comparison: Part 2                                                                                              COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5





IL
Channel
by
sorted
Channel





                                                                      IEEE P802.3dj Task Force, September 2023                                                11

## Page 12

IL (dB)     <= 16   16 < X <= 28    > 28Selected List of Channels                                                                                            COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5





                                        Contribution                            Contribution
                                     akinwale_3dj_02_2307 (28x)            shanbhag_3dj_03_2305 (6x)
                                     akinwale_3dj_03_2307 (4x, [1 5 9 11] in)   lim_3dj_01_2307 (1x)
                                                                           lim_3dj_02_2307 (1x)
                                     akinwale_3dj_04_2307 (28x)            Weaver_3dj_elec_02_230831 (4x, egress, conn X, 80C)
                                      rabinovich_3df_01_2209 (3x)                                                                             Kareti_3dj_02_2309 (6x, cable host)                                      rabinovich_3dj_02_230116 (1x)
                                      rabinovich_3df_02_2209 (3x)
                                      rabinovich_3dj_03_230116 (1x)

                                                                   IEEE P802.3dj Task Force, September 2023                                                12

## Page 13

Summary

• Provided an update of results with COM 4.1 for the new or revised
 200G/lane AUI C2M channels
    • Two example values of DER_0: 2.67E-5, 2E-5, 1.33E-5
    • Two package approaches (Class A and Class B)
• Next steps:
    • Agree on which 200G/lane AUI C2M channels are to “pass” vs. “fail”
          • Where do we draw the line?
    • Perform more analysis (as required) when:
          • Reference EQ parameters/values change
          • AUI C2C vs. C2M BER division solidifies



                                                           IEEE P802.3dj Task Force, September 2023                                                13

## Page 14

Thanks!





                                                           IEEE P802.3dj Task Force, September 2023                                                14

## Page 15

BACKUP





                                                           IEEE P802.3dj Task Force, September 2023                                                15

## Page 16

COM Reference Sheets for Class I/II/III, PKG A





                              *

                                                        *





*ERL and ICN parameters
** Make changes of Class I/II/III based on parameters listed in slide 5

                                                           IEEE P802.3dj Task Force, September 2023                                                16

## Page 17

COM Reference Sheets for Class I/II/III, PKG B





                              *

                                                        *





*ERL and ICN parameters
** Make changes of Class I/II/III based on parameters listed in slide 5

                                                           IEEE P802.3dj Task Force, September 2023                                                17

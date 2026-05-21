# 200 Gbps/lane AUI C2M Channel Selection Criteria Update

## Page 1

200 Gbps/lane AUI C2M
Channel Selection Criteria
        Update

            Kent Lusted, Intel Corporation
              Tobey P.-R. Li, MediaTek
               Mau-Lin Wu, MediaTek





                                           IEEE P802.3dj Task Force, July 2023                                                       1

## Page 2

Contributors & Supporters

Contributors:
• Rick Rabinovich, Keysight
• Nathan Tracy, TE Connectivity
• Megha Shanbhag, TE Connectivity
• Sam Kocsis, Amphenol
• Femi Akinwale, Intel
• Howard Heck, Intel
• Adee Ran, Cisco
• Adam Healey, Broadcom
• Matt Brown, Huawei
• Mike Li, Intel


                                                              IEEE P802.3dj Task Force, July 2023                                                    2

## Page 3

Introduction

• This is an update to “200 Gbps/lane AUI C2M Channel Selection
  Criteria” from May 2023
    • https://www.ieee802.org/3/dj/public/23_05/lusted_3dj_02a_2305.pdf
• Includes revised and new channel contributions for AUI C2M
    • See P802.3dj Task Force Tools and Channel Website
     (https://www.ieee802.org/3/df/public/tools/index.html)





                                                              IEEE P802.3dj Task Force, July 2023                                                    3

## Page 4

Goals

• The goals of this contribution are to:
    • Provide a relative comparison using COM with a reduced channel set
    • Start discussions in the Task Force on which contributed AUI C2M channels
     should pass versus which should fail
          • Discuss the ones that fall in the middle
• Not debating the C2M specification parameters at this time, including
 the reference receiver model, package parameters and COM, etc.
    • Please look for the high-level trends, not at the minutiae





                                                              IEEE P802.3dj Task Force, July 2023                                                    4

## Page 5

Reference EQ & Params Highlights – By Class


                                                            Exploratory of                Exploratory of
                                                    802.3dj Medium Loss AUI C2M   802.3dj High Loss AUI C2M    • Class I/II/III
                                                             802.3ck C2M-like                       802.3ck CR-like         Parameter 802.3ck C2M  802.3ck CR   802.3ck KR                       802.3ck CR-like                                                             + FLT                              + MLSE
          DER_0       1E-5         1E-4         1E-4       1.33E-5 / 2.67E-5    1.33E-5 / 2.67E-5    1.33E-5 / 2.67E-5
          SNR_TX       32.5         32.5         33             32.5              33               33
         R_LM        0.95         0.95         0.95            0.95               0.95                0.95
             TxFIR                    4 (2 pre)     5 (3 pre)     5 (3 pre)        5 (3 pre)          6 (4 pre)           6 (4 pre)           Length
            eta_0      4.10E-08       9E-09       8.2E-09         2.05E-08           1.25E-08            1.25E-08
          N_b         4          12          12             8                1                1
                                       -                   -                   -              0                4                4             # RXFFE pre-cursor taps
                                       -                   -                   -              0               24               24            # RXFFE post-cursor taps
          N_bg        0           3           3             3                6                6
           N_bf              -           3           3             3                3                3
            N_f               -          40          40            60               60               60
          MLSE        0           0           0             0                0                1
       Ref TX/RX Class     I          II         III
Note: these classes are starting points,                                                (Mild)                                   (Spicy!)
not specific recommendations.
                                                                      IEEE P802.3dj Task Force, July 2023                                                    5

## Page 6

Reducing the # of Channels

• Across the inventory of AUI C2M channels available, we attempted to
 reduce the total number of channels down to ~10-15 unique,
  representative channels
    • Decrease analysis time
    • Assess the outliers
    • Eliminate obviously bad channels
• Channel parameters that we used include: Fit IL, ERL, ICN, ICR





                                                              IEEE P802.3dj Task Force, July 2023                                                    6

## Page 7

802.3dj C2M Channel Contributions


   Contribution                    Channel List                                                 Host Type
   akinwale_3dj_02_2307 (28x)      C2M_PCB_85ohms_XpYin_20230620_v3_thru1               CONV PCB
   akinwale_3dj_03_2307 (27x)      C2M_PCB_93ohms_XpYin_20230620_v3_thru1               CONV PCB
   akinwale_3dj_04_2307 (28x)      C2M_PCB_100ohms_XpYin_20230620_v3_thru1              CONV PCB
   rabinovich_3df_01_2209 (3x)      Rabinovich_C2M_200G_Ortho_[19, 67, 93]mil_092122_Thru.s4p   CONV PCB
   rabinovich_3dj_02_230116 (1x)    Rabinovich_C2M_200G_Ortho_135mil_011723_Thru.s4p
   rabinovich_3df_02_2209 (3x)      Rabinovich_C2M_200G_Paral_[19, 67, 93]mil_092122_Thru.s4p    CONV PCB
   rabinovich_3dj_03_230116 (1x)    Rabinovich_C2M_200G_Paral_135mil_011723_Thru.s4p
                               C2M_TP0TP1a_XpYdB_PCBHost_3p7dB_THRU                CONV PCB
   shanbhag_3dj_03_2305 (6x)
                                C2M_TP0TP1a_XpYdB_CabledHost_7p85dB_THRU             NCC
                                 li_dj_C2M_DesignA_Rev1_THRU                         CONV PCB   lim_3dj_01_2307 (1x)
   lim_3dj_02_2307 (1x)                                 li_dj_C2M_DesignB_Rev1_THRU                         CONV PCB



https://www.ieee802.org/3/df/public/tools/index.html

                                                                   IEEE P802.3dj Task Force, July 2023                                                    7

## Page 8

Max    Q3   Med    Q1    MIN
                                                                                                                                    IL (dB)   <= 16   16 < X <= 28    > 28      ERL   17.79   16.35   15.73   15.29   12.03Expanded List of Channels





                                                                                                  •    This presentation does not intend to propose any channel specifications
                                                                                                  •   The relative ERL, ICN, and ICR are compared under largely channel commonality:
                                                                                                           •   OSFP connector (possibly from the same contributor)
                                                                                                           •   Host type: CONV PCB (except one is NCC)
                                                                       IEEE P802.3dj Task Force, July 2023                                                    8

## Page 9

Relative COM Comparison with Reduced List
of Channels
• Evaluated with the high-loss AUI
  value of DER_0 = 2.67E-5 and
  1.33E-5
     • For division discussions
• Of course, the reported COM
  results will change depending on
  the channel, Cd, Cp, host and
 module package trace lengths,
  reference receiver model
  architecture & settings, etc.                                  https://www.ieee802.org/3/dj/public/23_05/motions_3cwdfdj_2305.pdf
• One package scenario: 30mm +
 8mm (~9 dB IL)


                                                              IEEE P802.3dj Task Force, July 2023                                                    9

## Page 10

A Relative Comparison: Med-Loss AUI C2M Candidates
                                                                                                                                                                                                  IL (dB)     <= 16   16 < X <= 28    > 28
                                                                                              COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5





IL
by                                                                Some of these channels could
                                                                          work with a Medium complexity
                                                                                SerDes (class I) if given the fullsorted
                                                                       DER_0 budget of 2.67E-5
Channel





         Package loss is ~7dB per 30mm, ~9dB total for 30mm+8mm.
          Source: https://www.ieee802.org/3/df/public/22_11/benartsi_3df_01a_2211.pdf                                                                         IEEE P802.3dj Task Force, July 2023                                                   10

## Page 11

A Relative Comparison: High-Loss AUI C2M Candidates

                                                                                                                                                                                                     IL (dB)     <= 16   16 < X <= 28    > 28
                                                                                                COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5





IL
by                                                                        These channels need more equalization
                                                                      and noise improvements (class II or
                                                                                         better) than the previous page.sorted

                                                                    DER_0 allocation has little impact on
                                                                                         Class II or III equalizers.Channel





         Package loss is ~7dB per 30mm, ~9dB total for 30mm+8mm.
          Source: https://www.ieee802.org/3/df/public/22_11/benartsi_3df_01a_2211.pdf                                                                         IEEE P802.3dj Task Force, July 2023                                                   11

## Page 12

IL (dB)     <= 16   16 < X <= 28    > 28Selected List of Channels                                                                                            COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5





                                                                                                                                      Contribution
                                                                                                                             akinwale_3dj_02_2307 (28x)
                                                                                                                             akinwale_3dj_03_2307 (4x, [1 5 9 11]in)
                                                                                                                             akinwale_3dj_04_2307 (28x)
                                                                                                                                rabinovich_3df_01_2209 (3x)
                                                                                                                                rabinovich_3dj_02_230116 (1x)
                                                                                                                                rabinovich_3df_02_2209 (3x)
                                                                                                                                rabinovich_3dj_03_230116 (1x)
                                                                                                                         shanbhag_3dj_03_2305 (6x)
                                                                                                                             lim_3dj_01_2307 (1x)
                                                                                                                             lim_3dj_02_2307 (1x)                                                                       IEEE P802.3dj Task Force, July 2023                                                   12

## Page 13

Summary

• Provided an update of COM results for the new or revised 200G/lane
 AUI C2M channels
    • Two example values of DER_0
• Next steps:
    • Agree on which 200G/lane AUI C2M channels are to “pass” vs. “fail”
          • Where do we draw the line?
    • Perform more analysis (as required) when:
          • Reference EQ parameters/values change
          • AUI C2C vs. C2M BER division solidifies





                                                              IEEE P802.3dj Task Force, July 2023                                                   13

## Page 14

Thanks!





                                                              IEEE P802.3dj Task Force, July 2023                                                   14

## Page 15

BACKUP





                                                              IEEE P802.3dj Task Force, July 2023                                                   15

## Page 16

COM Reference Sheets for Class I/II/III





                              *

                                                        *





*ERL and ICN parameters
** Make changes of Class I/II/III based on parameters listed in slide 5

                                                              IEEE P802.3dj Task Force, July 2023                                                   16

## Page 17

AUI C2M Loss Reminder

          Medium Loss AUI C2M                                             High Loss AUI C2M





•   Targets ~22 dB IL die-die                                                        •   Targets ~36 dB IL die-die
•  NPO and constrained loss FPP                                                 •   Primarily FPP
•  The COM reference transmitter and receiver models and                   •  Reference receiver and transmitter models leveraged from
   parameters are an evolution from 3ck, scaled to the higher               3ck backplane and copper cable, scaled appropriately
    signaling rate                                                                                          https://www.ieee802.org/3/df/public/22_11/lusted_3df_02_2211.pdf
       https://www.ieee802.org/3/df/public/22_11/lusted_3df_03a_2211.pdf
                                                                       IEEE P802.3dj Task Force, July 2023                                                   17

## Page 18

C2M Channel Summaries (1/3)

  • TP0 to TP1a IL range from
  ~7 dB to ~29 dB in two
   different model variants
      • Host PCB length
      • Host PCB impedance





Contribution: heck_3dj_01_2307
Channel: akinwale_3dj_02_2307, akinwale_3dj_03_2307,
akinwale_3dj_04_2307

                                                                  IEEE P802.3dj Task Force, July 2023                                                   18

## Page 19

C2M Channel Summaries (2/3)

  • TP0 to TP1a IL range from 10.64dB to
   14.99dB in two different model
    variants
        • ASIC breakout topology
        • Via length





Contribution: rabinovich_3df_elec_01b_220921,
rabinovich_3dj_01_230116
Channel: rabinovich_3df_01_2209, rabinovich_3df_02_2209,
rabinovich_3dj_02_230116, rabinovich_3dj_03_230116
                                                                  IEEE P802.3dj Task Force, July 2023                                                   19

## Page 20

C2M Channel Summaries (3/3)

  • TP0 to TP1a IL range from
   8.4dB to 19.6dB in two
    different model variants
        • Host type
        • Host PCB length





Contribution: shanbhag_3dj_03a_2305.pdf
Channel: shanbhag_3dj_03_2305_sparameters


                                                                  IEEE P802.3dj Task Force, July 2023                                                   20

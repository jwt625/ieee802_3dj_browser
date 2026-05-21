# 200 Gbps/lane AUI C2M Channel Selection Criteria

## Page 1

200 Gbps/lane AUI C2M
Channel Selection Criteria

               Kent Lusted, Intel Corporation
                 Tobey P.-R. Li, MediaTek
                 Mau-Lin Wu, MediaTek





                                                 IEEE P802.3dj Task Force, May 2023                                                       1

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



                                                              IEEE P802.3dj Task Force, May 2023                                                    2

## Page 3

Introduction

• There are complex relationships between the AUI C2M channel
  characteristics, the AUI C2M BER target, AUI C2M TX/RX complexity,
 the optical PMD BER target, etc.
• Many AUI C2M channels are available for study via the 3dj TF website
 as well as through other industry groups
    • Over 100 channels with various assumptions and differing levels of maturity
    and complexity





                                                              IEEE P802.3dj Task Force, May 2023                                                    3

## Page 4

Goals

• The goals of this contribution are to:
    • Form several “classes” of reference equalizers for comparison purposes
    • Selectively reduce the number of AUI C2M channels for analysis in order to
     focus baseline proposal development efforts
    • Provide a relative comparison using COM with these reduced channels
    • Start discussions in the Task Force on which contributed AUI C2M channels
     should pass versus which should fail
          • Discuss the ones that fall in the middle
• Not debating the C2M specification parameters at this time, including
 the reference receiver model, package parameters and COM, etc.
    • Please look for the high-level trends, not at the minutiae

                                                              IEEE P802.3dj Task Force, May 2023                                                    4

## Page 5

Classes of Reference Equalizers

     • Various contributions look at different reference equalizers
     • Propose different classes for the relative comparison of performance
      for direction finding purposes
          • Taken from https://www.ieee802.org/3/dj/public/23_03/li_3dj_01a_2303.pdf
 (Mild)    • Class I: 802.3ck C2M-like
          • Class II: 802.3ck C2M-like + Floating Taps
          • Class III: 802.3ck CR-like
(Spicy!)    • Class IV: 802.3ck CR-like + MLSE
     • Note: these classes are starting points, not specific
     recommendations. We had to start with something 


                                                                       IEEE P802.3dj Task Force, May 2023                                                    5

## Page 6

Reference EQ Highlights – By Class


                                                                       Exploratory of                      Exploratory of    • Class I/II/III/VI                                                               802.3dj Medium Loss AUI C2M        802.3dj High Loss AUI C2M
                                                                                802.3ck C2M-like                        802.3ck CR-like         Parameter 802.3ck C2M  802.3ck CR   802.3ck KR   802.3ck C2M-like                       802.3ck CR-like                                                                              + FLT                              + MLSE
          DER_0       1E-5         1E-4         1E-4       1E-5/5E-5/1E-4     1E-5/5E-5/1E-4     1E-5/5E-5/1E-4      1E-5/5E-5/1E-4
          SNR_TX       32.5          32.5         33             32.5               32.5              33                33
         R_LM        0.95          0.95          0.95            0.95               0.95               0.95                0.95
             TxFIR                    4 (2 pre)     5 (3 pre)     5 (3 pre)        5 (3 pre)          5 (3 pre)          6 (4 pre)           6 (4 pre)           Length
            eta_0      4.10E-08       9E-09        8.2E-09         2.05E-08           2.05E-08            4.1E-09             4.1E-09
          N_b         4          12          12             8                8               24                24
          N_bg        0           3           3             0                3                6                 6
           N_bf              -           3           3             3                3                3                 3
            N_f               -           40          40            80               80               80                80
          MLSE        0           0           0             0                0                0                 1
       Ref TX/RX Class     I          II         III      IV
                                                 (Mild)                                                      (Spicy!)
Note: these classes are starting points,                                                                     https://www.ieee802.org/3/dj/public/23_03/li_3dj_01a_2303.pdf
not specific recommendations.
                                                                      IEEE P802.3dj Task Force, May 2023                                                    6

## Page 7

Reducing the # of Channels

• Across the inventory of AUI C2M channels available, we attempted to
 reduce the total number of channels down to ~10-15 unique,
  representative channels
    • Decrease analysis time
    • Assess the outliers
    • Eliminate obviously bad channels
• Channel parameters that we used include: Fit IL, ERL, ICN, ICR





                                                              IEEE P802.3dj Task Force, May 2023                                                    7

## Page 8

802.3dj C2M Channel Contributions


   Contribution                   Channel List                                                Host Type
   akinwale_3df_01_2209 (21x)      C2M_PCB_85ohms_10~30dB_202208016_v2_thru1            CONV PCB   Extreme impedance
                                                                                           corners   akinwale_3df_02_2209 (21x)      C2M_PCB_93ohms_10~30dB_202208016_v2_thru1            CONV PCB
                                                                                              (not included at this time)   akinwale_3df_03_2209 (21x)      C2M_PCB_100ohms_10~30dB_202208016_v2_thru1           CONV PCB
   rabinovich_3df_01_2209 (3x)      Rabinovich_C2M_200G_Ortho_[19, 67, 93]mil_092122_Thru.s4p   CONV PCB
   rabinovich_3dj_02_230116 (1x)    Rabinovich_C2M_200G_Ortho_135mil_011723_Thru.s4p
   rabinovich_3df_02_2209 (3x)      Rabinovich_C2M_200G_Paral_[19, 67, 93]mil_092122_Thru.s4p    CONV PCB
   rabinovich_3dj_03_230116 (1x)    Rabinovich_C2M_200G_Paral_135mil_011723_Thru.s4p
                                  TE_224G_C2M_Conventional_[5,7,13]inHst_100622_THRU.s4p    CONV PCB
   tracy_3df_02_2211             TE_224G_C2M_NCC_100622_THRU.s4p                     NCC
                               TE_224G_C2M_CPC_CPB_091622_THRU_mod.s4p              CPC        Technology still stabilizing
                                                                                              (not included at this time)



https://www.ieee802.org/3/df/public/tools/index.html

                                                                  IEEE P802.3dj Task Force, May 2023                                                    8

## Page 9

Fit IL (dB)    <= 16   16 < X <= 28    > 28         Max    Q3   Med   Q1    MINExpanded List of Channels                                            ERL   19.19   13.46   12.79   12.02   10.29





  •   This presentation does not intend to propose any channel specifications
  •  The relative ERL, ICN, and ICR are compared under largely channel commonality:       Package loss is ~7dB per 30mm, ~9dB total for 30mm+8mm.
                                                                                                                                        Source: https://www.ieee802.org/3/df/public/22_11/benartsi_3df_01a_2211.pdf          •  OSFP connector (possibly from the same contributor)
          •   Host type: CONV PCB (except one is NCC)           IEEE P802.3dj Task Force, May 2023                                                    9

## Page 10

Relative COM Comparison with Proposed
Channels
• The assumed AUI C2M BER targets
 were 1E-5, 2E-5, 5E-5, 8E-5
     • Much less interest in 1E-4
• Of course, the reported COM
  results will change depending on
  the channel, Cd, Cp, host and
 module package trace lengths,
  reference receiver model
  architecture & settings, etc.                                   https://www.ieee802.org/3/dj/public/adhoc/electrical/23_0420/straw_polls_3df_elec_adhoc_230420.pdf
• One package scenario: 30mm +
 8mm (~9 dB IL)


                                                              IEEE P802.3dj Task Force, May 2023                                                  10

## Page 11

Fit IL (dB)    <= 16   16 < X <= 28    > 28         Max    Q3   Med   Q1    MINA Relative Comparison          COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5     ERL   19.19   13.46   12.79   12.02   10.29

                                                                            Medium Loss AUI
                                                                     C2M Candidates

                                                                                                      These channels need
                                                                                           more equalization
                                                                                                                                     (class III or better)
                                                                                                         than the others
                                                                                              High Loss AUI
                                                                     C2M Candidates


                                                                                                       These channels
                                                                                                               could work with a
                                                                                      Medium complexity
                                                                                                                        Equalizer (class I-II)

                                                                            Medium Loss AUI
                                                                     C2M Candidates  •   This presentation does not intend to propose any channel specifications
  •  The relative ERL, ICN, and ICR are compared under largely channel commonality:       Package loss is ~7dB per 30mm, ~9dB total for 30mm+8mm.
                                                                                                                                        Source: https://www.ieee802.org/3/df/public/22_11/benartsi_3df_01a_2211.pdf          •  OSFP connector (possibly from the same contributor)
          •   Host type: CONV PCB (except one is NCC)           IEEE P802.3dj Task Force, May 2023                                                  11

## Page 12

A Relative Comparison – Focus on Class I



                                                                                                         Class I EQ is not
                                                                                                    strong enough
                                                                                                    to pass most of the
                                                                                                            available channels,
                                                                                                       regardless of the
                                                                                 BER target





  •   This presentation does not intend to propose any channel specifications
  •  The relative ERL, ICN, and ICR are compared under largely channel commonality:       Package loss is ~7dB per 30mm, ~9dB total for 30mm+8mm.
                                                                                                                                        Source: https://www.ieee802.org/3/df/public/22_11/benartsi_3df_01a_2211.pdf          •  OSFP connector (possibly from the same contributor)
          •   Host type: CONV PCB (except one is NCC)           IEEE P802.3dj Task Force, May 2023                                                  12

## Page 13

A Relative Comparison – Focus on Class II



                                                                                                         Class II EQ is ok for
                                                                             some medium-loss
                                                                                        AUI channels.
                                                                                                         Class II EQ is not
                                                                                                    strong enough for
                                                                                                          higher-loss AUI
                                                                                               channels





  •   This presentation does not intend to propose any channel specifications
  •  The relative ERL, ICN, and ICR are compared under largely channel commonality:       Package loss is ~7dB per 30mm, ~9dB total for 30mm+8mm.
                                                                                                                                        Source: https://www.ieee802.org/3/df/public/22_11/benartsi_3df_01a_2211.pdf          •  OSFP connector (possibly from the same contributor)
          •   Host type: CONV PCB (except one is NCC)           IEEE P802.3dj Task Force, May 2023                                                  13

## Page 14

A Relative Comparison – Focus on Class III



                                                                                                         Class III EQ covers
                                                                                    most of the
                                                                                                            available channels,
                                                                                                       regardless of BER
                                                                                                         target





  •   This presentation does not intend to propose any channel specifications
  •  The relative ERL, ICN, and ICR are compared under largely channel commonality:       Package loss is ~7dB per 30mm, ~9dB total for 30mm+8mm.
                                                                                                                                        Source: https://www.ieee802.org/3/df/public/22_11/benartsi_3df_01a_2211.pdf          •  OSFP connector (possibly from the same contributor)
          •   Host type: CONV PCB (except one is NCC)           IEEE P802.3dj Task Force, May 2023                                                  14

## Page 15

A Relative Comparison – Focus on Class IV



                                                                                                         Class IV EQ make
                                                                                                     nearly every
                                                                                             channel pass





  •   This presentation does not intend to propose any channel specifications
  •  The relative ERL, ICN, and ICR are compared under largely channel commonality:       Package loss is ~7dB per 30mm, ~9dB total for 30mm+8mm.
                                                                                                                                        Source: https://www.ieee802.org/3/df/public/22_11/benartsi_3df_01a_2211.pdf          •  OSFP connector (possibly from the same contributor)
          •   Host type: CONV PCB (except one is NCC)           IEEE P802.3dj Task Force, May 2023                                                  15

## Page 16

Summary

• Established several “classes” of reference equalizers for relative
 comparison purposes
     • “Mild” (Class I) to “spicy” (Class IV)
• Selectively reduced the number of AUI C2M channels for analysis in order
  to focus baseline proposal development efforts
• Provided a relative comparison using COM with these reduced channels
     • Class I EQ is not strong enough to pass most of the available channels, regardless of
     the BER target
     • Class II EQ is ok for some medium-loss AUI channels. Class II EQ is not strong enough
      for higher-loss AUI channels
     • Class III EQ covers most of the available channels, regardless of BER target
     • Class IV EQ make nearly every channel pass


                                                              IEEE P802.3dj Task Force, May 2023                                                  16

## Page 17

Thanks!





                                                              IEEE P802.3dj Task Force, May 2023                                                  17

## Page 18

BACKUP





                                                              IEEE P802.3dj Task Force, May 2023                                                  18

## Page 19

COM Reference Sheets for Class I/II/III/IV





                                    *

                                                            *





*ERL and ICN parameters
** Make changes of Class I/II/III/VI based on parameters listed in slide 6

                                                              IEEE P802.3dj Task Force, May 2023                                                  19

## Page 20

AUI C2M Loss Reminder

          Medium Loss AUI C2M                                             High Loss AUI C2M





•   Targets ~22 dB IL die-die                                                        •   Targets ~36 dB IL die-die
•  NPO and constrained loss FPP                                                  •   Primarily FPP
•  The COM reference transmitter and receiver models and                   •  Reference receiver and transmitter models leveraged from
   parameters are an evolution from 3ck, scaled to the higher               3ck backplane and copper cable, scaled appropriately
    signaling rate                                                                                          https://www.ieee802.org/3/df/public/22_11/lusted_3df_02_2211.pdf
       https://www.ieee802.org/3/df/public/22_11/lusted_3df_03a_2211.pdf
                                                                       IEEE P802.3dj Task Force, May 2023                                                  20

## Page 21

C2M Channel Summaries (1/3)

  • TP0 to TP1a IL range from
   10.35dB to 29.56dB in
  two different model
   variants
      • Host PCB length
      • Host PCB impedance





Contribution: akinwale_3df_elec_01_220921
Channel: akinwale_3df_01_2209, akinwale_3df_02_2209,
akinwale_3df_03_2209

                                                                 IEEE P802.3dj Task Force, May 2023                                                  21

## Page 22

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
                                                                 IEEE P802.3dj Task Force, May 2023                                                  22

## Page 23

C2M Channel Summaries (3/3)

  • TP0 to TP1a IL range from
   7.54dB to 19.18dB in two
    different model variants
       • Host type
       • Host PCB length





Contribution: tracy_3df_02_2211
Channel: tracy_3df_02_2211_sparameters


                                                                 IEEE P802.3dj Task Force, May 2023                                                  23

## Page 24

Coarse Selection via Impedance Corner

• TP1a-die (host) TDR
    • Impedance mismatch among MCB-Conn-HCB in akinwale_3df_01_2209
    (85Ohm) and akinwale_3df_03_2209 (100Ohm) are greater than 10%



       akinwale_3df_03_2209/C2M_PCB_100ohms_13dB
                                                                                                                  tracy_3df_02_2211_C2M_CONV_7p6dB_HOST
                                                                 Rabinovich_C2M_200G_Paral_19mil_092122





         akinwale_3df_01_2209/C2M_PCB_85ohms_13dB                                                               Rabinovich_C2M_200G_Ortho_19mil_092122         akinwale_3df_02_2209/C2M_PCB_93ohms_13dB




                                                              IEEE P802.3dj Task Force, May 2023                                                  24

## Page 25

Two AUI C2M Host Losses





                                                                https://www.ieee802.org/3/df/public/22_10/motions_3df_221004.pdf
                                                              IEEE P802.3dj Task Force, May 2023                                                  25

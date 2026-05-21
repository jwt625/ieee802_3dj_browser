# 200G/lane AUI C2M IL target

## Page 1

1p0


200G/lane AUI C2M IL target

                  Kent Lusted, Intel Corporation





                                                      IEEE P802.3dj Task Force, September 2023                                                    1

## Page 2

Contributors

Contributors:
• Tobey P.-R. Li





                                                           IEEE P802.3dj Task Force, September 2023                                                 2

## Page 3

Goals

• The goal of this contribution is to help the Task Force identify a AUI
 C2M ILdd target
• For convenience, I will use
 ILdd from host die to module
  die
    • (ILdd die-die or ILdd bump-bump)





                                                               ran_3dj_01_2309


                                                           IEEE P802.3dj Task Force, September 2023                                                 3

## Page 4

Dependencies

• All related                               IL target
• Selecting two enables us to solve
  for the remaining one
• Refine as needed over time
                      AUI C2M

                BER Allocation          Reference EQ





                                                           IEEE P802.3dj Task Force, September 2023                                                 4

## Page 5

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
                                   li_dj_C2M_DesignA_Rev1_THRU                         CONV PCB     lim_3dj_01_2307 (1x)
     lim_3dj_02_2307 (1x)                                   li_dj_C2M_DesignB_Rev1_THRU                         CONV PCB
     Weaver_3dj_elec_02_230831      C2M_A_OSFP224_Bin_host_PCB_25C_thru_TP0_....s4p         CONV PCB




https://www.ieee802.org/3/df/public/tools/index.html

                                                               IEEE P802.3dj Task Force, September 2023                                                 5

## Page 6

IL (dB)     <= 16   16 < X <= 28    > 28 A Relative Comparison: Part 1                                                                                              COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5
                                                                                             IL in these columns includes Class A pkg

                                                                                    Shifted down to align the
                                                             bump-bump IL numbers



IL
Channel
by
sorted
Channel




      Taken from: Lusted_3dj_02_2309             IEEE P802.3dj Task Force, September 2023              IL in these columns includes Class B pkg       6

## Page 7

IL (dB)     <= 16   16 < X <= 28    > 28 A Relative Comparison: Part 2
                                                                                             COM (dB)   >= 3.5   2.5 <= X < 3.5   < 2.5

                                                                                           Shifted down to align the
                                                                   bump-bump IL numbers



IL
Channel                             ~28 dB bump-bump
by
sorted                          ~30 dB

                             ~32 dBChannel

                             ~34 dB

                             ~36 dB

     Taken from: Lusted_3dj_02_2309                                                                      IEEE P802.3dj Task Force, September 2023                                                 7

## Page 8

Summary

• Recommend the TF chooses an initial AUI C2M ILdd target
• Refine as needed over time
• Straw polls on ILdd (die-die) target were requested





                                                           IEEE P802.3dj Task Force, September 2023                                                 8

## Page 9

Thanks!





                                                           IEEE P802.3dj Task Force, September 2023                                                 9

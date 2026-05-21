# Influence of module package on C2M interfaces

## Page 1

Influence of Module Package
    on C2M interfaces

                  Kent Lusted, Intel Corporation
                    Tobey P.-R. Li, MediaTek
                    Mau-Lin Wu, MediaTek





                                                      IEEE P802.3dj Task Force, November 2023                                                    1

## Page 2

Contributors & Supporters

Contributors:





                                                           IEEE P802.3dj Task Force, November 2023                                                 2

## Page 3

Goals

• Address module package assumption
• Provide results from COM 4.1 and the two package assumptions on a
 subset of channels
    • With module package
    • No module package





                                                           IEEE P802.3dj Task Force, November 2023                                                 3

## Page 4

Background

• In September 2023, TF provided feedback on the module-side
 package parameters used in the AUI C2M analysis
    • Analysis used
          • Class A host package with Class A module package
          • Class B host package with Class B module package
    • See: LINK TO PRESO HERE
• Offline discussions suggest that 200G/lane pluggable transceiver
 modules are trending towards “bare die attach” (e.g. no module
 package)





                                                           IEEE P802.3dj Task Force, November 2023                                                 4

## Page 5

Front Panel Pluggable (FPP) Diagram
     Host ASIC                                                                               Module DSP
     Package                                                                                               Die

                                                                                            Module DSP
                                                                                                        Package
                                     AUI C2M
   Host ASIC                                                               With module package
   Die

                                                                                           Module
                                       AUI C2M                                                                                          PCB
    Host PCB
                                                             No module package



                                                              Not to scale


                                                           IEEE P802.3dj Task Force, November 2023                                                 5

## Page 6

Reference EQ & Params Highlights – By Class

                                           No change from September
  • Class I/II/III
                                                                                                            802.3ck CR-like         Parameter    802.3ck C2M  802.3ck CR   802.3ck KR    802.3ck C2M-like      802.3ck CR-like                                                                                                      + MLSE
          DER_0          1E-5         1E-4         1E-4              2E-5                   2E-5                   2E-5
          SNR_TX          32.5         32.5         33             33                 33                 33
          R_LM           0.95         0.95         0.95             0.95                  0.95                  0.95
          TxFIR Length     4 (2 pre)     5 (3 pre)     5 (3 pre)        6 (4 pre)            6 (4 pre)            6 (4 pre)
            eta_0         4.10E-08      9E-09       8.2E-09          1.25E-08             1.25E-08             1.25E-08
          N_b           4          12          12              1                  1                  1
        ffe_pre_tap_len           -                  -                  -               4                  4                  4
       ffe_post_tap_len           -                  -                  -              24                 24                 24
          N_bg           0           3           3              0                        4                  6
            N_bf                   -           3           3              3                        5                  3
            N_f                    -          40          40             60                 60                 60
          MLSE           0           0           0              0                  0                  1
        Ref TX/RX Class      I           II          III
Note: these classes are starting points,        (Mild)                                             (Spicy!)
not specific recommendations.
                                                                IEEE P802.3dj Task Force, November 2023                                                 6

## Page 7

802.3dj C2M Channel Contributions

     Contribution                           Channel List                                                          Host Type
     rabinovich_3df_01_2209 (3x)             Rabinovich_C2M_200G_Ortho_[19, 67, 93]mil_092122_Thru.s4p           CONV PCB
     rabinovich_3dj_02_230116 (1x)           Rabinovich_C2M_200G_Ortho_135mil_011723_Thru.s4p
     rabinovich_3df_02_2209 (3x)             Rabinovich_C2M_200G_Paral_[19, 67, 93]mil_092122_Thru.s4p           CONV PCB
     rabinovich_3dj_03_230116 (1x)           Rabinovich_C2M_200G_Paral_135mil_011723_Thru.s4p
                                       C2M_TP0TP1a_XpYdB_PCBHost_3p7dB_THRU                       CONV PCB
    shanbhag_3dj_03_2305 (6x)
                                        C2M_TP0TP1a_XpYdB_CabledHost_7p85dB_THRU                      NCC
     akinwale_3dj_02_2307 (28x)             C2M_PCB_85ohms_XpYin_20230620_v3_thru1                       CONV PCB
     akinwale_3dj_03_2307 (27x)             C2M_PCB_93ohms_XpYin_20230620_v3_thru1                       CONV PCB
     akinwale_3dj_04_2307 (28x)             C2M_PCB_100ohms_XpYin_20230620_v3_thru1                      CONV PCB
                                         li_dj_C2M_DesignA_Rev1_THRU                                 CONV PCB    lim_3dj_01_2307 (1x)
    lim_3dj_02_2307 (1x)                   li_dj_C2M_DesignB_Rev1_THRU                                 CONV PCB
    lim_3dj_06_2309 (1x)                                          li_dj_C2M_DesignC_Rev1_THRU                                 CONV PCB
    Weaver_3dj_elec_02_230831 (16X)        C2M_A_OSFP224_Xin_host_PCB_YC_thru_TP0_....s4p                  CONV PCB
                                             PCB_Host_ball_ball_Xdb_set3                                  CONV PCB     Kareti_3dj_02_2309 (12x)                                              Cable_Host_ball_ball_Xdb_set3                                   NCC
    Gore_3dj_elec_02_231026 (18x)         C2M_Tp1a_N_twskew_A_PCB-X_mm_FO-Y_mm


https://www.ieee802.org/3/df/public/tools/index.html
                                                                IEEE P802.3dj Task Force, November 2023                                                 7

## Page 8

No change from SeptemberRecap lusted_3dj_02a_2309





                                                           IEEE P802.3dj Task Force, November 2023                                                 8

## Page 9

Focus on Class I EQ data for now

                                                                                            Host package loss (30 mm): ~7.34dBA Relative Comparison                            Module package loss (8 mm): ~2.36dB

                                                     With Module PKG         No Module PKG





                                                           IEEE P802.3dj Task Force, November 2023                                                 9

## Page 10

Sensitivity of Module Package: Class I EQ, all
channels, 2 host pkg length (15 & 30mm)
• Reflection reduction vs crosstalk attenuation
     • Removing the module package is beneficial for
       highly reflective channels at the sacrifice of ~-2dB                                                         SNR      achievable loss                                                         ISI
     • Module package can attenuate channel crosstalk
             • We do not model package crosstalk in COM


                                                         SNR
                                                                                                                                                                           Crosstalk



                                                           IEEE P802.3dj Task Force, November 2023                                                10

## Page 11

Delta COM: Class I EQ, Host Package = 30mm

• Most of channels can get positive gain due to loss & reflection
 reduction





                                                           IEEE P802.3dj Task Force, November 2023                                                11

## Page 12

Sensitivity: Class I EQ, all available channels
and 2 host package length (15 & 30 mm)





                 dCOM = COM (Zp1 = 0) – COM (Zp1 = 8)





                                                           IEEE P802.3dj Task Force, November 2023                                                12

## Page 13

Summary

• Provided results from COM 4.1 and the two package assumptions on
 a subset of channels
    • With module package
    • No module package
• Removing the module package does improve COM on most channels
 studied
• Looking towards 200G/lane AUI C2M baselines, do we keep the
 module package in or take it out?





                                                           IEEE P802.3dj Task Force, November 2023                                                13

## Page 14

Thanks!





                                                           IEEE P802.3dj Task Force, November 2023                                                14

## Page 15

BACKUP





                                                           IEEE P802.3dj Task Force, November 2023                                                15

## Page 16

COM Reference Sheets for “Add RX PKG”





                                                           IEEE P802.3dj Task Force, November 2023                                                16

## Page 17

COM Reference Sheets for “Remove RX PKG”





                                                           IEEE P802.3dj Task Force, November 2023                                                17

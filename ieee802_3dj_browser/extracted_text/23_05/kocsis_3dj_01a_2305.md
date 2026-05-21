# Copper Cable Channel Characteristics

## Page 1

Copper Cable
Channel Characteristics





Sam Kocsis
Michael Rowlands
Ali Hammoodi
Jose Paniagua





      ©2022 Amphenol Communications Solutions                                                                                                                                                                                                                       11

## Page 2

Contributors

• Jim Weaver, Arista Networks
• Jason Chan, Arista Networks
• Regee Petaja, Broadcom
• Chi Tu, Broadcom





                                                                        kocsis_3dj_01a_2305                                                              2

## Page 3

Overview

• Goal: To advance the progress of the copper cable objective towards a
  baseline with new channel contributions
     • Based on Passive Direct Attach Copper (DAC) implementations
     • Demonstrating 1m physical reach (and possibly beyond)
     • Using OSFP MDI, from OSFP MSA
     • Focused on the channel, not the component
• Presentation of the new channel models to the Task Force
• Brief assessment of the performance/quality of the new channels
• Compatibility of the copper cable objective with the anticipated “KR”
  objective and supporting analysis
     • mellitz_3dj_elec_04a_230504





                                                                        kocsis_3dj_01a_2305                                                              3

## Page 4

CR Copper Cable Objective





• Plots above from kocsis_b400g_01a_210826
• CR objective was proposed with the perspective of a “die-to-die” scheme


                                                                        kocsis_3dj_01a_2305                                                              4

## Page 5

CR Copper Cable Channels


       TP0                                                        TP5





• Contributed channels align with estimates from kocsis_b400g_01a_210826
• Contributed channels compatible with the “die-to-die” scheme


                                                                        kocsis_3dj_01a_2305                                                              5

## Page 6

CR Copper Cable Channel Configurations



Configuration  TP0 Side Host Loss  Copper Cable Length  TP5 Side Host Loss    TP0-TP5 Loss
               (dB@53.125GHz)            (m)          (dB@53.125GHz)   (dB@53.125GHz)
     1                8                  1                  8                 30.75
     2               10                 1                 10                34.51
     3                4                     1.5                 4                 26.65
     4                3                  1                  9                 26.74
     5                9                  1                  3                 26.74

  • Configurations 1 and 2 represent symmetric, switch-switch links
  • Configuration 3 represents case with physical reach >1.5m
  • Configurations 4 and 5 represent asymmetric, switch-server links

                              Package length adjusted to maintain 40dB “die-to-die” in each analysis



                                                                           kocsis_3dj_01a_2305                                                              6

## Page 7

CR Copper Cable Channel Model Components


   Host 1 BGA Grid    BGA breakout model from                          Host 2 BGA Grid
                        weaver_3dj_01_2303
                                    • 3mm PTH depth
                                    •  8mil vias, 5mil stubs

                                           Copper cable modeled
                                                       at room temperature
                                                                  • 26AWG
                                                                  •  “Uncorrelated” intra-pair skew





                                          OSFP Pin MapOSFP connector breakout is
modeled on an “MCB”                     60 59 58 57 56 55 54 53 52 51 50 49 48   47    46   45    44   43 42 41 40 39 38 37 36 35 34 33 32 31
                                           G   TX1  G   TX3  G   TX5  G   TX7  G MGMT VCC VCC MGMT G   RX8  G   RX6  G   RX4  G   RX2  G
implementation                         G   TX2  G   TX4  G   TX6  G   TX8  G MGMT VCC VCC MGMT G   RX7  G   RX5  G   RX3  G   RX1  G
•  Loss: ~1.3dB/in @53.125GHz      1  2  3  4  5  6  7  8  9  10 11 12 13   14    15   16    17   18 19 20 21 22 23 24 25 26 27 28 29 30
•  Stripline routing, blind vias


                                                                           kocsis_3dj_01a_2305                                                              7

## Page 8

CR Copper Cable Channels

• File naming convention: THRU Path

   KR-CR_CH[#]_[TP0SideHostLoss]dBHost_[Length]m26AWG_[TP5SideHostLoss]dBHost_THRU.s4p

                                  Port 1             Port 2

                  TP0                          TP5           All Models:
                                  Port 3             Port 4                                                                                                    • 50-ohm reference Z0
                                                                                                    • DC-100GHz
                                                                                                    • 10MHz steps• File naming convention: CROSSTALK Path


   KR-CR_CH[#]_[TP0SideHostLoss]dBHost_[Length]m26AWG_[TP5SideHostLoss]dBHost_[Xtalk][#].s4p

                                  Port 1             Port 2
                    Aggressor                                                TP5
                    Source                                  Port 3             Port 4





                                                                        kocsis_3dj_01a_2305                                                              8

## Page 9

CR Copper Cable Channel Model Nomenclature


THRU PATH
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_THRU.s4p          “kocsis_01_3dj_2305_01”


CROSSTALK PATH
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_FEXT1.s4p          Crosstalk modeled as shown on Slide 6
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_FEXT1a.s4p
                                                   FEXT1 duplicated for worst-case
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_FEXT2.s4p                                                                    victim-aggressor mapping in analysis
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_FEXT3.s4p
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_NEXT1.s4p
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_NEXT2.s4p
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_NEXT3.s4p
• KR-CR_CH01_8dBHost_1m26AWG_8dBHost_NEXT4.s4p





                                                                        kocsis_3dj_01a_2305                                                              9

## Page 10

KR-CR_CH01_8dBHost_1m26AWG_8dBHost





                                                      CH01 Summary
                                                                               IL @53.125GHz       30.75 dB
                                               RL (MAX DC-53.125GHz)   12.08 dB
                                                        ICR @53.125GHz       18.16 dB





                                                                     Plot notes:
                                                                                              • 50-ohm reference Z0
                                                                                              • MDXTALK (4FEXT + 4NEXT)





                                                                        kocsis_3dj_01a_2305                                                               10

## Page 11

KR-CR_CH02_10dBHost_1m26AWG_10dBHost





                                                      CH02 Summary
                                                                               IL @53.125GHz       34.51 dB
                                               RL (MAX DC-53.125GHz)   13.27 dB
                                                        ICR @53.125GHz       17.49 dB





                                                                     Plot notes:
                                                                                              • 50-ohm reference Z0
                                                                                              • MDXTALK (4FEXT + 4NEXT)





                                                                        kocsis_3dj_01a_2305                                                               11

## Page 12

KR-CR_CH03_4dBHost_1p5m26AWG_4dBHost





                                                      CH03 Summary
                                                                               IL @53.125GHz       26.65 dB
                                               RL (MAX DC-53.125GHz)   10.08 dB
                                                        ICR @53.125GHz       17.90 dB





                                                                     Plot notes:
                                                                                              • 50-ohm reference Z0
                                                                                              • MDXTALK (4FEXT + 4NEXT)





                                                                        kocsis_3dj_01a_2305                                                               12

## Page 13

KR-CR_CH04_3dBHost_1m26AWG_9dBHost





                                                      CH04 Summary
                                                                               IL @53.125GHz       26.74 dB
                                               RL (MAX DC-53.125GHz)    9.70 dB
                                                        ICR @53.125GHz       17.43 dB





                                                                     Plot notes:
                                                                                              • 50-ohm reference Z0
                                                                                              • MDXTALK (4FEXT + 4NEXT)





                                                                        kocsis_3dj_01a_2305                                                               13

## Page 14

KR-CR_CH05_9dBHost_1m26AWG_3dBHost





                                                      CH05 Summary
                                                                               IL @53.125GHz       26.74 dB
                                               RL (MAX DC-53.125GHz)    9.70 dB
                                                        ICR @53.125GHz       17.43 dB





                                                                     Plot notes:
                                                                                              • 50-ohm reference Z0
                                                                                              • MDXTALK (4FEXT + 4NEXT)





                                                                        kocsis_3dj_01a_2305                                                               14

## Page 15

COM Configuration (“Set 1”)

     Per mellitz_3dj_elec_04a_230504

                                                                    Table 93A-1 parameters                                                                                                       I/O control                                                                    Table 93A–3 parameters
    Parameter                                                                Setting                                                         Units         Information               DIAGNOSTICS                   1                  logical              Parameter                             Setting                              Units
        f_b                                                             106.25                                             GBd                             DISPLAY_WINDOW                 0                  logical       package_tl_gamma0_a1_a2          [0 0.0008455 0.000340225]
      f_min                                                               0.05                                                GHz                                 CSV_REPORT                   1                  logical             package_tl_tau                     0.00644805                     ns/mm
      Delta_f                                                               0.01                                                GHz                                   RESULT_DIR             .\results\CAKR_{date}\                        package_Z_c                [92 92 ; 70 70; 80 80; 100 100]             Ohm
      C_d                                                [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]                                     nF             [TX RX]                 SAVE_FIGURES                  0                  logical
        L_s                                                       [0.13 0.15 0.14; 0.13 0.15 0.14 ]                                     nH             [TX RX]                      Port Order                          [ 1 3 2 4 ]                                                           ICN parameters
      C_b                                                              [0.3e-4 0.3e-4 ]                                                  nF             [TX RX]                 RUNTAG                   KR_eval_                                      f_v                               0.278                             Fb
    z_p select                                                                                         [ 2 ]                                                                                  [test cases to run]         COM_CONTRIBUTION               0                  logical                       f_f                               0.278                             Fb
     z_p (TX)                                                          [6 31; 1 1; 1 1; 0.5 0.5]                            mm            [test cases]                                Operational                                                 f_n                               0.278                             Fb
    z_p (NEXT)                                                        [8 29; 1 1; 1 1; 0.5 0.5]                            mm            [test cases]              ERL Pass threshold                10              dB                     f_2                              61.625                         GHz
    z_p (FEXT)                                                        [6 31; 1 1; 1 1; 0.5 0.5]                            mm            [test cases]          COM Pass threshold                3               db                     A_ft                              0.450                         V
     z_p (RX)                                                         [8 29; 1 1; 1 1; 0.5 0.5]                            mm            [test cases]                  DER_0                     1.00E-04                                A_nt                              0.450                         V
PKG_Tx_FFE_preset                                                    0                                                                                                          T_r                      4.00E-03             ns
      C_p                                                              [0.5e-4 0.5e-4]                                                  nF             [TX RX]                  FORCE_TR                    1                  logical                                                  Floating Tap Control
      R_0                                                          50                                        Ohm                                  PMD_type                  C2C                               N_bg                             0                 0 1 2 or 3 groups
      R_d                                                                                           [ 45 45 ]                                      Ohm            [TX RX]                EW                       1                                  N_bf                             3                   taps per group
       A_v                                                              0.386                                              V              vp/vf=                            TDR and ERL options                                    N_f                             80                  UI span for floating taps
       A_fe                                                              0.386                                              V              vp/vf=                    TDR                       1                  logical              bmaxg                                0.2              max DFE value for floating taps
      A_ne                                                                   0.6                                               V                                        ERL                       1                  logical           B_float_RSS_MAX                           0.1                     rss tail tap limit
         L                                                           4                                                                                       ERL_ONLY                    0                 ns                   N_tail_start                         25                     (UI) start of tail taps limit
    M                                                          32                                                                                       TR_TDR                      0.01
                                                                                                       filter and Eq                                                                    N                      1000                logical                                                Receiver testing
         f_r                                                                 0.58                                                         *fb                                   TDR_Butterworth                 1                             RX_CALIBRATION                        0                                     logical
         c(0)                                                                0.55                                                                  min                        beta_x                      0                                Sigma BBN step                        5.00E-03                        V
         c(-1)                                                                     [-0.4:0.02:0]                                                                    [min:step:max]                   rho_x                      0.618
         c(-2)                                                                    [0:0.02:0.1]                                                                    [min:step:max]            TDR_W_TXPKG                  0                UI
         c(-3)                                                         0                                                                         [min:step:max]                 N_bx                      20                                                      Seletions (rectangle, gaussian,dual_rayleigh,triangle
         c(-4)                                                         0                                                                         [min:step:max]                 fixture delay time                         [ 0 0 ]                        Histogram_Window_Weight                   gaussian                             selection
         c(1)                                                                     [-0.2:0.05:0]                                                                    [min:step:max]             Tukey_Window                  1                                   Qr                                0.02                               UI
      N_b                                                          1                                                          UI                                                        Noise, jitter                          UI                                                                     Filter: Rx FFE
    b_max(1)                                                             0.75                                                                           As/dffe1                     sigma_RJ                      0.01               UI               ffe_pre_tap_len                        6                                UI
  b_max(2..N_b)                                                           0.15                                                                      As/dfe2..N_b                A_DD                        0.02           V^2/GHz            ffe_post_tap_len                       60                                UI
     b_min(1)                                                        0                                                                            As/dffe1                      eta_0                     4.00E-09           dB               ffe_tap_step_size                        0
  b_min(2..N_b)                                                              -0.15                                                         S           As/dfe2..N_b                 SNR_TX                     33                              ffe_main_cursor_min                      1
      g_DC                                                                       [-15:1:-3]                                                dB          [min:step:max]               R_LM                       0.95                              ffe_pre_tap1_max                       1
         f_z                                                              25.16                                               GHz                             11-2022 BenArtsi pkg                                                     ffe_post_tap1_max                       1
       f_p1                                                              40.00                                               GHz                                   highlighted are under re-consideration                                        ffe_tapn_max                         1
       f_p2                                                              56.00                                               GHz                                      Parameter                      Setting              Units                ffe_backoff                          0
    g_DC_HP                                                                       [-5:1:0]                                                                      [min:step:max]                MLSE                      1                  logical
     f_HP_PZ                                                        1.328125                                              GHz
    Butterworth                                                      1                                                                     logical          include in fr
   Raised_Cosine                                                     0                                                                     logical          include in fr
     RC_Start                                                        5.31E+10                                                  Hz         start freq for RCos
     RC_end                                                         6.16E+10                                                  Hz       end freq for RCos

                                 Package length adjusted to maintain 40dB “die-to-die” in each analysis

                                                                                kocsis_3dj_01a_2305                                                               15

## Page 16

COM Configuration (“Set 2”)

     Per mellitz_3dj_elec_04a_230504

                                                                    Table 93A-1 parameters                                                                                                       I/O control                                                                    Table 93A–3 parameters
    Parameter                                                                Setting                                                         Units         Information               DIAGNOSTICS                   1                  logical              Parameter                             Setting                              Units
        f_b                                                             106.25                                             GBd                             DISPLAY_WINDOW                 1                  logical       package_tl_gamma0_a1_a2            [0.0005 0.00089 0.0002]
      f_min                                                               0.05                                                GHz                                 CSV_REPORT                   0                  logical             package_tl_tau                       0.006141                     ns/mm
      Delta_f                                                               0.01                                                GHz                                   RESULT_DIR             .\results\CAKR_{date}\                        package_Z_c                     [87.5 87.5 ; 92.5 92.5]               Ohm
      C_d                                               [0.4e-4 0.9e-4 1.1e-4 ; 0.4e-4 0.9e-4 1.1e-4 ]                                     nF             [TX RX]                 SAVE_FIGURES                  0                  logical
        L_s                                                       [0.13 0.15 0.14; 0.13 0.15 0.14 ]                                     nH             [TX RX]                      Port Order                          [ 1 3 2 4 ]                                                           ICN parameters
      C_b                                                              [0.3e-4 0.3e-4 ]                                                  nF             [TX RX]                 RUNTAG                   KR_eval_                                      f_v                               0.528                             Fb
    z_p select                                                                                         [ 2 ]                                                                                  [test cases to run]         COM_CONTRIBUTION               0                  logical                       f_f                               0.528                             Fb
     z_p (TX)                                                         [12 31; 1.8 1.8]                              mm            [test cases]                                Operational                                                 f_n                               0.528                             Fb
    z_p (NEXT)                                                        [12 29; 1.8 1.8]                              mm            [test cases]              ERL Pass threshold                10              dB                     f_2                              80.000                         GHz
    z_p (FEXT)                                                        [12 31; 1.8 1.8]                              mm            [test cases]          COM Pass threshold                3               db                     A_ft                              0.600                         V
     z_p (RX)                                                         [12 29; 1.8 1.8]                              mm            [test cases]                  DER_0                     1.00E-04                                A_nt                              0.600                         V
PKG_Tx_FFE_preset                                                    0                                                                                                          T_r                      4.00E-03             ns
      C_p                                                              [0.4e-4 0.4e-4]                                                  nF             [TX RX]                  FORCE_TR                    1                  logical                                                  Floating Tap Control
      R_0                                                          50                                        Ohm                                        Local Search                   2                                N_bg                             4                 0 1 2 or 3 groups
      R_d                                                             [46.25 46.25]                                    Ohm            [TX RX]              BREAD_CRUMBS                 1                  logical                N_bf                             5                   taps per group
       A_v                                                              0.413                                              V              vp/vf=                 PLOT_CM                    0                                    N_f                             60                  UI span for floating taps
       A_fe                                                              0.413                                              V              vp/vf=                            TDR and ERL options                               bmaxg                              0.05              max DFE value for floating taps
      A_ne                                                              0.608                                              V                                    TDR                       1                  logical           B_float_RSS_MAX                         0.02                     rss tail tap limit
  AC_CM_RMS                                                      0                                                V              [test cases]                    ERL                       1                  logical                 N_tail_start                         50                     (UI) start of tail taps limit
         L                                                           4                                                                                       ERL_ONLY                    0                 ns
    M                                                          32                                                                                       TR_TDR                      0.01                                                                   Receiver testing
                                                                                                       filter and Eq                                                                    N                      3500                logical           RX_CALIBRATION                        0                                     logical
         f_r                                                                    0.5                                                          *fb                                         beta_x                      0                                Sigma BBN step                        5.00E-03                        V
         c(0)                                                                0.54                                                                  min                        rho_x                      0.618
         c(-1)                                                                     [-0.4:0.02:0]                                                                    [min:step:max]            TDR_W_TXPKG                  0
         c(-2)                                                                  [0:0.02:0.16]                                                                    [min:step:max]                 N_bx                      21                UI                                   Seletions (rectangle, gaussian,dual_rayleigh,triangle
         c(-3)                                                                     [-0.1:0.02:0]                                                                    [min:step:max]                 fixture delay time                         [ 0 0 ]                        Histogram_Window_Weight                   gaussian                             selection
         c(-4)                                                                    [0:0.02:0.1]                                                                    [min:step:max]
         c(-5)                                                         0                                                                         [min:step:max]             Tukey_Window                  1                                   Qr                                0.02                               UI
         c(-6)                                                         0                                                                         [min:step:max]                                     Noise, jitter                                                                                                     Filter: Rx FFE
         c(1)                                                                     [-0.2:0.02:0]                                                                    [min:step:max]                  sigma_RJ                      0.01               UI               ffe_pre_tap_len                        6                                UI
      N_b                                                          1                                                          UI                                  A_DD                        0.02               UI               ffe_post_tap_len                       24                                UI
    b_max(1)                                                             0.85                                                                           As/dffe1                      eta_0                     5.00E-09         V^2/GHz            ffe_tap_step_size                        0
  b_max(2..N_b)                                                         [0.3 0.2*ones(1,22)]                                                               As/dfe2..N_b                 SNR_TX                     33              dB            ffe_main_cursor_min                         0.7
     b_min(1)                                                        0                                                                            As/dffe1                 R_LM                       0.95                              ffe_pre_tap1_max                           0.7
  b_min(2..N_b)                                                           [-0.3 -0.2*ones(1,22)]                                                               As/dfe2..N_b         11-2022 BenArtsi pkg                                                     ffe_post_tap1_max                          0.7
      g_DC                                                                      [-20:1:0]                                                dB          [min:step:max]          highlighted are under re-consideration                                        ffe_tapn_max                             0.7
         f_z                                                              42.50                                               GHz                                      Parameter                      Setting              Units                ffe_backoff                          0
       f_p1                                                              42.50                                               GHz                                   MLSE                      1                  logical
       f_p2                                                            106.25                                               GHz
    g_DC_HP                                                                       [-6:1:0]                                                                      [min:step:max]
     f_HP_PZ                                                        0.6640625                                              GHz
    Butterworth                                                      1                                                                     logical          include in fr
   Raised_Cosine                                                     0                                                                     logical          include in fr
     RC_Start                                                        5.31E+10                                                  Hz         start freq for RCos
     RC_end                                                         5.31E+10                                                  Hz       end freq for RCos
                                 Package length adjusted to maintain 40dB “die-to-die” in each analysis

                                                                                kocsis_3dj_01a_2305                                                               16

## Page 17

CR Copper Cable Channel Configurations



Configuration     TP0-TP5 Loss      Package Length     Package Length      Die-Die Loss
               (dB@53.125GHz)      (“Set 1”, Tx/Rx)       (“Set 2”, Tx/Rx)    (dB@53.125GHz)
     1               30.75         23mm / 21mm      26mm / 24mm        41.72 / 39.91
     2               34.51         14mm / 12mm      16mm / 14mm        41.67 / 40.71
     3               26.65         32mm / 30mm      37mm / 35mm        41.38 / 39.17
     4               26.74         6mm / 56mm       6mm / 66mm        41.33 / 39.22
     5               26.74         32mm / 30mm      37mm / 35mm        41.37 / 39.13

  • Package Model for “Set 1” is ~0.18dB/mm @53.125GHz
  • Package Model for “Set 2” is ~0.21dB/mm @53.125GHz





                                                                           kocsis_3dj_01a_2305                                                               17

## Page 18

CR Copper Cable Channel COM Results





• Solution space exists, but more work is needed to refine COM parameters
 and budget allocation for a baseline proposal


                                                                        kocsis_3dj_01a_2305                                                               18

## Page 19

Summary

• Results presented for new copper cable channel models
     • Informative only, not a proposal for a baseline
• Demonstrated compatibility of the copper cable objective with the
  anticipated “KR” objective and supporting analysis
     • mellitz_3dj_elec_04a_230504
• CR baseline should consider multiple channel configurations
     • Symmetric and Asymmetric links
     • Balance Package and Host
• More work is needed to refine COM parameters and budget allocation
  for a baseline proposal
     • Specific attention needed on the “short” Package, “short” Host case





                                                                        kocsis_3dj_01a_2305                                                               19

## Page 20

Thank You





                                                                                                      20

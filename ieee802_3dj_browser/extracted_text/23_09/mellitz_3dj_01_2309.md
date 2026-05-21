# Brief on aspects of COM configuration for 200 Gb/s PAM 4 - How to get what you want!

## Page 1

Brief on aspects of COM configuration for 200 Gb/s PAM 4

How to get what you want!




Richard Mellitz, Samtec
September 2023

Campinas, Brazil





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Contents

Intent, Thumbnail, and Caveats
KR/CR and C2M splash shots
Parameter organization
     • Operational Section: KR/CR & C2M
     • Rx FFE Section
     • Tx FFE, Fixed Tap DFE, and Rx Filter Section
     • Die Source Drive Section
     • Floating DFE Taps Section
     • Package Section
     • Continuous Time Filter (CTF) Section
     • Noise and Jitter Section
     • CR Added Host Interconnect Section
     • Frequency Domain Section
     • Control Section (in backup)



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       2

## Page 3

Intent, Thumbnail, and Caveats

This presentation is relevant for IEEE802.3dj 200Gb/s per lane
Values in the COM configuration spreadsheet are only starting points
      •  In general, values may be considered conservative estimates
      • The idea is to start relative channel design evaluation
               •  Understand this is unofficial and parameters will change
COM spreadsheet is organized as adjacent cell pairs
      • The left cell is a keyword, and the right is its value
      • The pair is position independent
The name of the COM configuration tab name must be “COM_Settings”
What is included
      • How parameters interact
      • Which parameters need refinement and proposals for baseline
What is not included
      •  Individual syntax and detailed descriptions
What is needed
      •  baseline proposals or straw polls for sections as listed in the following slides


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       3

## Page 4

KR/CR tp0d to tp5d starting point

       S P L A S H V I E W





                              Table 93A-1 parameters                                                         I/O control                                                                 Table 93A–3 parameters                                     SAVE_CONFIG2MAT              0
  Parameter                        Setting                     Units   Information         DIAGNOSTICS                 1                   logical             Parameter                             Setting                    Units      Information                                         Receiver testing
     f_b                         106.25                 GBd                  DISPLAY_WINDOW               1                   logical     package_tl_gamma0_a1_a2          [0 0.0008455 0.000340225]                                       RX_CALIBRATION               0                            logical
    f_min                          0.05                   GHz                     CSV_REPORT                 0                   logical            package_tl_tau                     0.00644805             ns/mm                            Sigma BBN step              5.00E-03                  V
    Delta_f                          0.01                   GHz                       RESULT_DIR        .\results\CACR_set1_{date}\                     package_Z_c                [92 92 ; 70 70; 80 80; 100 100]      Ohm                                                    ICN parameters
    C_d         [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]    nF       [TX RX]           SAVE_FIGURES                 0                   logical             z_p select                                        [ 1 2 3 ]                                [test cases to run]                  f_v                     0.278                      Fb
     L_s                [0.13 0.15 0.14; 0.13 0.15 0.14 ]         nH       [TX RX]               Port Order                        [ 1 3 2 4 ]                               z_p (TX)                    [ 6 31 41 ; 1 1 1; 1 1 1 ; 0.5 0.5 0.5  ]   mm        [test cases]                        f_f                     0.278                      Fb
    C_b                       [0.3e-4 0.3e-4 ]                 nF       [TX RX]           RUNTAG               KR_set1_eval_                            z_p (NEXT)                  [ 8 29 39 ; 1 1 1; 1 1 1 ;0.5 0.5 0.5  ]   mm        [test cases]                    f_n                     0.278                      Fb
    R_0                         50                Ohm                COM_CONTRIBUTION              1                   logical             z_p (FEXT)                  [ 6 31 41 ; 1 1 1; 1 1 1 ; 0.5 0.5 0.5  ]   mm        [test cases]                    f_2                    61.625                   GHz
    R_d                                     [ 45 45]              Ohm     [TX RX]                                                                              z_p (RX)                    [ 8 29 39 ; 1 1 1; 1 1 1 ;0.5 0.5 0.5  ]   mm        [test cases]                    A_ft                     0.450                   V
     A_v                          0.386                  V        vp/vf=                       TDR and ERL options                               C_p                            [0.5e-4 0.5e-4]               nF         [TX RX]                   A_nt                     0.450                   V
     A_fe                          0.386                  V        vp/vf=              TDR                     1                   logical
    A_ne                             0.6                   V                            ERL                     1                   logical                                                               Filter: Rx FFE                                                   Parameter                   Setting
       L                           4                                              ERL_ONLY                  0                  ns             ffe_pre_tap_len                        6                      UI                         board_tl_gamma0_a1_a2  0 6.44084e-4 3.6036e-05       1.4 db/in @ 53.125G
   M                          32                                              TR_TDR                     0.01                               ffe_post_tap_len                       25                      UI                                  board_tl_tau               5.790E-03               ns/mm
                                                 filter and Eq                                   N                     4000                 logical           ffe_tap_step_size                       0                                                         board_Z_c                 100                Ohm
      f_r                            0.58                       *fb                      TDR_Butterworth               1                              ffe_main_cursor_min                         0.7                                                        z_bp (TX)                  32              mm
      c(0)                           0.55                              min                 beta_x                    0                              ffe_pre_tap1_max                           0.7                                                      z_bp (NEXT)                 32              mm
      c(-1)                                 [ -0.3:0.05:0 ]                         [min:step:max]            rho_x                     0.618                            ffe_post_tap1_max                          0.7                                                       z_bp (FEXT)                 32              mm
      c(-2)                                  [  0:.05:0.1 ]                         [min:step:max]       TDR_W_TXPKG                0                 UI             ffe_tapn_max                             0.7                                                        z_bp (RX)                  32              mm
      c(-3)                         0                               [min:step:max]           N_bx                    20                                                                                                                       C_0                     [0.2e-4 0]                    nF
      c(-4)                         0                               [min:step:max]         fixture delay time                       [ 0 0 ]                                                                  Operational                                                  C_1                     [0.2e-4 0]                    nF
      c(1)                         0                               [min:step:max]       Tukey_Window                1                             ERL Pass threshold                       10                   dB                                  Include PCB                 0                            logical
    N_b                         1                        UI                                                Noise, jitter                     COM Pass threshold                      3                    db                                             Seletions (rectangle, gaussian,dual_rayleigh,triangle
  b_max(1)                         0.75                                As/dffe1              sigma_RJ                    0.01                UI               DER_0                            1.00E-04                                           Histogram_Window_Weight         gaussian                     selection
b_max(2..N_b)                        0.3                              As/dfe2..N_b           A_DD                      0.02            V^2/GHz                T_r                             0.00400                    ns                                  Qr                       0.02                        UI
   b_min(1)                       0                                  As/dffe1               eta_0                   4.00E-09            dB             FORCE_TR                          1                         logical
b_min(2..N_b)                       -0.15                       S     As/dfe2..N_b           SNR_TX                   33                             PMD_type                        C2C                                                                                        Floating Tap Control
    g_DC                            [-15:1:-3]                  dB   [min:step:max]          R_LM                      0.95                        EW                             1                                                    N_bg                    0          0 1 2 or 3 groups
      f_z                           25.16                  GHz                                                                              MLSE                            0                         logical                                N_bf                    4           taps per group
     f_p1                          40.00                  GHz                                                                                             ts_anchor                          1                                                         N_f                    80          UI span for floating taps
     f_p2                          56.00                  GHz                    benartsi_3df_01a_2211                                              sample_adjustment                                  [ -8 8 ]                                                 bmaxg                      0.2        max DFE value for floating taps
  g_DC_HP                            [-5:1:0]                            [min:step:max]      mli_3df_02_220316                                                      Local Search                         2                                                   B_float_RSS_MAX                 0.1            rss tail tap limit
   f_HP_PZ                      1.328125                 GHz                                                                                                                                                                                                                       N_tail_start                 25            (UI) start of tail taps limit





         IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       4

## Page 5

C2M tp0d toTP1a at die starting point

      S P L A S H V I E W





                                Table 93A-1 parameters                                                                 I/O control                                                                                 Table 93A–3 parameters                                               SAVE_CONFIG2MAT                0
  Parameter                           Setting                      Units     Information                DIAGNOSTICS                   1                logical             Parameter                             Setting                                Units                 Information                                                Receiver testing
      f_b                            106.25                 GBd                          DISPLAY_WINDOW                1                logical     package_tl_gamma0_a1_a2          [0 0.0008455 0.000340225]                                                              RX_CALIBRATION                 0                                logical
    f_min                             0.05                   GHz                              CSV_REPORT                   1                logical            package_tl_tau                     0.00644805                      ns/mm                                          Sigma BBN step                5.00E-03                    V
    Delta_f                            0.01                   GHz                                RESULT_DIR             .\results\C2M_{date}\                     package_Z_c                [92 92 ; 70 70; 80 80; 100 100]              Ohm                                                                    ICN parameters
     C_d           [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]     nF         [TX RX]                  SAVE_FIGURES                  0                logical             z_p select                                        [ 1 2 3]                                                           [test cases to run]                     f_v                       0.588                         Fb
      L_s                  [0.13 0.15 0.14; 0.13 0.15 0.14 ]         nH         [TX RX]                       Port Order                          [ 1 3 2 4 ]                             z_p (TX)                    [ 6 31 41 ; 1 1 1; 1 1 1 ; 0.5 0.5 0.5  ]         mm                     [test cases]                            f_f                       0.278                         Fb
     C_b                          [0.3e-4 0.3e-4 ]                 nF         [TX RX]                  RUNTAG         C2M TP1a_COM_model                     z_p (NEXT)                         [ 8 8 8; 0 0 0 ; 0 0 0  ; 0 0 0   ]            mm                     [test cases]                       f_n                       0.278                         Fb
     R_0                           50                Ohm                         COM_CONTRIBUTION               1               logical              z_p (FEXT)                  [ 6 31 41 ; 1 1 1; 1 1 1 ; 0.5 0.5 0.5  ]         mm                     [test cases]                        f_2                      61.625                     GHz
     R_d                                         [ 45 45]              Ohm        [TX RX]                                                                                     z_p (RX)                           [ 8 8 8; 0 0 0 ; 0 0 0  ; 0 0 0   ]            mm                     [test cases]                        A_ft                       0.450                      V
     A_v                            0.386                   V          vp/vf=                            TDR and ERL options                                C_p                            [0.5e-4 0.5e-4]                          nF                     [TX RX]                      A_nt                      0.450                      V
     A_fe                            0.386                   V          vp/vf=                     TDR                       1                logical
    A_ne                               0.6                    V                                      ERL                       1                logical                                                                              Filter: Rx FFE                                                                Parameter                     Setting
       L                            4                                                       ERL_ONLY                    0               ns             ffe_pre_tap_len                        6                                  UI                                      board_tl_gamma0_a1_a2    [0 6.44084e-4 3.6036e-05]         1.4 db/in @ 53.125G
   M                            32                                                       TR_TDR                      0.01                             ffe_post_tap_len                       25                                 UI                                                 board_tl_tau                 5.790E-03                  ns/mm
                                                   filter and Eq                                          N                      2000              logical           ffe_tap_step_size                       0                                                                                  board_Z_c                   100                  Ohm
       f_r                              0.58                       *fb                                TDR_Butterworth                 1                           ffe_main_cursor_min                         0.7                                                                                z_bp (TX)                    32                mm
      c(0)                              0.55                                min                         beta_x                     0                            ffe_pre_tap1_max                           0.7                                                                               z_bp (NEXT)                   32                mm
      c(-1)                                     [ -0.3:0.05:0 ]                           [min:step:max]                    rho_x                      0.618                         ffe_post_tap1_max                          0.7                                                                               z_bp (FEXT)                   32                mm
      c(-2)                                     [  0:.05:0.1 ]                            [min:step:max]             TDR_W_TXPKG                  0               UI             ffe_tapn_max                             0.7                                                                                z_bp (RX)                    32                mm
      c(-3)                           0                                 [min:step:max]                  N_bx                      0                                                                                                                                            C_0                       [0.2e-4 0]                       nF
      c(-4)                           0                                 [min:step:max]                   fixture delay time                         [ 0 0 ]                                                                           Operational                                                                C_1                       [0.2e-4 0]                       nF
      c(1)                           0                                 [min:step:max]              Tukey_Window                  1                          ERL Pass threshold                       10                             dB                                                 Include PCB                   0                               logical
    N_b                           1                         UI                                                        Noise, jitter                       COM Pass threshold                       3                              db                                                                Seletions (rectangle, gaussian,dual_rayleigh,triangle
  b_max(1)                           0.75                                   As/dffe1                      sigma_RJ                      0.01             UI          VEC Pass threshold                       10                              db                                     Histogram_Window_Weight           gaussian                        selection
b_max(2..N_b)                          0.3                                As/dfe2..N_b                 A_DD                       0.02             UI               DER_0                            1.33E-05                                                                            Qr                        0.02                           UI
   b_min(1)                         0                                    As/dffe1                       eta_0                     1.25E-08        V^2/GHz                T_r                             4.00E-03                                ns                                                                                 Floating Tap Control
b_min(2..N_b)                          -0.15                       S       As/dfe2..N_b                  SNR_TX                     33            dB             FORCE_TR                          1                                        logical                                          N_bg                      0             0 1 2 or 3 groups
    g_DC                               [-15:1:-3]                  dB     [min:step:max]                R_LM                       0.95                          Min_VEO_Test                         0                       mV                                               N_bf                      4               taps per group
      f_z                             25.16                   GHz                                                                                        PMD_type                        C2C                                                                                N_f                      80             UI span for floating taps
     f_p1                            40.00                   GHz                                                                                         EH_min                           5                                 Value                                         bmaxg                        0.2          max DFE value for floating taps
     f_p2                            56.00                   GHz                                                                                    EH_max                          1000                               Value                                        B_float_RSS_MAX                   0.1                rss tail tap limit
  g_DC_HP                              [-5:1:0]                               [min:step:max]                                                                       T_O                             50                          mUI                                                     N_tail_start                   25                (UI) start of tail taps limit
   f_HP_PZ                        1.328125                 GHz                                                                                          samples_for_C2M                       100                             samples/UI
                                                                                                                                                                           ts_anchor                           1                                                                            benartsi_3df_01a_2211
                                                                                                                                                                 sample_adjustment                                  [ - 8 8 ]                                                                           mli_3df_02_220316
                                                                                                                 EW                             1                                                                             ran_3dj_elec_02_230622
                                                                                                                                             MLSE                            0
                                                                                                                                                                                Local Search                          2

                              Previously COM for CM2 was not specified
                          Only used for standards development

        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       5

## Page 6

Operational Section: KR/CR


                      Operational
                                                                        •  Needs proposal for baseline ERL Pass threshold          10             dB
                                                                         •  Historical COM Pass threshold          3             dB
                                                                         • C2M will have different DER_0      DER_0              1.00E-04
                                                                         •  Needs proposal for baseline         T_r               0.00400             ns
     FORCE_TR              1                                •  Needed for backward compatibility

    PMD_type             C2C                              •  Default
     EW                 1                                ••  PlotsPlots eyeeye diagramdiagram atat DER_0DER_0
                                                                         ••  DoDo notnot useuse yetyet      MLSE                0

     ts_anchor              1                                ••  PulsePulse peakpeak anchoranchor
 sample_adjustment              [ -8 8 ]          samples     ••  DataData suggestsuggest +/-+/- 88 samplessamples isis enoughenough
     Local Search             2                                ••  SpeedsSpeeds upup executionexecution



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       6

## Page 7

Operational Section: C2M

 T H I S F O R E VA L U AT I O N AT T H E M O D U L E D I E

                             Operational
 ERL Pass threshold             10                   dB
COM Pass threshold             3                    db
VEC Pass threshold             10                   db            •  Enables VEC and EH to be reported
     DER_0                 1.33E-05                                     •  ran_3dj_elec_02_230622
        T_r                   4.00E-03                    ns
    FORCE_TR                 1                          logical
  Min_VEO_Test               0               mV
    PMD_type               C2C                                        •  Eventually this will be C2M
     EH_min                  5                      Value          C2C will use COM as pass/fail but
    EH_max                1000                    Value           because VEC threshold is specified VEC
      T_O                   50                  mUI          and EH will be reported
 samples_for_C2M             100                  samples/UI
                                                                                 •  Pulse peak anchor     ts_anchor                 1
                                                                                 •  Data suggest +/- 8 samples is enoughsample_adjustment                  [ - 8 8 ]
                                                                                 •  Plots eye diagram at DER_0     EW                    1
     MLSE                   0                                          •  Do not use yet
    Local Search                2                                          •  Speeds up execution

 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       7

## Page 8

Rx FFE Section – do not use with DFE > 1

    K R / C R A N D C 2 M

                        Filter: Rx FFE

   ffe_pre_tap_len       6                                           •  Number or pre cursor taps   Both 0
                                                                                                            disables Rx
                        Up to 60 has been
  ffe_post_tap_len      25                                                            FFE                                                                                       •  Number or post cursor taps                                   suggested
  ffe_tap_step_size      0                                           •  0 is infinite resolution

ffe_main_cursor_min     0.7

 ffe_pre_tap1_max      0.7                                                                                       Starting point.
                                                                             Proposals needed.
 ffe_post_tap1_max      0.7

   ffe_tapn_max         0.7



     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       8

## Page 9

Tx FFE, Fixed Tap DFE, and Rx Filter Section

 K R / C R A N D C 2 M


                                                                                •  f_r is the Butterworth filter cutoff
                                      filter and Eq                                   •  Trend values are between 0.5 and 0.6
      f_r                      0.58                 *fb                    •  This is used in combination with the CTF
      c(0)                     0.55                       min        •  Need proposals for baseline
      c(-1)                         [ -0.3:0.05:0 ]                 [min:step:max]  • When Rx FFE is used the Tx FFE has less effect
      c(-2)                         [  0:.05:0.1 ]                  [min:step:max]    on COM
                                                                                •  The compute time is direction proportional
                            0                       [min:step:max]
      c(-3)                                                            to the total number of FFE tap setting
      c(-4)                    0                       [min:step:max]  •  Need proposals for baseline
      c(1)                    0                       [min:step:max]        •  Number and range for Tx FFE

    N_b                    1                   UI
                                                                                •  Starting point is 1 DFE tap( N_b)  b_max(1)                   0.75                         As/dffe1
                                                                                •  b_max may be different when MLSE is used
b_max(2..N_b)                  0.3                       As/dfe2..N_b
                                                                                •  Need proposals for baseline
   b_min(1)                  0                          As/dffe1                                                                                •  Do not mix DFE with N_b >1 and Rx FFE
b_min(2..N_b)                 -0.15                 S   As/dfe2..N_b


  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       9

## Page 10

Floating DFE Taps Section

D I S A B L E  I F R X F F E  I S U S E D





                       Floating Tap Control
                                                                       •  N_bg = 0 disables       N_bg         0    0 1 2 or 3 groups

        N_bf          4    taps per group

         N_f          80   UI span for floating taps

      bmaxg          0.2  max DFE value for floating taps

  B_float_RSS_MAX    0.1    rss tail tap limit

      N_tail_start      25    (UI) start of tail taps limit





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

Die Source Drive Section:
Load and drive voltage for an ideal voltage source in a series
load (Rd) configuration

M L I _ 3 D F _ 0 2 _ 2 2 0 3 1 6  ( K R / C R A N D C 2 M )


    Parameter                         Setting                   Units  Information

        f_b                         106.25               GBd

      f_min                           0.05                 GHz
      Delta_f                          0.01                 GHz                    Die load model
                                                                     Values are trending and
      C_d         [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]  nF      [TX RX]
                                                             from mli_3df_02_220316
        L_s                [0.13 0.15 0.14; 0.13 0.15 0.14 ]       nH      [TX RX]

      C_b                        [0.3e-4 0.3e-4 ]               nF      [TX RX]
                                                                 Do not change R_0. COM now adjusts for s-parameter
      R_0                         50              Ohm                                                                                       reference
      R_d                                      [ 45 45]             Ohm     [TX RX]     These are computed from
       A_v                          0.386                 V       ~ Vf        package, die load, and Vf
       A_fe                          0.386                 V       ~ Vf        In general, if Vf is constant
      A_ne                             0.6                  V                lower R_d  lower A_v



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

Package Section:
 similar to benartsi_3df_01a_2211
  TA S K F O R C E R E S O L U T I O N N E E D E D



 Table 93A–3 parameters

        Parameter                             Setting                     Information

package_tl_gamma0_a1_a2           [0 0.0008455 0.000340225]

      package_tl_tau                     0.00644805

       package_Z_c                [92 92 ; 70 70; 80 80; 100 100]
        z_p select                                        [ 1 2 3 ]                      [test cases to run]              2 dB 7 dB 9 dB

         z_p (TX)                    [ 6 31 41 ; 1 1 1; 1 1 1 ; 0.5 0.5 0.5  ]        [test cases]
       z_p (NEXT)                  [ 8 29 39 ; 1 1 1; 1 1 1 ;0.5 0.5 0.5  ]        [test cases]      For C2M:  [ 8 8 8; 0 0 0 ; 0 0 0  ; 0 0 0   ]

        z_p (FEXT)                  [ 6 31 41 ; 1 1 1; 1 1 1 ; 0.5 0.5 0.5  ]        [test cases]
        z_p (RX)                    [ 8 29 39 ; 1 1 1; 1 1 1 ;0.5 0.5 0.5  ]        [test cases]      For C2M:  [ 8 8 8; 0 0 0 ; 0 0 0  ; 0 0 0   ]

         C_p                             [0.5e-4 0.5e-4]                    [TX RX]

         R_d                                           [ 45 45 ]                       [TX RX]





  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

Package Section:
similar to mli_3df_02_220316
TA S K F O R C E R E S O L U T I O N N E E D E D



 Table 93A–3 parameters

       Parameter                      Setting                       Units            Information

package_tl_gamma0_a1_a2     [0.0005 0.00089 0.0002]

      package_tl_tau                 0.006141                ns/mm

       package_Z_c              [87.5 87.5 ; 92.5 92.5 ]           Ohm
                                                                                                     [test cases to        z_p select                                [ 1 2 ]                                                     2.3 dB 5.8 dB
                                                                                            run]
         z_p (TX)                          [ 12 33; 1.8 1.8 ]          mm                [test cases]
       z_p (NEXT)                        [ 12 31; 1.8 1.8 ]           mm                [test cases]      For C2M:  [ 8 8 ; 0 0    ]

        z_p (FEXT)                         [ 12 33; 1.8 1.8 ]           mm                [test cases]
        z_p (RX)                          [ 12 31; 1.8 1.8 ]           mm                [test cases]      For C2M:  [ 8 8 ; 0 0    ]

         C_p                      [0.3e-4 0.3e-4]                  nF                [TX RX]

         R_d                              [ 46.25 46.25]             Ohm               [TX RX]




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Continuous Time Filter (CTF) Section


 S TA R T I N G P O I N T- S I M I L A R T O TA B L E 1 2 0 G - 11



  g_DC          [-15:1:-3]       dB       [min:step:max]
                                                                            •  These setting are for a unity gain (at Fb/2) CTF   f_z           25.16        GHz         Fb//4.223
                                                                             •  The CTF range sweep may be reduced if Rx FFE is  f_p1          40.00        GHz         Fb/2.6562
                                                           use
  f_p2          56.00        GHz        Fb/1.8973                                                                             •  Need to determine if this is OK for baselines
g_DC_HP         [-5:1:0]                   [min:step:max]      •  Other pole zero options are scaling of Table 162-20
f_HP_PZ       1.328125      GHz          Fb/80





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Noise and Jitter Section



                      Noise, jitter

   sigma_RJ             0.01                UI

    A_DD              0.02           V^2/GHz
                                                                      4e-9 in set 1 KR/CR
     eta_0            4.00E-09           dB                                  1.25e-8 for C2M                                                                      5e-9 in set 2 KR/CR
    SNR_TX            33

    R_LM              0.95





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     15

## Page 16

ERL Section





               TDR and ERL options

                                                                logical       TDR                      1
                                                                logical        ERL                      1
    ERL_ONLY                    0                ns
     TR_TDR                      0.01                     •  Related TD-FD conversion stability of s-parameters
      N                     4000                logical      •  Related to twice the max electrical length in UI of the DUT (2000 for C2M)
  TDR_Butterworth                 1

       beta_x                     0

       rho_x                      0.618
  TDR_W_TXPKG                  0                 UI       •  Adds a package to Tx port before estimating ERL (1 for C2M)
      N_bx                     20                     •  Related expected channel eq. and proposals are needed
  fixture delay time                         [ 0 0 ]

  Tukey_Window                 1





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     16

## Page 17

CR Added Host Interconnect Section

  D O  N O T U S E Y E T.  I . E . N O P R O P O S A L S A S O F 0 8 ’ 2 3



     Parameter                  Setting

board_tl_gamma0_a1_a2     [0 6.44084e-4 3.6036e-05]     1.4 db/in @ 53.125G

      board_tl_tau                  5.790E-03              ns/mm
      board_Z_c                    100               Ohm
       z_bp (TX)                    32             mm
      z_bp (NEXT)                   32             mm
      z_bp (FEXT)                    32             mm
       z_bp (RX)                    32             mm
         C_0                        [0.2e-4 0]                   nF
         C_1                        [0.2e-4 0]                   nF
      Include PCB                    0                          logical           •  Keep as 0 for now.
                                                                           Proposals required




  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     17

## Page 18

Frequency Domain Section:
for ICN, FOM ILD Parameters

 N O R M A L LY N O T N O R M AT I V E :    I . E . N O P R O P O S A L S A S O F 0 8 ’ 2 3


            ICN parameters
                    f_v               0.278                Fb
                      f_f               0.278                Fb               Proposals
                  f_n               0.278                Fb             needed
                   f_2              61.625              GHz
                   A_ft               0.450               V
                A_nt               0.450               V





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     18

## Page 19

Summary

Discussion of 200 Gb/s PAM 4 COM configuration spreadsheets
    • KRCR & C2M
Use organization of COM parameters to move forward
Next Steps: Straw polls etc.





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     19

## Page 20

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 21

Backup and Additional Slides

O T H E R C O M S P R E A D S H E E T  I N F O R M AT I O N





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 22

Control Section


                      I/O control

   DIAGNOSTICS                1                  logical     •   If 1, a mat file is created in the results directory

 DISPLAY_WINDOW              1                  logical     •   If 0 graphic and figure will not be displayed

   CSV_REPORT                0                  logical     •   If 0 the csv files will not be saved

    RESULT_DIR       .\results\CACR_set1_{date}\               •  Directory pointer for reports and outputs storage

   SAVE_FIGURES                0                  logical     •   If 1, figure files are created in the results directory

     Port Order                      [ 1 3 2 4 ]                          •  See next slide for more on port order

     RUNTAG              KR_set1_eval_                       •  Added text to results file names

                                                             logical     •  See next slide for more on COM_CONTRIBUTIONCOM_CONTRIBUTION             1




  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     22

## Page 23

Port order and COM budget





                                                 COM_CONTRIBUTION      1
                                                                                                 If COM < 0 not bar charts are generated

                              COM_CONTRIBUTION 1




                      Port order
                           [ tx+ tx- rx+ rx- ]
    The most common COM problem is port order.
  If the IL curves don’t trend downward from about 0 dB,
    then the port order is most likely not as expected                COM_CONTRIBUTION      0



 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     23

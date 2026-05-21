# 200G AUI C2M channels Analysis Updates - A view into failed channel characteristics

## Page 1

200G AUI C2M Channel Analysis
          Updates

       - A view into failed channel characteristics
                           Upen Reddy Kareti, Cisco
                                                 Yi Tang, Cisco
                                      Darja Padilla, Cisco

                   IEEE 802.3dj Interim meetings, September 16th-19th, 2024



                                                IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                          1

## Page 2

Outline

• Group adopted C2M Interface reference Receiver based on lusted_3dj_01a_2406:
   Number of fixed-position taps (N_fix) = 14 (d_w + 1 + 8 fixed-position post-cursor taps)
   Number of floating tap groups (N_g) = 2
   Number of taps per floating tap group (N_f) = 4
    Highest allowed tap index (N_max) = 50
• kareti_3dj_elec_01a_2408 provided updates to C2M channel analysis based on the
  reference receiver above and the key COM parameters in draft 1.1 specification:
    RDr/RDt: 46.25 ohm
   TX SNDR: 33.5 dB
    F_r: 0.55 * fbaud
    A_fe = A_v = 0.413, A_ne = 0.45V
    Eta_0 = 1.0e-8 v^2/GHz
   The results shared were for 112.1 GBd, instead of 106.25 Gbd
• This presentation
      • provides the results for 106.25 GBd analysis for all C2M channels contributed in 802.3dj project.
      • Propose Inspersion Loss Budget (ILdd) for C2M Interface and for its components.


                                                   IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                          2

## Page 3

Test Setup

• COM tool version: 4.6
• Simulation setup and test cases Include:
    • Both types of packages ( Type A and Type B)
    • Mixing of Package types for Package variations
          • Host Silicon package trace lengths in mm: 8, 15, 24, 30, 40, 45
    • Module package assumption:
          • Loss: Type A
          • Trace lengths in mm: 0,4, 8, 12 ( 0 for no Module Package is added – a sample COM table
               is included in Backup section of this presentation.





                                                   IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                          3

## Page 4

All Channel Results – Cabled host and PCB host channels

                                                           With the adopted reference RX, most
                                                                 channels within the loss target
                                                                         successfully pass 3 dB COM,
                                                          accommodating both PCB Host and
                                                               Cabled Host implementations and
                                                                manufacturing variations.
dB
COM,

                                                 COM=3dB
                                                                                              Failed Channel Test cases          PCB Host : 7056 test cases
           Cabled Host: 1872 test cases
                                 Insertion Loss


                  bump 2 bump loss, dB        34dB
                                             IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                                        4

## Page 5

All Channel Results – Failed Channels

Failed channels : Bump2bump loss <34 dB and COM < 3dB
   ( Excludes excessive skew
  Cases)

                                                             Test Cases                                                                 Channels
      Ref.RX Type              Total                       PCB_Host                    Cabled_Host               Total              PCB_Host           Cabled_Host
                     Count                       Count          %          Count     %         Total                Count     %       Count     %
  Pre:5;Post:8fixed2b                          8928                7056             79.03%        1872     20.97%     186                147     79.03%      39      20.97%    anks of 4_50UI

                                                                                 Failed 3 dB COM_DFE with bump-bump Loss < 34 dB
                                                             Test Cases                                                     Channels failed at lease one test case
      Ref.RX Type              Total                       PCB_Host                    Cabled_Host               Total              PCB_Host           Cabled_Host
                     Count                       Count          %          Count     %         Total                Count     %       Count     %
  Pre:5;Post:8fixed2b                      4        0.04%             4               0.06%          0       0.00%       3       1.61%       3       2.04%       0       0.00%    anks of 4_50UI



  Total # of Channels       208
  Without excessive
  Skew                  188
 COM covered
  channels               186


                                   IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                                        5

## Page 6

All Channel Results – Failed Channels and their characteristics

Failed channels : Bump2bump loss <34 dB and COM < 3dB





                                                                                                                           TX_pkg RX_pkg     Channel                                                                                      Ball2Ball Loss,                        Host_Pkg                                COM_DFE,                                          Channel Name                                           ERL,dB ICN,mV FOM_ILD           _len,m _len,m bump2bump Loss, dB      Count                                                                   dB                                _type                                    dB                                                                              m   m
        1                       I_a_C2M_PCB_85ohms_13p0in_20230620_v3_t                      27.9314     17.059  1.9545  0.069296     B       24      0           33.9501            2.9779
        1                       I_a_C2M_PCB_85ohms_13p0in_20230620_v3_t                      27.9314      16.53   1.9545  0.069296     A       30      4           33.8803            2.947
        2                       I_a_C2M_PCB_85ohms_13p5in_20230620_v3_t                      28.7556      16.53   1.9466  0.069637     A       24      4           33.7645            2.9316
        3                       I_a_C2M_PCB_85ohms_14p0in_20230620_v3_t                      29.586      16.53   1.9378  0.070021     B       15      0           33.9383            2.8796
        4       <=Total Failed Test Cases                                                                                                     Min          33.7645            2.8796
                                                                                                                      Max          33.9501            2.9779
                       All Failed channels are pcb_host channels ( no cabled _host channels contributed failed)
                  Excludes excessive skew Cases





                                      IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                                        6

## Page 7

Summary
• With the adopted reference RX, most channels within the loss budget
  (34 dB bump-to-bump) successfully pass 3 dB COM. There is no data
 shown otherwise.
• Loss alone doesn't define performance; other stress conditions play a
  significant role..
• There is no benefit to limit the reach (an informative target): the
  objective is to support a viable and robust ecosystem for various
 system integration of key applications.





                                                                                                                                     7

## Page 8

Proposal: C2M Loss Budget (ILdd)



                                                         34 dB

                                                   30.2 dB max
                                                                                            ~3.8 dB

                                                                                                                                                                                                      TP1d                                               TP0d                                                ~28.2 dB**                                                                                                          Transmitter                                                                                                                                                                                           ReceiverC2M              C2M
                                                                   TP4
                                                                                                                                                                                                       TP4d                                                                                                                                                                                                                                                                                                                    Component                  Host                                                TP5d                                                                              Connector                                                                    Module                                                  Component
                                          ~25.5 dB**            MCB                                                                                                                                                                                                                                                                                                                                                                     Transmitter                                                                             Receiver                                                    Module

                                       Host Test structure        2.7 dB                                                                   ** Sometimes modeled in the instrument if used. These values
                                                                      can be adjusted based on stress conditions applied like more than
                                                             2dB        min Jitter and Noise in test setup, up to the limit of Ref. RX
                                                                                     capability (~ 3 dB COM)
      Figure 176E–2—Components of a 200 Gb/s per lane AUI-C2M and insertion loss budget at
      53.125 GHz

                                                   IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                          8

## Page 9

Backup





                                                   IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                          9

## Page 10

Sample COM table to use with COM 4.6 – part 1


Table 93A-1 parameters                                                                                                      I/O control                                                 Table 93A–3 parameters                                                                              SAVE_CONFIG2MAT                 0
      Parameter                                      Setting                              Units      Information             DIAGNOSTICS                 1                 logical              Parameter                     Setting                        Units                    Information                   Receiver testing
          f_b                                      106.25                       GBd                        DISPLAY_WINDOW               1                 logical      package_tl_gamma0_a1_a2     [5e-4 0.00065 0.0003]                                                              RX_CALIBRATION                  0                            logical
        f_min                                        0.05                         GHz                            CSV_REPORT                 1                 logical             package_tl_tau                0.006141                 ns/mm                                            Sigma BBN step                  5.00E-03                 V
        Delta_f                                       0.01                         GHz                              RESULT_DIR         .\results\C2M_B_{date}\                      package_Z_c           [92 92 ; 70100]70; 80 80; 100           Ohm                                              ICN parameters
        C_d                        [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]            nF           [TX RX]              SAVE_FIGURES                0                 logical               z_p (TX)                 [ 81 241 ;300.5450.5; 1 0.51 10.51; 1] 1         mm                     [test cases to run]                        f_v                         0.264                     Fb
          L_s                               [0.13 0.15 0.14; 0.13 0.15 0.14 ]               nH          [TX RX]                   Port Order                         [ 1 3 2 4 ]                             z_p (NEXT)               [ 81 241 ;300.5450.5; 1 0.51 10.51; 1] 1         mm                        [test cases]                              f_f                         0.264                     Fb
        C_b                                      [0.3e-4 0.3e-4 ]                        nF          [TX RX]               RUNTAG              C2M_B_eval_                            z_p (FEXT)                [ 81 241 ;300.5450.5; 1 0.51 10.51; 1] 1         mm                        [test cases]                         f_n                         0.264                     Fb

        R_0                                    5.00E+01                   Ohm                                                                                                                                                                                                              logical               z_p (RX)                 [ 81 241 ;300.5450.5; 1 0.51 10.51; 1] 1         mm                        [test cases]                          f_2                        61.655                 GHz                                                                                                  COM_CONTRIBUTION             1
        R_d                                                    [ 46.25 46.25 ]                  Ohm         [TX RX]                                                                            C_p                     [0.4e-4 0.4e-4]                    nF                         [test cases]                          A_ft                        0.450                  V
    PKG_NAME                     PKG_HiR_CLASSB PKG_Module                             TX RX           TDR and ERL options                                                  Operational                                                                                                 A_nt                        0.450                  V
        A_v                                       0.413                         V                               TDR                     1                 logical          ERL Pass threshold                10                       dB
         A_fe                                       0.413                         V                                   ERL                     1                 logical       COM Pass threshold                3                        db                                                Parameter                      Setting
       A_ne                                        0.45                          V                              ERL_ONLY                  0                ns               DER_0                     2.00E-05                                                                 board_tl_gamma0_a1_a2      [0 6.44084e-4 3.6036e-05]     1.4 db/in @ 53.125G

      z_p select            [1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24]                                      TR_TDR                     0.01                                     T_r                      0.00400                        ns                                                    board_tl_tau                  5.790E-03              ns/mm

           L                                      4                                                   N                    4000               logical            FORCE_TR                    1                               logical                                                board_Z_c                    100               Ohm
     M                                     32                                                              TDR_Butterworth               1                             PMD_type              C2Mcom                                                                         z_bp (TX)                     32             mm
       filter and Eq                                                                                                            beta_x                    0                         EW                      1                                                                           z_bp (NEXT)                    32             mm
           f_r                                         0.55                                *fb                                   rho_x                    0.618                            MLSE                      3                               logical                                              z_bp (FEXT)                    32             mm
           c(0)                                         0.55                                       min              TDR_W_TXPKG                0                UI                 ts_anchor                    1                                                                            z_bp (RX)                     32             mm
           c(-1)                                     0                                           [min:step:max]              N_bx                    20                            sample_adjustment                 [-32 32]                                                                         C_0                         [0.2e-4 0]                   nF
           c(-2)                                     0                                           [min:step:max]             fixture delay time                      [ 0 0 ]                                   Local Search                   0                                                             0,1,2                        C_1                         [0.2e-4 0]                   nF
           c(-3)                                     0                                           [min:step:max]          Tukey_Window                1                                            Filter: Rx FFE                                                                                                          Include PCB                     0                           logical
                                                                                                                                                                                                                                                                                                                                 Seletions (rectangle,
           c(-4)                                     0                                           [min:step:max]              Noise, jitter                                     UI              ffe_pre_tap_len                 5                            UI                                                gaussian,dual_rayleigh,triangl
                                                                                                                                                                                                                                                                                      e
           c(1)                                     0                                           [min:step:max]              sigma_RJ                    0.01               UI              ffe_post_tap_len                 8                            UI                                        Histogram_Window_Weight             gaussian                    selection
       N_b                                     1                                 UI                             A_DD                      0.02          V^2/GHz         ffe_pre_tap1_max                1                        (normalized)                                              Qr                          0.02                        UI
      b_max(1)                                      0.85                                             As/dffe1                   eta_0                   1.00E-08           dB            ffe_post_tap1_max                1                        (normalized)
    b_max(2..N_b)                                      0.3                                          As/dfe2..N_b              SNR_TX                     33.5                              ffe_tapn_max                  1                        (normalized)
       b_min(1)                                   0                                              As/dffe1               R_LM                     0.95                        FFE_OPT_METHOD           MMSE                                        FV-LMS or MMSE
    b_min(2..N_b)                                      -0.15                               S        As/dfe2..N_b                                                                       num_ui_RXFF_noise              1024
       g_DC                                                 [0]                           dB      [min:step:max]                          Batch control options                            RXFFE FLOAT CTL            FOM                                  FOM o ISI
           f_z                                         42.5                         GHz                          BATCH_RUN                 1                 logical           Floating Tap Control
                                                                                                                                            ..\Channels\C2M_ieee_chan
         f_p1                                        42.5                         GHz                           CHANNEL_DIR      nels\IEEE_C2M_All_channels                     N_bg                      2           0 1 2 or 3 groups
                                                                                                                                                                                     \
         f_p2                                      106.25                        GHz                                                                                             N_bf                      4            taps per group
      g_DC_HP                                            [-6:1:0]                                        [min:step:max]                                                                              N_f                      50           UI span for floating taps
       f_HP_PZ                                  1.328125                       GHz                           ENOB                    32             default 32            bmaxg                        0.2         max DFE value for floating taps
     Butterworth                                 1                                      logical      include in fr                   trunc                   128              default128           B_float_RSS_MAX                 1              rss tail tap limit
                                                                                                                                      baseline                                                                N_tail_start                   9              (UI) start of tail taps limit
                                                                                                   new


                                                          IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                         10

## Page 11

Sample COM table to use with COM 4.6 – part 2




          Table 93A–3 parameters
                Parameter                                                                                                                     Setting                                                                                                      Units           Information
        package_tl_gamma0_a1_a2                                                                                                                                       [ 0.0005 0.00089 0.0002 ]
               package_tl_tau                                                                                                   0.006141                                                                            ns/mm
               package_Z_c                                                                                                     [87.5 87.5 ; 95 95 ; 100 100; 100 100]                                                          Ohm
                 R_d                                                                                                                                                               [ 46.25 46.25 ]                                                                  Ohm             [TX RX]
                 z_p (TX)                 [80 0150 0240 300 0400 0450 80 150 0240 0]30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0    mm              [test cases]
                z_p (NEXT)                [80 0808080150 0150 150 0150 0240 240 0]24 24 30 30 30 30 40 40 40 40 45 45 45 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0    mm              [test cases]
                z_p (FEXT)                [80 0150 0240 300 0400 0450 80 150 0240 0]30 40 45 8 15 24 30 40 45 8 15 24 30 40 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0    mm              [test cases]
                 z_p (RX)                 [80 0808080150 0150 150 0150 0240 240 0]24 24 30 30 30 30 40 40 40 40 45 45 45 45;1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8 1.8;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0    mm              [test cases]
                 C_p                                                                                                                      [0.4e-4 0.4e-4]                                                                                          nF               [TX RX]

                  A_v                                   [0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192]                   V             Vf=0.400

                   A_fe                                  [0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192]                   V             Vf=0.399

                 A_ne                  [0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45]                                                                           V             Vf=0.400
                  .END

                  .START                                                                                              PKG_HiR_CLASSB                                                                                                       [2.8db  5.6 6.7 9.4]
          Table 93A–3 parameters
                Parameter                                                                                                                     Setting                                                                                                      Units           Information
        package_tl_gamma0_a1_a2                                                                                                                                      [ 0.0005 0.00065 0.000293 ]
               package_tl_tau                                                                                                   0.006141                                                                            ns/mm
               package_Z_c                                                                                                       [87.5 87.5 ; 95 95 ; 100 100; 78 78]                                                           Ohm
                 R_d                                                                                                                                                               [ 46.25 46.25 ]                                                                  Ohm             [TX RX]
                 z_p (TX)                 [81.5151.5241.5301.540 1.545 81.5151.524 301.5401.5451.58 151.5241.5301.5401.545 1.58 151.5241.530 1.540 45;21.5 1.5]2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3;1.5 1.5 1.5 1.5    mm              [test cases]
                z_p (NEXT)                [81.581.58 81.515 151.5151.5151.5241.524 1.524 241.5301.5301.5301.530 1.540 401.5401.5401.5451.545 1.545 45;21.5 1.5]2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3;1.5 1.5 1.5 1.5    mm              [test cases]
                z_p (FEXT)                [81.5151.5241.5301.540 1.545 81.5151.524 301.5401.5451.58 151.5241.5301.5401.545 1.58 151.5241.530 1.540 45;21.5 1.5]2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3;1.5 1.5 1.5 1.5    mm              [test cases]
                 z_p (RX)                 [81.581.58 81.515 151.5151.5151.5241.524 1.524 241.5301.5301.5301.530 1.540 401.5401.5401.5451.545 1.545 45;21.5 1.5]2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2;1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3 1.3;1.5 1.5 1.5 1.5    mm              [test cases]
                 C_p                                                                                                                      [0.4e-4 0.4e-4]                                                                                          nF               [TX RX]

                  A_v                                   [0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192]                   V             Vf=0.400

                   A_fe                                  [0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192 0.4049 0.4065 0.4114 0.4132 0.4173 0.4192]                   V             Vf=0.399

                 A_ne                  [0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45]                                                                           V             Vf=0.400
                  .END

                  .START                                                                                            PKG_Module
          Table 93A–3 parameters
                Parameter                                                                                                                     Setting                                                                                                      Units           Information
        package_tl_gamma0_a1_a2                                                                                                                                       [ 0.0005 0.00089 0.0002 ]
               package_tl_tau                                                                                                   0.006141                                                                            ns/mm
               package_Z_c                                                                                                     [87.5 87.5 ; 95 95 ; 100 100; 100 100]                                                          Ohm
                 R_d                                                                                                                                                               [ 46.25 46.25 ]                                                                  Ohm             [TX RX]

                 z_p (TX)                 [0 4 8 12 0 4 8 12 0 4 8 12 0 4 8 12 0 4 8 12 0 4 8 12;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]                     mm              [test cases]

                z_p (NEXT)                [0 0 0 0 0 0 4 4 4 4 4 4 8 8 8 8 8 8 12 12 12 12 12 12;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]                     mm              [test cases]

                z_p (FEXT)                [0 4 8 12 0 4 8 12 0 4 8 12 0 4 8 12 0 4 8 12 0 4 8 12;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]                     mm              [test cases]

                 z_p (RX)                 [0 0 0 0 0 0 4 4 4 4 4 4 8 8 8 8 8 8 12 12 12 12 12 12;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0;0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]                     mm              [test cases]

                 C_p                                                                                                                      [0.4e-4 0.4e-4]                                                                                          nF               [TX RX]
                  A_v                                                       [0.4 0.4 0.4 0.4 0.4 0.4 0.404 0.404 0.404 0.404 0.404 0.404 0.4049 0.4049 0.4049 0.4049 0.4049 0.4049 0.4057 0.4057 0.4057 0.4057 0.4057 0.4057]                              V             Vf=0.400
                   A_fe                                                       [0.4 0.4 0.4 0.4 0.4 0.4 0.404 0.404 0.404 0.404 0.404 0.404 0.4049 0.4049 0.4049 0.4049 0.4049 0.4049 0.4057 0.4057 0.4057 0.4057 0.4057 0.4057]                              V             Vf=0.399
                 A_ne                  [0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45]                                                                           V             Vf=0.400
                  .END

                                                         IEEE 802.3dj Interim meetings, September 16th-19th, 2024                                         11

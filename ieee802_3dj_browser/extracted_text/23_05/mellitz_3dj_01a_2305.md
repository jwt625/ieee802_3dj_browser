# 200 Gb/s per lane KR Backplane Objective Proposal

## Page 1

200 Gb/s per lane KR Backplane Objective Proposal

                 Richard Mellitz, Samtec
               Brandon Gore, Samtec
                Kent Lusted, Intel
                Jim Weaver, Arista
            Sam Kocsis, Amphenol
              Howard Heck, Intel
                Mike Li, Intel
             Tom Palkert, Samtec
May 2023
               Nathan Tracy, TE Connectivity
                 Priyank Shukla, Synopsys




   IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Contributors

Adam Healey, Broadcom
Henry Wong, Alphawave
Megha Shanbhag, TE Connectivity
Jason Chan, Arista





IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 3

Supporters

Ali Ghiasi, Ghiasi Quantum LLC  Pavel Zivny, Tektronix
Chris Cole, Quintessent        Pei-Rong Li, Mediatek
Christopher Diminico, M C     Ralph Page, Samtec
  Communications, LLC                            Rick Rabinovich, Keysight
Joshua Kim, Hirose                             Scott Sommers, Molex
Leesa Noujeim, Google                               Toshiaki Sakai, Socionext
Mau-Lin Wu, Mediatek
Mike Dudek, Marvel
Wingrove, Mike, Ciena



IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Table of Contents

Presentation Goal
Show two sets of COM parameters which support for “X”=40 dB
Summary and proposal
Straw Poll
Motion





IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

Presentation Goal
M O T I O N S _ 3 D F D J _ 2 3 0 3

Propose a value for “X” in straw poll #1 (motions_3dfdj_2303)




                       X = 40




IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

Why 40 dB?
     C O M P R O M I S E ! ! ! !

    Feedback from people building SERDES: 36-37dB IL target
    Feedback from people building systems: 42-45 dB IL target



 Happy
 
                 SERDES                                                        system
                  people                                                        people



Acceptable


Unhappy
               36 dB                            40 dB                                45 dB

       IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

Feasibility based on P802.3dj contributions
illustrate a variety of 200 G KR configurations





                                                         Summary of KR reaches are up to

                                            1 meter for a cabled backplane

                                            300 mm of cable on a host plus a few inches for break
                                                                        out
                                                                                                              •  Or between 5 to 7 inches of host PCB trace

                                            Subset of KR may include
                                                                                                              •  orthogonal box designs
                                                                                                              •  chip to chip

                                                                                           Details in References on slide 11

   IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

Example parameters sets which suggest > 3 dB COM
feasibility for “X” = 40 dB
 T H I S   I S N O T A PA R A M E T E R P R O P O S A L

  parameter            Used for this     Used for this
                      work set 1       work set 2
   h0 [V2/GHz]                        4e-9                   5e-9

  SNR_Tx                           33                  33

    tr [ps]                             4                   4

    fr                                   0.58                     0.5                      set 1                           set 2

   bmax                                 0.75                   0.85

  DFE equivalent [Taps]                1                   1
                                                                              parameter    Used for this work    Used for this work
   Tx FFE Pre/Post                     4/1                  4/1
                                                                                                                  set 1                  Set 2
  Rx FFE pre/post cursor              6/60                 6/24                                                                                                            fz            fb/4.223               fb/2.5

   FFE floating groups/             NA                   4/5                                                                                    fp1          fb/2.6562              fb/2.5
   floating taps per group*
                                                                                    fp2          Fb/1.8973            Fb  DER0                               1e-4                   1e-4
                                                                                               fLF          Fb/80               Fb/160  MLSE used                           yes                    yes
                                                                       Gdc          -15 to 0-3 (step 1)      -20 to 0 (step 1)
  * RX FFE floating taps estimated in COM 4.0 with RX
  DFE floating taps in the presentation                                Gdc2          -5 to 0 (step 1)          -6 to 0 (step 1)

 IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

Example 200 Gb/s KR COM configuration set 1
     P a c k a g e s w e r e a d j u s t e d  t o a c h i e v e a r o u n d 4 0 d B d i e  t o d i e  l o s s


                                Table 93A-1 parameters                                                                 I/O control                                                                           Table 93A–3 parameters
  Parameter                           Setting                      Units     Information                DIAGNOSTICS                   1                logical             Parameter                        Setting                          Units                 Information
      f_b                            106.25                 GBd                          DISPLAY_WINDOW                1                logical     package_tl_gamma0_a1_a2     [0 0.0008455 0.000340225]
    f_min                             0.05                   GHz                              CSV_REPORT                   0                logical            package_tl_tau                0.00644805                  ns/mm
    Delta_f                            0.01                   GHz                                RESULT_DIR          \results\CACR_set1_{date}\                  package_Z_c           [92 92 ; 70 70; 80 80; 100 100]          Ohm
     C_d           [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]     nF         [TX RX]                  SAVE_FIGURES                  0                logical             z_p select                         [1:10]                                                      [test cases to run]
      L_s                  [0.13 0.15 0.14; 0.13 0.15 0.14 ]         nH         [TX RX]                       Port Order                          [ 1 3 2 4 ]                             z_p (TX)                   [ 6 31 ; 1  1; 1 1 ; 0.5 0.5  ]         mm                     [test cases]
     C_b                          [0.3e-4 0.3e-4 ]                 nF         [TX RX]                  RUNTAG                 KR_se1_eval_                          z_p (NEXT)                 [ 8 29 ; 1  1; 1 1 ; 0.5 0.5  ]         mm                     [test cases]
     R_0                           50                Ohm                         COM_CONTRIBUTION               1               logical              z_p (FEXT)                 [ 6 31 ; 1  1; 1 1 ; 0.5 0.5  ]         mm                     [test cases]
     R_d                                         [ 45 45]              Ohm        [TX RX]                                      Operational                                      z_p (RX)                   [ 8 29 ; 1  1; 1 1 ; 0.5 0.5  ]         mm                     [test cases]
     A_v                            0.386                   V          vp/vf=                 ERL Pass threshold                10            dB                C_p                      [0.5e-4 0.5e-4]                      nF                     [TX RX]
     A_fe                            0.386                   V          vp/vf=            COM Pass threshold                3             db                                                       Floating Tap Control
    A_ne                               0.6                    V                                  DER_0                     1.00E-04                           N_bg                        0              0 1 2 or 3 groups
       L                            4                                                                    T_r                      0.00400            ns                 N_bf                        3                taps per group
   M                            32                                                      FORCE_TR                    1                logical               N_f                        80              UI span for floating taps
                                                   filter and Eq                                                 PMD_type                  C2C                            bmaxg                           0.2           max DFE value for floating taps
       f_r                              0.58                       *fb                          EW                       1                           B_float_RSS_MAX                     0.1                 rss tail tap limit
      c(0)                              0.55                                min                     MLSE                      1                logical               N_tail_start                     25                 (UI) start of tail taps limit
      c(-1)                                     [ -0.4:0.02:0 ]                           [min:step:max]                                                                                                                                                                       Filter: Rx FFE
      c(-2)                                     [  0:.02:0.1 ]                            [min:step:max]                         TDR and ERL options                                 ffe_pre_tap_len                   6                             UI
      c(-3)                           0                                 [min:step:max]                  TDR                       1                logical           ffe_post_tap_len                   60                            UI
      c(-4)                           0                                 [min:step:max]                    ERL                       1                logical           ffe_tap_step_size                   0
      c(1)                                     [ -0.2:0.05:0 ]                           [min:step:max]                ERL_ONLY                    0               ns          ffe_main_cursor_min                 1
    N_b                           1                         UI                                 TR_TDR                      0.01                          ffe_pre_tap1_max                   1
  b_max(1)                           0.75                                   As/dffe1                  N                      1000              logical         ffe_post_tap1_max                  1
b_max(2..N_b)                        0.15                                As/dfe2..N_b               TDR_Butterworth                 1                             ffe_tapn_max                    1
   b_min(1)                         0                                    As/dffe1                       beta_x                     0                                 ffe_backoff                     0
b_min(2..N_b)                          -0.15                       S       As/dfe2..N_b                     rho_x                      0.618
    g_DC                               [-15:1:-3]                  dB     [min:step:max]             TDR_W_TXPKG                  0               UI
      f_z                             25.16                   GHz                                  N_bx                      20
     f_p1                            40.00                   GHz                                        fixture delay time                         [ 0 0 ]
     f_p2                            56.00                   GHz                              Tukey_Window                  1
  g_DC_HP                              [-5:1:0]                               [min:step:max]                               Noise, jitter                         UI
   f_HP_PZ                        1.328125                 GHz                                     sigma_RJ                      0.01             UI
 Butterworth                        1                            logical      include in fr                  A_DD                       0.02         V^2/GHz
                                                                                                        eta_0                     4.00E-09          dB
                                                                                           SNR_TX                     33
                                                                                  R_LM                       0.95
        IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

Example 200 Gb/s KR COM configuration set 2
     P a c k a g e s w e r e a d j u s t e d  t o a c h i e v e a r o u n d 4 0 d B d i e  t o d i e  l o s s





                                    Table 93A-1 parameters                                                                         I/O control                                                                               Table 93A–3 parameters
  Parameter                               Setting                         Units         Information               DIAGNOSTICS                   1                  logical              Parameter                             Setting                             Units                Information
      f_b                               106.25                    GBd                             DISPLAY_WINDOW                 1                  logical       package_tl_gamma0_a1_a2            [0.0005 0.00089 0.0002]
    f_min                                0.05                      GHz                                 CSV_REPORT                   0                  logical             package_tl_tau                       0.006141                     ns/mm
    Delta_f                               0.01                      GHz                                   RESULT_DIR          .\results\CAKR_set2_{date}\                      package_Z_c                    [87.5 87.5 ; 92.5 92.5 ]               Ohm
     C_d               [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]        nF             [TX RX]                 SAVE_FIGURES                  0                  logical               z_p select                                         [ 1 2 ]                                                         [test cases to run]
      L_s                      [0.13 0.15 0.14; 0.13 0.15 0.14 ]            nH             [TX RX]                      Port Order                          [ 1 3 2 4 ]                                z_p (TX)                         [12 42; 1.8 1.8 ]              mm                     [test cases]
     C_b                             [0.3e-4 0.3e-4 ]                     nF             [TX RX]                 RUNTAG                 KR_set2_eval_                             z_p (NEXT)                       [12 40; 1.8 1.8 ]              mm                     [test cases]
     A_v                                0.413                      V              vp/vf=             COM_CONTRIBUTION               1                  logical               z_p (FEXT)                        [12 42; 1.8 1.8 ]              mm                     [test cases]
     A_fe                               0.413                      V              vp/vf=                                       Operational                                        z_p (RX)                         [12 40; 1.8 1.8 ]              mm                     [test cases]
    A_ne                               0.608                      V                                  ERL Pass threshold                10              dB                 C_p                            [0.4e-4 0.4e-4]                        nF                    [TX RX]
       L                               4                                            COM Pass threshold                3               db                  R_0                             50                     Ohm
   M                               32                                                             DER_0                     1.00E-04                               R_d                                        [ 46.25 46.25]                  Ohm                   [TX RX]
                                                         filter and Eq                                                                  T_r                       0.004               ns
       f_r                                   0.5                           *fb                                  FORCE_TR                    1                  logical                                                 Floating Tap Control
      c(0)                                 0.54                                       min                   PMD_type                  C2C                               N_bg                             4                 0 1 2 or 3 groups
      c(-1)                                 [-0.4:0.02:0]                                    [min:step:max]             EW                       1                                  N_bf                             5                   taps per group
      c(-2)                                 [0:.02:0.16]                                    [min:step:max]                MLSE                      1                  logical                 N_f                             60                  UI span for floating taps
      c(-3)                                 [-0.1:0.02:0]                                    [min:step:max]                                                                       bmaxg                              0.05              max DFE value for floating taps
      c(-4)                                  [0:.02:0.1]                                     [min:step:max]                         TDR and ERL options                             B_float_RSS_MAX                         0.02                     rss tail tap limit
      c(1)                                  [-0.2:0.02:0]                                    [min:step:max]                 TDR                       1                  logical                 N_tail_start                         50                     (UI) start of tail taps limit
    N_b                              1                            UI                                        ERL                       1                  logical
  b_max(1)                              0.85                                           As/dffe1                 ERL_ONLY                    0                 ns                                                                    Filter: Rx FFE
b_max(2..N_b)                       [0.3 0.2*ones(1,22)]                                 As/dfe2..N_b                 TR_TDR                      0.01                                 ffe_pre_tap_len                        6                                UI
   b_min(1)                            0                                            As/dffe1                 N                      3500                logical             ffe_post_tap_len                       24                               UI
b_min(2..N_b)                       [-0.3 -0.2*ones(1,22)]                    S           As/dfe2..N_b              TDR_Butterworth                 1                                   ffe_tap_step_size                        0
    g_DC                                   [-20:1:0]                      dB          [min:step:max]                   beta_x                      0                               ffe_main_cursor_min                         0.7
      f_z                                42.50                      GHz                                         rho_x                      0.618                             ffe_pre_tap1_max                           0.7
     f_p1                               42.50                      GHz                              TDR_W_TXPKG                  0                UI             ffe_post_tap1_max                          0.7
     f_p2                              106.25                     GHz                                    N_bx                      21                                ffe_tapn_max                             0.7
  g_DC_HP                                  [-6:1:0]                                       [min:step:max]                 fixture delay time                         [ 0 0 ]                                   ffe_backoff                          0
   f_HP_PZ                          0.6640625                    GHz                                 Tukey_Window                  1
                                                                                                                                      Noise, jitter                          UI
                                                                                                                 sigma_RJ                      0.01               UI
                                                                                             A_DD                        0.02           V^2/GHz
                                                                                                                 eta_0                     5.00E-09           dB
                                                                                                   SNR_TX                     33
                                                                                          R_LM                       0.95

       IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

Channels which reached X of 40 dB with 7
dB loss packages
Channels in this presentation (with key)
    • tracy_3dj_02_2303 (T)
          • TE_KR3_2p7dBPCB_10in30AWG_Conn_1m26AWG_Conn_10in30AWG_2p7dBPCB_THRU
    • weaver_3dj_02_2303 (w)
          • KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_thru
    • mellitz_3dj_02_2303 (m)
          • KRCA_wXTALK_25_PCB-25-25_mm_FO-300-300_mm_CA-1000_mm_thru
    • mellitz_3dj_03_2303 (m)
          • KRCA_wXTALK_LD_25_PCB-25-25_mm_FO-300-300_mm_CA-1000_mm_thru
    • mellitz_3dj_02_elec_230504 (m)
          • KRCA_wXTALK_MX_4_PCB-25-25_mm_FO-200-200_mm_CA-200_mm_thru




IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

Landing zone channels for X=40 dB

 B o t h s e t s o f C O M p a r a m e t e r c a n a c h i e v e 3 d B o f C O M





                    set 1                                         set 2





IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

Proposed IEEE P802.3dj Objectives
    • Define a physical layer specification that supports 200 Gb/s operation over 1
     lane over electrical backplanes supporting a die-to-die insertion loss <= 40 dB
      at 53.125 GHz
    • Define a physical layer specification that supports 400 Gb/s operation over 2
     lanes over electrical backplanes supporting a die-to-die insertion loss <= 40
    dB at 53.125 GHz
    • Define a physical layer specification that supports 800 Gb/s operation over 4
     lanes over electrical backplanes supporting a die-to-die insertion loss <= 40
    dB at 53.125 GHz
    • Define a physical layer specification that supports 1.6 Tb/s operation over 8
     lanes over electrical backplanes supporting a die-to-die insertion loss <= 40
    dB at 53.125 GHz




IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Summary


3 dB COM demonstrated for channels with 40 dB die to die loss
Replace X with 40 dB in straw poll #1 of motions_3dfdj_2303
    • Technical feasibility illustrated with 3 KR channels from different sources and
      different COM parameters,
Propose: Add 200GBASE-KR1, 400GBASE-KR2, 800GBASE-KR4, and
  1.6TBASE-KR8 objectives to IEEE P802.3dj as on slide 13





IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Straw Poll

I would support the backplane objectives for 200GBASE-KR1,
400BASE-KR2, 800GBASE-KR4, and 1.6TBASE-KR8 in
mellitz_3dj_01_2305 slide 13
Y:  N:  A:





IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     15

## Page 16

Thank You!





IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

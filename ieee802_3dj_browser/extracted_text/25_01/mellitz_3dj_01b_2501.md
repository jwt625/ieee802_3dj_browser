# Mated Test Fixture (MTF) Specifications Adding COM

## Page 1

Mated Test Fixture (MTF) Specifications Adding COM


Richard Mellitz, Samtec
Channel Contributions from Steve Sekel, Wilder Technologies
Comment Reference# 48, 50, 56


IEEE P802.3dj Task Force Interim January 2025, Phoenix, AZ




   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Supporters

❑Mike Dudek, Marvell
❑Steve Sekel, Wilder Technologies
❑Ray Schmelzer, Wilder Technologies
❑Pavel Zivny, Multilane





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Purpose

❑Resolve some MTF parameter TBDs
❑Propose COM specification for MTF





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Propose 3 COM test cases for MTF evaluation

❑MTF test Case 1
    • Only add packages to MTF
    • Basis for COM configuration is 176D.6.2 (C2M)
❑MTF test case 2
    • Add transmission line loss to host side of MTF and packages which represent
     the highest C2M die-to-die channel loss.
    • Basis for COM configuration is 176D.6.2 (C2M)
❑MTF test case 3
    • Add transmission line loss to each side of MTF and packages which represent
     the highest KR/CR die-to-die channel loss.
    • Basis for COM configuration is 178.10.1 (KR/CR)
❑COM 4.8beta2 used


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

COM MTF Test Case Overview

                           Other combinations are possible

MTF Test      Package B                                         Package A
Case 1          (Hi Radix)                       MTF       (Low Radix)
 C2M COM     45 mm                                         4 mm
 & Equalizer


MTF Test      Package B                                         Package A                              Transmission line
Case 2          (Hi Radix)                       MTF       (Low Radix)                          220 mm, 92.5 
              45 mm                                         4 mm C2M COM
 & Equalizer
                                    32 dB

MTF Test      Package B                                                               Package B
                              Transmission line                       Transmission line
Case3          (Hi Radix)                       MTF                                     (Hi Radix)                          109 mm, 92.5                     109 mm, 92.5 
              45 mm                                                             45 mm KR COM
 & Equalizer                                            40 dB

   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

COM Configuration for MTF Test Case 1 & 2

 Table 93A-1
                                                            I/O control                                              Floating Tap Control                                                   SAVE_CONFIG2MAT              0
 parameters
  Parameter           Setting            Units              DIAGNOSTICS               1              logical           N_bg              2      0 1 2 or 3 groups                                Receiver testing
     f_b             106.25         GBd           DISPLAY_WINDOW             1              logical            N_bf               4       taps per group                             RX_CALIBRATION               0                        logical
    f_min              0.05           GHz              CSV_REPORT               0              logical             N_f               50      UI span for floating taps                        Sigma BBN step              5.00E-03               V
                                                                                                                                                                                     ICN amd FOM ILD
    Delta_f             0.01           GHz               RESULT_DIR        .\results\MTF_{date}\                 bmaxg               0.05    max DFE value for floating taps
                                                                                                                                                                                         parameters
                                                                                                                                                                                                                                                                           Table
    R_0              50         Ohm              SAVE_FIGURES              0              logical       B_float_RSS_MAX          0.1      rss tail tap limit                                          f_v                     0.524              55.64705882
                                                                                                                                                                                                                                       179B–4
               PKG_HiR_CLASSB
 PKG_NAME                                                   Port Order                     [ 1 2 3 4 ]                           N_tail_start           15       (UI) start of tail taps limit                                     f_f                     0.550                58.4375              fft
              PKG_LowR_CLASSA
  z_p select               [1]                           RUNTAG               Case1_                                Filter: Rx FFE                                                                          f_n                     0.550                58.4375           fnt
       L               4                         COM_CONTRIBUTION           0              logical         ffe_pre_tap_len          5                    UI                                      f_2                    67.000               GHz            int lim
   M              32                                                                                            ffe_post_tap_len         14                   UI                                      A_ft                     0.600                V           0.481
  filter and Eq                                   TDR and ERL options                                     ffe_main_cursor_min        1                                                     A_nt                    0.600                V           0.481
      f_r               0.55              *fb                 TDR                   1              logical       ffe_pre_tap1_max          0.7
      c(0)               0.55                                   ERL                   1              logical       ffe_post_tap1_max          0.7                                                  Parameter                   Setting

      c(-1)              0               [ -0.34:0.02:0 ]           ERL_ONLY                0             ns           ffe_tapn_max            0.7                                           board_tl_gamma0_a1_a2     [0 5.95e-4 2.6e-05]     1.4 db/in @ 53.125G



                      0               [  0:.02:0.14 ]            TR_TDR                 0.005                                                                                                            board_tl_tau               5.790E-03            ns/mm
      c(-2)      c(-3)              0                            N                  1600            logical          Operational                                                                  board_Z_c                   92.5             Ohm   MTF Test
      c(-4)              0                               TDR_Butterworth             1                       ERL Pass threshold         10                dB                                z_bp (TX)                  0            mm    Case 1
      c(1)              0               [ -0.2:0.02:0 ]               beta_x                  0                COM Pass threshold        3                 db                               z_bp (NEXT)                 0            mm


    N_b              1               UI                    rho_x                  0.618                        DER_0            2.00E-05                                                z_bp (FEXT)                 0            mm
  b_max(1)            0.75                          TDR_W_TXPKG              0              UI                T_r              0.00400                ns                                z_bp (RX)                  0            mm
b_max(2..N_b)           0.3                                N_bx                  0                        FORCE_TR            1                      logical                               C_0                        [0 0]                  nF
   b_min(1)            0                                       fixture delay time                   [ 0 0 ]                      PMD_type           C2C                                                  C_1                        [0 0]                  nF
b_min(2..N_b)          -0.15              S              Tukey_Window              1                     EW               0                                                         Include PCB                 0                       logical

    g_DC             0              [-20:1:0]                    Z_t                   46.25        ohm           MLSD              0                      logical
                                                                                                                                              Parameter          Setting
      f_z              42.50          GHz                  Noise, jitter                                UI             ts_anchor             1                                              board_tl_gamma0                     1.4 db/in @
     f_p1             42.50          GHz                  sigma_RJ                  0.01            UI        sample_adjustment          [ -24 24]                                                                          [0 5.95e-4 2.6e-05]     f_p2             106.25          GHz               A_DD                   0.02        V^2/GHz          Local Search            2               MTF Test      _a1_a2                        53.125G
  g_DC_HP             [-6:1:0]                                  eta_0                 1.00E-08        dB          PDF bin size         0.000001                                                    board_tl_tau       5.790E-03      ns/mm
   f_HP_PZ          1.328125         GHz                SNR_TX                  33.5                                                                       Case 2        board_Z_c           92.5        Ohm
                                                 R_LM                   0.95                                                                                     z_bp (TX)          220       mm
                                                                                                                                               z_bp (NEXT)          0        mm
                                                                                                                                               z_bp (FEXT)         220       mm
                                                                                                                                                z_bp (RX)           0        mm
                                                                                                                                           C_0            [2.9e-5 0]         nF
        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force               C_1            [1.0e-5 0]         nF6
                                                                                                                                                               Include PCB          1               logical

## Page 7

COM Configuration for MTF Test Case 3


 Table 93A-1                                                                                                                                                   SAVE_CONFIG2MA
                                                               I/O control                                        Floating Tap Control                                                                            0
 parameters                                                                                                                                                                             T
  Parameter             Setting          Information           DIAGNOSTICS             1            logical          N_bg              2      0 1 2 or 3 groups                               Receiver testing
      f_b               106.25                         DISPLAY_WINDOW           1            logical           N_bf              4      taps per group                             RX_CALIBRATION        0             logical
    f_min               0.05                              CSV_REPORT              0            logical            N_f              80      UI span for floating taps                       Sigma BBN step      5.00E-03       V
                                                                                      .\results\MTF_{date                                    max DFE value for floating                     ICN amd FOM ILD
    Delta_f               0.01                                RESULT_DIR                                    bmaxg             0.05
                                                                                                                     }\                                                        taps                                          parameters
    R_0               50                               SAVE_FIGURES             0            logical     B_float_RSS_MAX         0.1      rss tail tap limit                                          f_v             0.524        55.6471
                 PKG_HiR_CLASSB
 PKG_NAME                            TX RX                 Port Order                   [ 1 2 3 4 ]                       N_tail_start          16       (UI) start of tail taps limit                                     f_f             0.550        58.4375
                 PKG_HiR_CLASSB
  z_p select                 [1]                             RUNTAG              Case3_                           Filter: Rx FFE                                                                         f_n             0.550        58.4375
       L                 4                          COM_CONTRIBUTION          0            logical       ffe_pre_tap_len         6                  UI                                        f_2            67.000       GHz
   M                32                                                                                         ffe_post_tap_len        15                 UI                                        A_ft             0.600         V
  filter and Eq                                      TDR and ERL options                                ffe_main_cursor_min       1                                                    A_nt            0.600         V
       f_r                 0.55             min                 TDR                 1            logical     ffe_pre_tap1_max         0.7
      c(0)                0.55           [min:step:max]              ERL                 1            logical     ffe_post_tap1_max         0.7                                                  Parameter          Setting

                                                                                                                                                                             board_tl_gamma0                      db/in @      c(-1)               0            [min:step:max]           ERL_ONLY               0           ns         ffe_tapn_max           0.7                                                                          [0 5.95e-4 2.6e-05]1.4
                                                                                                                                                                                   _a1_a2                      53.125G


                       0            [min:step:max]           TR_TDR                0.005                                                                                                      board_tl_tau       5.790E-03     ns/mm
      c(-2)
      c(-3)               0            [min:step:max]           N                 1600          logical        Operational                                                                 board_Z_c           92.5       Ohm
      c(-4)               0            [min:step:max]         TDR_Butterworth            1                   ERL Pass threshold        10              dB                                 z_bp (TX)          109      mm

      c(1)                0                                       beta_x                0             COM Pass threshold        3               db                                z_bp (NEXT)         109      mm

    N_b               1               As/dffe1                 rho_x                0.618                     DER_0           1.00E-04                                                z_bp (FEXT)         109      mm
  b_max(1)              0.75           As/dfe2..N_b         TDR_W_TXPKG             0           UI               T_r            0.00400              ns                                 z_bp (RX)          109      mm
b_max(2..N_b)            0.3            NA                 N_bx                 0                     FORCE_TR           1                   logical                                C_0          [2.9e-5 2.9e-5]      nF
   b_min(1)             0             As/dfe2..N_b            fixture delay time                 [ 0 0 ]                   PMD_type          C2C                                                  C_1           [1e-5 1e-5]       nF
b_min(2..N_b)            -0.15           NA             Tukey_Window             1                  EW              0                                                        Include PCB          1             logical

    g_DC               0                                           Z_t                  46.25      ohm         MLSD             1                   logical

      f_z                42.50                                    Noise, jitter                             UI           ts_anchor            1
     f_p1               42.50                                   sigma_RJ                0.01          UI       sample_adjustment        [ -24 24]
                                                                                     V^2/GH
     f_p2              106.25         [min:step:max]           A_DD                  0.02                        Local Search           2
                                                                                                                      z
  g_DC_HP               [-6:1:0]                                    eta_0               1.00E-08       dB         PDF bin size        0.000001
   f_HP_PZ           1.328125                              SNR_TX                 33.5
                                                    R_LM                  0.95


      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

Package Configuration


                                                 .START                     PKG_LowR_CLASSA
                                              Parameter                              Setting                         Units
                                             C_d               [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]        nF           [TX RX]
                                                      L_s                      [0.13 0.15 0.14; 0.13 0.15 0.14 ]           nH           [TX RX]
                                             C_b                              [0.3e-4 0.3e-4 ]                    nF           [TX RX]
                                             R_d                                         [ 46.25 46.25 ]               Ohm          [TX RX]
                                        package_tl_gamma0_a
                                                                                                                   [ 0.0005 0.00089 0.0002 ]
                                               1_a2
                                                package_tl_tau                        0.006141                 ns/mm
                                              package_Z_c              [87.5 87.5 ; 95 95 ; 100 100; 100 100]       Ohm          [TX RX]
                                                z_p (TX)                           [4  ; 1.8 ; 0  ; 0 ]            mm          [test cases]
                                               z_p (NEXT)                          [4  ; 1.8 ; 0  ; 0 ]            mm          [test cases]
                                               z_p (FEXT)                          [4  ; 1.8 ; 0  ; 0 ]            mm          [test cases]
                                                z_p (RX)                           [4  ; 1.8 ; 0  ; 0 ]            mm           [TX RX]
                                             C_p                              [0.4e-4 0.4e-4]                    nF          Vf=0.400
                                              A_v                               0.385                     V          Vf=0.399
                                                  A_fe                               0.385                     V          Vf=0.400
                                            A_ne                               0.481                     V
                                              .END

                                                                                                                                   [2.8 5.6
                                                 .START                      PKG_HiR_CLASSB                   6.7 9.4]
                                                                                                   db
                                              Parameter                              Setting                         Units
                                             C_d               [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]        nF           [TX RX]
                                                      L_s                      [0.13 0.15 0.14; 0.13 0.15 0.14 ]           nH           [TX RX]
                                             C_b                              [0.3e-4 0.3e-4 ]                    nF           [TX RX]
                                             R_d                                         [ 46.25 46.25 ]               Ohm          [TX RX]
                                        package_tl_gamma0_a
                                                                                                                 [ 0.0005 0.00065 0.000293 ]
                                               1_a2
                                                package_tl_tau                        0.006141                 ns/mm
                                              package_Z_c                [87.5 87.5 ; 95 95 ; 100 100; 78 78]        Ohm          [TX RX]
                                                z_p (TX)                                  [ 45  ; 2; 1.3 ; 1.5 ]           mm          [test cases]
                                               z_p (NEXT)                                [ 45  ; 2; 1.3 ; 1.5 ]           mm          [test cases]
                                               z_p (FEXT)                                 [ 45  ; 2; 1.3 ; 1.5 ]           mm          [test cases]
                                                z_p (RX)                                  [ 45  ; 2; 1.3 ; 1.5 ]           mm           [TX RX]
                                             C_p                              [0.4e-4 0.4e-4]                    nF          Vf=0.400
                                              A_v                               0.385                     V          Vf=0.399
                                                  A_fe                               0.385                     V          Vf=0.400
                                            A_ne                               0.481                     V
                                              .END

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

MTF Channels (Measured)
❑16 differential pairs measured to 110 GHz
     • 8 ingress and 8 egress through channels
❑Each Pair has 7 FEXT and 8 NEXT channels measured to 110 GHz





                                                                               Illustration of IL for MTF channels



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

TDR and IL for each MTF lane





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

Ingress Results





                                                                                                                 •   It hard to see how
                                                                                                 ICN, FOM_ILD, and IL
                                                                                    Budget
                                                                                                                 •  MTS test case 1 and 2
                                                                               seems trend the same
                                                                                                                 •  MTF test case 3
                                                                                             doesn’t seem have a
                                                                                                discernable pattern





      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

Egress Results





                                                                                                                  •   It hard to see how
                                                                                                  ICN, FOM_ILD, and IL
                                                                                      Budget
                                                                                                                  •  MTF test case 1 and 2
                                                                                seems trend the to
                                                                                             trend different
                                                                                                                  •  MTF test case 3
                                                                                               doesn’t seem have a
                                                                                                 discernable pattern




                                                                     Should ICN, FOM_ILD be informative?


     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

After thought… Evaluate COM, ICN, etc.
 for MTF with little equalization



MTF Test                         Package A                      Package A
Case4                          (Low Radix)       MTF       (Low Radix)
C2M COM with                   4 mm                       4 mm
 Rx FFE (3 pre 4
 post) no float
 SNDR=35

 ❑The thought is that very limited equalization and less noise will
    improve COM sensitivity to MTF impairments





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Results show little correlation between
COM and MTF impairments.


                     



                                                                                                              •  More work needed





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Pam 4 Adjustment

❑Crosstalk is reduced for PAM 4 signaling

           𝐿2−1
                          2 = 0.7454 (L=4)❑𝜎𝑥=      ൗ                 3 𝐿−1

❑Crosstalk thus reduces by 0.7454
❑Suggest multiplying ICN by 0.7454 for PAM4
❑Should we look closer at transition time and amplitude too?
    • Need data
    • Next draft maybe
❑Using Table 179B–4 for this work



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     15

## Page 16

Summary and Recommendations

❑Consider these recommendations
    • ICN MD NEXT <= 1.6 mV (1.19 mV PAM4)
    • ICN MD FEXT <= 3.6 mV (2.7 mV PAM4)
    • ICN <= 4 mV (3 mV PAM4)
    • FOM_ILD <= 0.15 dB
❑Consider these to be normative
    •  IL (at 53.125 GHz) between 7.3 dB and 10 dB
    • COM >= 5 dB for MTF test case 1
    • COM >= 3.5 dB for MTF test case 2





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     16

## Page 17

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

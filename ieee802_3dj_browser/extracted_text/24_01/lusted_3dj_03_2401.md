# C2M Channel Analysis Trends Suggesting COM Parameters Path Forward – January 2024 Interim Update

## Page 1

C2M Channel Analysis Trends Suggesting COM Parameters Path
Forward – January 2024 Interim Update

Rich Mellitz, Samtec
Kent Lusted, Intel





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Introduction

Update to contribution at 11 January 2024 electrical ad hoc
    • https://www.ieee802.org/3/dj/public/adhoc/electrical/24_0111/lusted_3dj_
     elec_01_240111.pdf





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 3

Channel File Sets
akinwale_3df_01_2209
akinwale_3df_01_2307
lim_3dj_01n2_230629
rabinovich_3dj_01_230116
shanbhag_3dj_03a_2305
weaver_3dj_elec_02_230831





                                                                                                                                     3IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 4

Key COM Parameter Changes from Prior

DER_0 = 2E-5
    • Was 2.5E-5
Sample_adjustment range is wider: [-16 18]
    • Was [-8 12]
R_d = 50 ohm
    • Prior was R_d = 45 ohm
    • A_v changes as well to 0.413





                                                                                                                                     4IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 5

C2M COM Configuration Spreadsheet
 P a c k a g e L o s s = 2 . 4 d B , 7 d B , a n d 9 . 1 d B


Table 93A-1 parameters                                                                                                 I/O control                                                       Table 93A–3 parameters

      Parameter                               Setting                        Units      Information                   DIAGNOSTICS                     0                  logical               Parameter                                        Setting                                          Units                    Information
          f_b                               106.25                   GBd                              DISPLAY_WINDOW                   0                  logical       package_tl_gamma0_a1_a2                        [5e-4 0.00065 0.0003]
        f_min                                0.05                     GHz                                  CSV_REPORT                     0                  logical              package_tl_tau                                0.006141                              ns/mm
        Delta_f                                0.01                     GHz                                     RESULT_DIR                .\results\C2M_{date}\                        package_Z_c                          [92 92 ; 70 70; 80 80; 100 100]                     Ohm
        C_d               [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]       nF           [TX RX]                    SAVE_FIGURES                     0                  logical               z_p select                                          [1 3 4]                                                                           [test cases to run]
          L_s                       [0.13 0.15 0.14; 0.13 0.15 0.14 ]           nH          [TX RX]                          Port Order                             [ 1 3 2 4 ]                                z_p (TX)                           [ 8 24 30 45 ; 1 1 1 1; 1 1 1 1 ; 0.5 0.5 0.5 0.5  ]            mm                        [test cases]
        C_b                              [0.3e-4 0.3e-4 ]                   nF           [TX RX]                    RUNTAG           C2M TP1a_COM_model                         z_p (NEXT)                                   [ 8 8 8 8; 0 0 0 0 ;0 0 0 0 ;0 0 0 0   ]                mm                        [test cases]
        R_0                             5.00E+01                Ohm                             COM_CONTRIBUTION                  0                  logical               z_p (FEXT)                         [ 8 24 30 45 ; 1 1 1 1; 1 1 1 1 ; 0.5 0.5 0.5 0.5  ]            mm                        [test cases]
        R_d                                             [ 50 50 ]                Ohm          [TX RX]                        Operational                                                           z_p (RX)                                     [ 8 8 8 8; 0 0 0 0 ;0 0 0 0 ;0 0 0 0   ]                mm                        [test cases]
        A_v                                0.413                     V           vp/vf=                     ERL Pass threshold                   10             dB                  C_p                                        [0.4e-4 0.4e-4]                                   nF                        [TX RX]
         A_fe                                0.413                     V           vp/vf=              COM Pass threshold                  3              db              Floating Tap Control
        A_ne                               0.608                     V                                                                                                  N_bg                                     0                          0 1 2 or 3 groups
           L                               4                                                              DER_0                        2.00E-05                                N_bf                                      4                              taps per group
     M                               32                                                                           T_r                         4.00E-03             ns                    N_f                                      60                            UI span for floating taps
       filter and Eq                                                                                        FORCE_TR                      1                  logical               bmaxg                                           0.2                      max DFE value for floating taps
            f_r                                  0.58                          *fb                                   Min_VEO_Test                     0           mV             B_float_RSS_MAX                                      0.1                                 rss tail tap limit
           c(0)                                 0.55                                   min                      PMD_type                    C2C                                       N_tail_start                                   25                                 (UI) start of tail taps limit
           c(-1)                                          [ -0.4:0.02:0 ]                               [min:step:max]                                                                                                                        Filter: Rx FFE
           c(-2)                                          [  0:.02:0.1 ]                                [min:step:max]                                                                                              ffe_pre_tap_len                                 6                                             UI
           c(-3)                              0                                     [min:step:max]                    T_O                        50            mUI              ffe_post_tap_len                                120                                            UI

           c(-4)                              0                                     [min:step:max]                 samples_for_C2M                  100           samples/UI           ffe_tap_step_size                                0

           c(1)                                          [ -0.2:0.05:0 ]                               [min:step:max]                                                                                       ffe_main_cursor_min                                    0.7
       N_b                              1                            UI                              EW                         0                               ffe_pre_tap1_max                                      0.7
      b_max(1)                               0.75                                       As/dffe1                      MLSE                        0                               ffe_post_tap1_max                                     0.7
    b_max(2..N_b)                          1                                     As/dfe2..N_b                                                                                        ffe_tapn_max                                        0.7
       b_min(1)                            0                                         As/dffe1                         Noise, jitter                                          UI                   ffe_backoff                                   0
    b_min(2..N_b)                              -0.15                          S        As/dfe2..N_b                      sigma_RJ                         0.01               UI          TDR and ERL options
       g_DC                                    [-15:1:-3]                    dB       [min:step:max]                   A_DD                          0.02           V^2/GHz               TDR                                      1                                                     logical
           f_z                                25.16                    GHz                                          eta_0                        1.25E-08           dB                   ERL                                      1                                                     logical
         f_p1                                40.00                    GHz                                    SNR_TX                       33                               ERL_ONLY                                   0                                            ns
         f_p2                                56.00                    GHz                                  R_LM                          0.95                               TR_TDR                                        0.01
      g_DC_HP                                    [-5:1:0]                                  [min:step:max]                                                                    N                                      1000                                                   logical

       f_HP_PZ                           1.328125                   GHz                           minutes_3cwdfdj_2309_unapproved                                             TDR_Butterworth                                1

     Butterworth                           1                                logical       include in fr                  benartsi_3dj_01_2311                                                         beta_x                                     0
      Local Search                           2                                                                mli_3df_02_220316                                                           rho_x                                        0.618
  sample_adjustment                           [-16 18]                                                                                                               TDR_W_TXPKG                                 0                                             UI
                                                                                                                                                                       N_bx                                     20
                                                                                                                                                                                                                               fixture delay time                                                   [ 0 0 ]
                                                                                                                                                                  Tukey_Window                                 1
                                                                                                                                      5 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 6

COM (dB) vs IL die to die – 120 taps


                                                                                                                                                          COM dB
                                                                                                                                                                                                          Smooth

        6


        4
 3dB
2.25dB        2


        0


           10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41
                                                             IL_dB_die_to_die_at_Fnq


                                                                                                                                           6     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

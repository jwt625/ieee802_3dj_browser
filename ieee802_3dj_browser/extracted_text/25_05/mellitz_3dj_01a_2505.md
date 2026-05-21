# S-Parameter Stop Frequency Impact on COM and ERLfor CR/KR and C2M Channels

## Page 1

S-Parameter Stop Frequency Impact on COM and ERL
for CR/KR and C2M Channels


Richard Mellitz, Samtec

 Unresolved D1.3 comment Reference# 47


 IEEE P802.3dj Task Force Plenary May 2025, New Orleans, LA





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Purpose – Considerations for D2.0
Comments

❑Evaluate the impact of s-parameter frequency range on COM and
  ERL computations
❑Address Unresolved D1.3 comment Reference# 47
    • https://www.ieee802.org/3/dj/public/25_03/mellitz_3dj_01_2503.pdf
    • Same presentation with some added data





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Process

❑Compute COM for a collection of posted s-parameter channel files
    • COM 4.8beta3 was modified to limit s-parameters stop frequency using a
     parameter called “flim”
❑Channels were used where s-parameter channels stop frequency
  were greater than or equal to 100 GHz
    • C2M configuration parameter were based .3dj D1.3
    • CR/KR configuration parameter were based .3dj D1.3
❑Compute COM using flim set to 67, 80, 85, 90, and greater than 100
  GHz
❑Compute delta COM and delta ERL
    • COM = COM(flim >100 GHz) – COM(flim)
    • ERL = COM(flim> 100 GHz) – ERL(flim)


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

COM setup

                            Package B                      Package A
                                  (Hi Radix)       Channels      (Low Radix)       C2M
                           45 mm                          4,10 mm

                            Package A                      Package A
                          (Low Radix)       Channels      (Low Radix)        CR/KR
                             12,33 mm                     12/33 mm

❑Since this is an existence proof, only the above configurations were
    utilized
      • Many more are possible
❑C2M COM Parameters were taken from d1.4 Annex 176D.6.2 (COM
   reference model) with Tx FFE turned off.
❑CR/KR COM Parameters were taken from d1.4 178.10.1 (COM reference
   model) with Tx FFE turned off.
❑COM configurtaions are at end

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

C2M Channel Contribution List
(220 Channels)

❑akinwale_3df_01_2307
❑gore_3dj_elec_02_231026a
❑kareti_3dj_02_2309
❑kareti_3dj_elec_02_240111
❑rabinovich_3dj_01_230116
❑weaver_3dj_elec_02_230831
❑sekel_3dj_02_2407





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

CR Channel Contribution List
(91 Channels)

❑akinwale_3dj_01_2311
❑kocsis_3dj_02_2305
❑lim_3dj_03n04_2306205
❑mellitz_3dj_02_elec_230504
❑weaver_3dj_02_2303
❑weaver_3dj_02_2305
❑weaver_3dj_02_2311
❑weaver_3dj_elec_01_230622
❑weaver_3dj_elec_01_230622a

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

Snapshot: COM and ERL vs. flim

                                ❑The s-parameter stop
                                               frequency (flim) to 67 GHz
                                     may have a impact on
                                COM and ERL
                                          ❑Setting flim to 80 GHz does
                                              not appear to be high
                                          enough to significantly
                                                   tighten the limits COM
                                  ❑CR/KR channel had less
                                                      variation
                               ❑What if COM is between
                                                   2.5 and 3.5 dB?


                                                               RED marker – CR/KR
                                                                   BLUE marker -C2M


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

Snapshot: COM and ERL vs. flim
 C O M b e t w e e n 2 . 5 d B a n d 4 d B

                                    ❑Less a COM
                                                   variation is evident
                                                     for channel between
                                                2.5 and 4 dB
                                ❑ERL is variation is
                                                                         still significant using
                                                    flim at 67 GHz





                                                               RED marker – CR/KR
                                                                   BLUE marker -C2M


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

COM vs. Stop Frequency (flim)

                                        ❑Most of the time
                                                                   delta com is small
                                                when flim is 67 GHz





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

COM vs. Stop Frequency (flim)
C O M b e t w e e n 2 . 5 d B a n d 3 . 5 d B

                                  ❑COM is cut by
                                                         about ½ when
                                        COM is between
                                                                 2.5 dB and 3.5 dB





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

ERL vs. Stop Frequency (flim)
                                    ❑ERL is affected
                                                by flim more than
                                   COM





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

Outlier Case Example:





                              ❑ERL impact can greater than COM for a limited stop
                                                    frequency range.
                            ❑TDR example illustrates phantom alias around 1.5 ns
                                  ❑Making up data after the stop frequency can be
                                                         challenging and not specified in the standard
                                                                                   •  Sloping up .. Sloping down … in hole???




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

Options
  ❑  Option A: Change 178A.1.3
          It is recommended that the scattering parameters be measured with a uniform frequency step from a start
      frequency no greater than 10 MHz to a stop frequency of at least 67 GHz. The measurement frequency step
      corresponds to the time span of the pulse response derived from the S- parameters (see 178A.1.6). The frequency
      step should be chosen to be small enough so that all significant components of the pulse response are included.
                 To
          It is recommended that the scatter parameters be measured with a uniform frequency step from a start frequency
     no greater than 10 MHz to a stop frequency of at least 67 GHz. The measurement frequency step corresponds to
      the time span of the pulse response derived from the S- parameters (see 178A.1.6. The stop frequency should be
     chosen high enough and the frequency step should be chosen to be small enough so that all
       significant components of the pulse response are included and not aliased.

           •  Pro: Allows use of current equipment
           •  Con: More burden shifted to users
  ❑  Option B: Require S-parameter stop frequency of at least 100 GHz
           •  Pro: Not hard to do in simulation
           •  Con: Hard on equipment requirements
  ❑  Option D: Require S-parameter stop frequency of at least 85 GHz
           •  Pro: little COM or ERL impact
           •  Con: Still hard on instrument requirements
  ❑  Option C: Require Rx Device to ignore bandwidth above 67 GHz
           •  Pro: Easy on equipment requirements
           •  Con: Not practical for Rx devices

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Summary

❑A 67 GHz stop frequency for s-parameters can impact COM and ERL
   results
❑Most of the time it not an issue
❑Recommendation and Discussion: Option A
   “It is recommended that the scattering parameters be measured with a
  uniform frequency step from a start frequency no greater than 10 MHz to a stop
  frequency of at least 67 GHz. The measurement frequency step corresponds to
  the time span of the pulse response derived from the S-parameters (see
   178A.1.6). The stop frequency should be chosen high enough and the frequency
   step should be chosen to be small enough so that all significant components of
  the pulse response are included and not aliased.”




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 16

COM Spreadsheets





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     16

## Page 17

COM C2M Configuration Spreadsheet



           Parameter             Setting         Units    Information       DIAGNOSTICS              1               logical           Operational
                f_b               106.25        GBd                  DISPLAY_WINDOW           1               logical       ERL Pass threshold            10                dB
              f_min                0.05         GHz                     CSV_REPORT              0               logical     COM Pass threshold           3                db
               Delta_f               0.01         GHz                       RESULT_DIR       .\results\c2m_{date}\              VEC Pass threshold           10.69               db
                         PKG_HiR_CLASSB
         PKG_NAME                                   TX RX         SAVE_FIGURES             0               logical           DER_0                2.00E-05
                          PKG_Module
            z_p select                   [ 1 2 ]                                         Port Order                   [ 1 3 2 4 ]                             T_r                 0.00400                ns
              R_0               50                                RUNTAG            C2M_eval_                     FORCE_TR               1                     logical
                  L                 4                             COM_CONTRIBUTION          0               logical          PMD_type              C2C
         M                32                                                                                      samples_for_C2M           100
                filter and Eq                                         TDR and ERL options                                     T_O                 50
                   f_r                 0.55           *fb                        TDR                 1               logical          EW                  0
                  c(0)                0.55                    min               ERL                  1               logical           MLSE                 0                     logical
                  c(-1)               0                    [min:step:max]       ERL_ONLY               0              ns              ts_anchor                1
                  c(-2)               0                    [min:step:max]        TR_TDR                0.005                      sample_adjustment              [ -16 16]
                  c(-3)               0                    [min:step:max]        N                 1600             logical            Local Search               0
                  c(-4)               0                    [min:step:max]     TDR_Butterworth            1                                     Filter: Rx FFE
                  c(1)                0                    [min:step:max]          beta_x                0                            ffe_pre_tap_len             5                   UI
            N_b               1             UI                            rho_x                 0.618                         ffe_post_tap_len            14                   UI
            b_max(1)              0.75                      As/dffe1       TDR_W_TXPKG             0                         ffe_pre_tap1_max              0.7               (normalized)
          b_max(2..N_b)            0.3                    As/dfe2..N_b          N_bx                20                        ffe_post_tap1_max             0.7               (normalized)
            b_min(1)             0                       As/dffe1         fixture delay time                 [ 0 0 ]                         ffe_tapn_max                0.7               (normalized)
                                                                                                                                                                                                     FV-
          b_min(2..N_b)            -0.15           S      As/dfe2..N_b      Tukey_Window             1                     FFE_OPT_METHOD       MMSE                       LMS or
                                                                                                                                    MMSE
             g_DC               0           dB     [min:step:max]            Z_t                  46.25         179B.4.2      num_ui_RXFF_noise          1024
                  f_z                42.50        GHz                          Noise, jitter                               UI          Floating Tap Control
               f_p1               42.50        GHz                         sigma_RJ                0.01             UI             N_bg                 2        0 1 2 or 3 groups
               f_p2              106.25        GHz                      A_DD                  0.02        V^2/GHz            N_bf                  4         taps per group
           g_DC_HP               [-5:1:0]                 [min:step:max]          eta_0                1.00E-08         dB               N_f                  50        UI span for floating taps
                                                                                                                                       max DFE value for
            f_HP_PZ           1.328125       GHz                       SNR_TX                 33.5                         bmaxg                  0.05
                                                                                                                                                                                                          floating taps
           Butterworth            1              logical     include in fr         R_LM                  0.95                       B_float_RSS_MAX            1           rss tail tap limit
                                                                                                                                                         N_tail_start              15          (UI) start of tail taps limit



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     17

## Page 18

COM C2M Package Configuration
Spreadsheet

                                                                      .START                       PKG_HiR_CLASSB
                                                                   Parameter                              Setting                           Units
                                                                C_d               [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]         nF
                                                                             L_s                      [0.13 0.15 0.14; 0.13 0.15 0.14 ]             nH
                                                                C_b                              [0.3e-4 0.3e-4 ]                     nF
                                                                R_d                                         [ 46.25 46.25 ]               Ohm
                                                             package_tl_gamma0
                                                                                                                                                  [ 0.0005 0.00065 0.000293 ]
                                                                  _a1_a2
                                                                      package_tl_tau                        0.006141                   ns/mm
                                                                   package_Z_c                [87.5 87.5 ; 95 95 ; 100 100; 78 78]         Ohm
                                                                     z_p (TX)           [ 45 45 45 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]   mm
                                                                    z_p (NEXT)         [ 45 45 45 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]  mm
                                                                    z_p (FEXT)          [ 45 45 45 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]  mm
                                                                     z_p (RX)           [ 45 45 45 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]  mm
                                                                C_p                              [0.4e-4 0.4e-4]                     nF
                                                                  A_v                                0.385                      V
                                                                       A_fe                               0.385                      V
                                                               A_ne                               0.481                      V
                                                                  .END


                                                                      .START                       PKG_Module
                                                                   Parameter                              Setting                           Units
                                                                C_d               [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]         nF
                                                                             L_s                      [0.13 0.15 0.14; 0.13 0.15 0.14 ]             nH
                                                                C_b                              [0.3e-4 0.3e-4 ]                     nF
                                                                R_d                                         [ 46.25 46.25 ]               Ohm
                                                             package_tl_gamma0
                                                                                                                                                    [ 0.0005 0.00089 0.0002 ]
                                                                  _a1_a2
                                                                      package_tl_tau                        0.006141                   ns/mm
                                                                   package_Z_c             [87.5 87.5 ; 92.5 92.5 ; 100 100; 100 100]       Ohm
                                                                     z_p (TX)             [4 10 10 10  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm
                                                                    z_p (NEXT)           [4 10 10 10  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm
                                                                    z_p (FEXT)            [4 10 10 10  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm
                                                                     z_p (RX)             [4 10 10 10  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm
                                                                C_p                              [0.4e-4 0.4e-4]                     nF
                                                                  A_v                                0.385                      V
                                                                       A_fe                               0.385                      V
                                                               A_ne                               0.481                      V
                                                                  .END
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     18

## Page 19

COM CR/KR Configuration Spreadsheet


                                   Table 93A-1 parameters                                                                     I/O control                                                           Operational
  Parameter                                 Setting                          Units     Information          DIAGNOSTICS              1               logical        ERL Pass threshold              10                    dB
     f_b                                    106.25                      GBd                     DISPLAY_WINDOW            1               logical     COM Pass threshold             3                     db
    f_min                                     0.05                       GHz                        CSV_REPORT               0               logical            DER_0                   2.00E-04
    Delta_f                                    0.01                       GHz                           RESULT_DIR       .\results\CRKR_{date}\                         T_r                    0.00600                     ns
    C_d                   [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]         nF         [TX RX]            SAVE_FIGURES              1               logical           FORCE_TR                 1                           logical
      L_s                           [0.13 0.15 0.14; 0.13 0.15 0.14 ]             nH        [TX RX]                Port Order                     [ 1 3 2 4 ]                       PMD_type                C2C
    C_b                                 [0.3e-4 0.3e-4 ]                     nF         [TX RX]             RUNTAG          KR_pkgA_67g6ps                  EW                    1
     R_0                                  50                   Ohm                    COM_CONTRIBUTION           0               logical            MLSE                   1                           logical
 PKG_NAME              PKG_LowR_CLASSA PKG_LowR_CLASSA                      TX RX                                                                            ts_anchor                 1
  z_p select                                               [ 1 2 ]                                                           TDR and ERL options                       sample_adjustment             [-24 24]
       L                                  4                                                      TDR                  1               logical             Local Search                2
   M                                  32                                                             ERL                  1               logical                                                           Filter: Rx FFE
                                                   filter and Eq                                                   ERL_ONLY                0              ns            ffe_pre_tap_len               6                          UI
      f_r                                      0.55                            *fb                           TR_TDR                  0.005                          ffe_post_tap_len               15                         UI
      c(0)                                      0.55                                  min              N                   4000             logical        ffe_pre_tap1_max                0.7                   (normalized)
      c(-1)                                0                                     [ -0.34:.02:0] [min:step:max]        TDR_Butterworth             1                          ffe_post_tap1_max                0.7                   (normalized)
      c(-2)                                0                                     [ 0.14:.02:0] [min:step:max]             beta_x                 0                           ffe_tapn_max                  0.7                   (normalized)
      c(-3)                                0                                     [min:step:max]             rho_x                   0.618                      num_ui_RXFF_noise             2048
      c(-4)                                0                                     [min:step:max]        TDR_W_TXPKG              0               UI                                                Floating Tap Control
      c(1)                                 0                                     [ -0.2:.02:0] [min:step:max]            N_bx                  15             ??              N_bg                   2          0 1 2 or 3 groups
    N_b                                 1                               UI                               fixture delay time                  [ 0 0 ]                            N_bf                   4           taps per group
  b_max(1)                                   0.85                                      As/dffe1          Tukey_Window              1                               N_f                    80           UI span for floating taps
b_max(2..N_b)                            0                                     As/dfe2..N_b                 Z_t                     42.5                         bmaxg                     0.05       max FFE value for floating taps
  b_min(1)                               0                                       As/dffe1                          Noise, jitter                      UI               N_tail_start                 16            (UI) start of tail taps limit
b_min(2..N_b)                            0                             S      As/dfe2..N_b             sigma_RJ                  0.01              UI   pulse response truncation thres        0.00001
    g_DC                                        [-10:1:0]                      dB     [min:step:max]           A_DD                   0.02         V^2/GHz               flim                   6.70E+10
      f_z                                     42.50                       GHz                               eta_0                 1.00E-08         dB
     f_p1                                    42.50                       GHz                           SNR_TX                  33.5
     f_p2                                   106.25                      GHz                          R_LM                   0.95
  g_DC_HP                                        [-6:1:0]                                  [min:step:max]
   f_HP_PZ                                1.328125                     GHz




      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     19

## Page 20

COM CR/KR Package Configuration
Spreadsheet





                                  .START                        PKG_LowR_CLASSA
                                                                  Table 93A–3 parameters
                               Parameter                                 Setting                          Units     Information
                        package_tl_gamma0_a1_a2                       [ 0.0005 0.00089 0.0002 ]
                                package_tl_tau                             0.006141                  ns/mm
                               package_Z_c                   [87.5 87.5 ; 95 95 ; 100 100; 100 100]         Ohm
                                R_d                                              [ 46.25 46.25]                Ohm        [TX RX]
                                  z_p (TX)                      [ 12 33 33 33 ; 1.8 1.8 1.8 1.8 ; 0 0 0 0 ; 0 0 0 0 ]     mm       [test cases]
                                z_p (NEXT)                    [ 12 33 33 33 ; 1.8 1.8 1.8 1.8 ; 0 0 0 0 ; 0 0 0 0 ]     mm       [test cases]
                                 z_p (FEXT)                     [ 12 33 33 33 ; 1.8 1.8 1.8 1.8 ; 0 0 0 0 ; 0 0 0 0 ]     mm       [test cases]
                                 z_p (RX)                      [ 12 33 33 33 ; 1.8 1.8 1.8 1.8 ; 0 0 0 0 ; 0 0 0 0 ]     mm       [test cases]
                                C_p                                 [0.4e-4 0.4e-4]                     nF         [TX RX]
                                 A_v                                    0.385                      V        Vf=0.400
                                  A_fe                                    0.385                      V        Vf=0.399
                               A_ne                                    0.481                      V        Vf=0.400
                                .END





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     20

# COM 4.2 Update

## Page 1

COM update 4.2

Richard Mellitz, Samtec
Brandon Gore, Samtec
Adam Gregory, Samtec



Janua24ry 204





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Highlights

❑New Keywords:
    • Time Axis
    • Txpskew, Txnskew, Rxpskew, Pxnskew
    • PKG_NAME, .START, .END
❑New output
    • SCMR_dB
❑Rx FFE Bug fix





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       2

## Page 3

Equalization Display and RxFFE Floating taps

C O M 4 . 2 U P D AT E S

Keywords:
❑Time Axis : UI or S
    • X axis annotation.
    • Updated figure display (on right)





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       3

## Page 4

Rx FFE Bug fix

C O M 4 . 2 U P D AT E S

 ❑Bug Fix: Problem resolved: RxFFE fails for channel with short delay or
    large RxFFE ranges and for COM using pulse response input
 ❑The fix is just added some 0 voltage pre delay to the pulse response
 ❑Applicable to most Rx FFE optimization methods implimentations
 ❑Used for
      • https://www.ieee802.org/3/dj/public/adhoc/electrical/23_1026/mellitz_3dj_
      elec_01_231026.pdf
    and
      • https://www.ieee802.org/3/dj/public/adhoc/electrical/23_1026/mellitz_3dj_
      elec_02_231026.pdf



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       4

## Page 5

COM 4.2 updates


❑Keywords: Txpskew, Txnskew, Rxpskew, Pxnskew
    • Units are picoseconds (can be negative)
    • Add port delay to tp0-tp5 channel
          • See:
          https://www.ieee802.org/3/dj/public/adhoc/electrical/23_1207/mellitz_3dj_elec_01_23
          1207.pdf
❑Added output SCMR_dB as in mellitz_3dj_elec_01_231207





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       5

## Page 6

Package “A” and “B” support

    C O M 4 . 2 U P D AT E S

❑Support for different Tx and Rx package
   types in the same config sheet
❑New keywords and syntax

  PKG_NAME        PKGA_2023 PKGM                  TX RX

❑PKG_NAME corresponds to .START and       Table 93A–3.STARTparameters                  PKG_HiR_CLASSB                     [2.8 5.6 6.7 9.4] dB
                                                                                          Parameter                                  Setting                        Units  Information  .END package sections
                                                                                package_tl_gamma0_a1_a2                     [ 0.0005 0.00065 0.000293 ]
                                                                                              package_tl_tau                           0.006141                 ns/mm     • Two names exact name required separated
      by white spec (no brackets)                                     package_Z_c                   [87.5 87.5 ; 95 95 ; 100 100; 78 78]        Ohm
                                                                                     R_d                                                  [ 50 50 ]                Ohm    [TX RX]
❑.START and .END must be                                      z_pz_p(NEXT)(TX)               [[ 88 2424 3030 4545 ;; 22 22 22 2;2; 1.31.3 1.31.3 1.31.3 1.31.3 ;; 1.51.5 1.51.5 1.51.5 1.51.5  ]] mmmm   [test[test cases]cases]
                                                                                           z_p (FEXT)              [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ] mm   [test cases]     • in column A and in rows after the main body
                                                                                            z_p (RX)               [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ] mm   [test cases]
                                                                                     C_p                                  [0.4e-4 0.4e-4]                    nF     [TX RX]     • in upper case
                                                                                       A_v                                  [ 0.4049 0.4114 0.4132 0.4173 ]           V    Vf=0.400
                                                                                              A_fe                                  [ 0.4049 0.4114 0.4132 0.4173 ]           V     Vf=0.399❑Original package sections are required
                                                                                    A_ne                                     [ 0.600 0.600 0.600 0.600]             V     Vf=0.400
  but not used if PKG_NAME is used                       .END


     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       6

## Page 7

Main body for configurable packages

      C O N F I G U R AT I O N S H E E T




                                     Table 93A-1 parameters                                                                     I/O control                                                                                       Table 93A–3 parameters
    Parameter                               Setting                         Units     Information                DIAGNOSTICS                   1                logical             Parameter                                    Setting                                      Units                 Information
       f_b                               106.25                    GBd                          DISPLAY_WINDOW                1                logical     package_tl_gamma0_a1_a2                   [5e-4 0.00065 0.0003]                                                     rqd syntx
      f_min                                0.05                      GHz                              CSV_REPORT                   0                logical            package_tl_tau                            0.006141                            ns/mm                 rqd syntx
      Delta_f                                0.01                      GHz                                RESULT_DIR             .\results\C2M_{date}\                     package_Z_c                      [92 92 ; 70 70; 80 80; 100 100]                  Ohm                  rqd syntx
      C_d               [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]        nF         [TX RX]                  SAVE_FIGURES                  0                logical             z_p select                                          [3]                                                             rqd syntx
        L_s                      [0.13 0.15 0.14; 0.13 0.15 0.14 ]            nH         [TX RX]                       Port Order                          [ 1 3 2 4 ]                             z_p (TX)                     [ 8 24 30 45 ; 1 1 1 1; 1 1 1 1 ; 0.5 0.5 0.5 0.5  ]          mm                   rqd syntx
      C_b                              [0.3e-4 0.3e-4 ]                     nF         [TX RX]                  RUNTAG         C2M TP1a_COM_model                     z_p (NEXT)                             [ 8 8 8 8; 0 0 0 0 ;0 0 0 0 ;0 0 0 0   ]              mm                   rqd syntx
      R_d                                              [ 50 50 ]                 Ohm        [TX RX]             COM_CONTRIBUTION               0               logical              z_p (FEXT)                   [ 8 24 30 45 ; 1 1 1 1; 1 1 1 1 ; 0.5 0.5 0.5 0.5  ]          mm                   rqd syntx
      R_0                              50                   Ohm                                                    Operational                                      z_p (RX)                               [ 8 8 8 8; 0 0 0 0 ;0 0 0 0 ;0 0 0 0   ]              mm                   rqd syntx
   PKG_NAME                PKG_HiR_CLASSB PKG_Module                        TX RX                  ERL Pass threshold                10            dB                C_p                                  [0.4e-4 0.4e-4]                                nF                   rqd syntx
      A_v                                0.413                      V        rqd syntx           COM Pass threshold                3             db                                                                    Floating Tap Control
      A_fe                                0.413                      V        rqd syntx                                                                           N_bg                                  0                        0 1 2 or 3 groups
      A_ne                                0.608                      V        rqd syntx                    DER_0                     2.00E-05                             N_bf                                  4                           taps per group
         L                                4                                                                        T_r                      4.00E-03            ns                 N_f                                  120                         UI span for floating taps
    M                               32                                                         FORCE_TR                    1                logical             bmaxg                                       0.2                    max DFE value for floating taps
                                                           filter and Eq                                                     Min_VEO_Test                  0          mV           B_float_RSS_MAX                                 0.1                               rss tail tap limit
         f_r                                  0.55                           *fb                                PMD_type                  C2C                                  N_tail_start                               25                              (UI) start of tail taps limit
        c(0)                                 0.55                                   min                                                                                                                                                                                             Filter: Rx FFE
        c(-1)                                          [ -0.4:0.02:0 ]                               [min:step:max]                                                                                    ffe_pre_tap_len                             8                                        UI
        c(-2)                                          [  0:.02:0.1 ]                                [min:step:max]                  T_O                      50           mUI            ffe_post_tap_len                             24                                       UI
        c(-3)                              0                                     [min:step:max]              samples_for_C2M                100         samples/UI         ffe_tap_step_size                             0
        c(-4)                              0                                     [min:step:max]                                                                              ffe_main_cursor_min                           1
        c(1)                               0                                     [min:step:max]              EW                       0                            ffe_pre_tap1_max                             1
      N_b                              1                            UI                                 MLSE                      0                           ffe_post_tap1_max                            1
    b_max(1)                               0.75                                       As/dffe1                                                                                 ffe_tapn_max                              1
  b_max(2..N_b)                          1                                     As/dfe2..N_b                                Noise, jitter                         UI                ffe_backoff                               0
    b_min(1)                            0                                        As/dffe1                      sigma_RJ                      0.01             UI
  b_min(2..N_b)                             -0.15                           S       As/dfe2..N_b                 A_DD                       0.02         V^2/GHz                                                TDR and ERL options
      g_DC                                   [-15:1:0]                      dB     [min:step:max]                    eta_0                     1.25E-08          dB               TDR                                  1                                               logical
        f_z                                59.03                      GHz                                SNR_TX                     33                                ERL                                   1                                               logical
       f_p1                                59.03                      GHz                              R_LM                       0.95                          ERL_ONLY                                0                                         ns
       f_p2                               106.25                     GHz                                                                                       TR_TDR                                    0.01
    g_DC_HP                                   [-5:1:0]                                  [min:step:max]       minutes_3cwdfdj_2309_unapproved                                  N                                  1000                                             logical
     f_HP_PZ                           1.328125                    GHz                                benartsi_3dj_01_2311                                             TDR_Butterworth                             1
   Butterworth                           1                                logical      include in fr               mli_3df_02_220316                                                    beta_x                                 0
   Local Search                           2                                                                                                                                    rho_x                                   0.618
sample_adjustment                          [-24 24]                                                    [ mn max ]                                                                   TDR_W_TXPKG                              0                                        UI
    ts_anchor                            1                                                                                                                     N_bx                                  20
                                                                                                                                                                                                                  fixture delay time                                             [ 0 0 ]
                                                                                                                                                         Tukey_Window                              1
         IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       7

## Page 8

Package spec is below the main body
 C O N F I G U R AT I O N S H E E T



      .START                     PKG_LowR_CLASSA                   [2.44 5.7] dB                               .START                          PKG_Module

    Table 93A–3                                                                                             Table 93A–3 parameters
    parameters
     Parameter                               Setting                         Units     Information                   Parameter                                  Setting                          Units       Information
package_tl_gamma0_
                                                   [ 0.0005 0.00089 0.0002 ]                                             package_tl_gamma0_a1_a2                       [ 0.0005 0.00089 0.0002 ]
       a1_a2
   package_tl_tau                        0.006141                  ns/mm                                  package_tl_tau                           0.006141                  ns/mm
    package_Z_c               [87.5 87.5 ; 95 95 ; 100 100; 100 100]        Ohm                                  package_Z_c                  [87.5 87.5 ; 95 95 ; 100 100; 100 100]        Ohm
       R_d                                              [ 50 50 ]                 Ohm        [TX RX]                      R_d                                                  [ 50 50 ]                 Ohm         [TX RX]
      z_p (TX)                [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]    mm        [test cases]                                                                                                                z_p (TX)                     [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]       mm         [test cases]
     z_p (NEXT)               [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]    mm        [test cases]
                                                                                                               z_p (NEXT)                    [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]       mm         [test cases]
     z_p (FEXT)               [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]    mm        [test cases]
                                                                                                               z_p (FEXT)                    [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]       mm         [test cases]      z_p (RX)                [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]    mm        [test cases]
       C_p                              [0.4e-4 0.4e-4]                    nF         [TX RX]                      z_p (RX)                     [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]       mm         [test cases]
       A_v                              [ 0.4057 0.4143 0.4143 0.4143]            V        Vf=0.400                     C_p                                  [0.4e-4 0.4e-4]                     nF          [TX RX]
       A_fe                              [ 0.4057 0.4143 0.4143 0.4143]            V        Vf=0.399                      A_v                                   [ 0.4057 0.4057 0.4057 0.4057]             V         Vf=0.400
      A_ne                                 [ 0.600 0.600 0.600 0.600]              V        Vf=0.400                       A_fe                                   [ 0.4057 0.4057 0.4057 0.4057]             V         Vf=0.399
       .END                                                                                           A_ne                                      [ 0.600 0.600 0.600 0.600]               V         Vf=0.400
                                                                                                          .END
      .START                       PKG_HiR_CLASSB                     [2.8 5.6 6.7 9.4] dB
    Table 93A–3                                                                                                 .START                               PKG_Null
    parameters
     Parameter                               Setting                         Units     Information              Table 93A–3 parameters
package_tl_gamma0_
                                                  [ 0.0005 0.00065 0.000293 ]                                                     Parameter                                  Setting                          Units       Information
       a1_a2
   package_tl_tau                        0.006141                  ns/mm                         package_tl_gamma0_a1_a2                    [5e-4 0.001 0.03]
    package_Z_c                [87.5 87.5 ; 95 95 ; 100 100; 78 78]        Ohm
                                                                                                                   package_tl_tau                           0.006141                  ns/mm       R_d                                              [ 50 50 ]                 Ohm        [TX RX]
                                                                                                             package_Z_c                     [92 92 ; 70 70; 80 80; 100 100]          Ohm
      z_p (TX)            [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]  mm        [test cases]
                                                                                                       R_d                                                  [ 50 50 ]                 Ohm         [TX RX]
     z_p (NEXT)          [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]  mm        [test cases]                     z_p (TX)                            [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]       mm         [test cases]
                                                                                                               z_p (NEXT)                          [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]       mm         [test cases]
     z_p (FEXT)           [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]  mm        [test cases]                    z_p (FEXT)                          [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]       mm         [test cases]
                                                                                                                z_p (RX)                            [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]       mm         [test cases]
      z_p (RX)            [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]  mm        [test cases]
                                                                                                       C_p                                       [0 0 ]                         nF          [TX RX]
       C_p                              [0.4e-4 0.4e-4]                    nF         [TX RX]                                                                                                         A_v                                       0.5                       V         Vf=0.400
       A_v                               [ 0.4049 0.4114 0.4132 0.4173 ]            V        Vf=0.400
                                                                                                                 A_fe                                       0.5                       V         Vf=0.400
       A_fe                              [ 0.4049 0.4114 0.4132 0.4173 ]            V        Vf=0.399
                                                                                                     A_ne                                    0.61                       V      A_ne                                 [ 0.600 0.600 0.600 0.600]              V        Vf=0.400
       .END                                                                                               .END
  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       8

## Page 9

Summary

❑Syntax added align capability for packages to baseline
❑Other syntax added to improve TF investigations toward baseline
❑Bug fix for Rx FFE
    • not core to optimization method.
❑Rx FFE hooks for next beta version added but not specified yet
    • For consensus activity





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       9

## Page 10

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

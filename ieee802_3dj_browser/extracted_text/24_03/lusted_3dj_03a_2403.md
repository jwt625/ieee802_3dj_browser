# COM Reference RX Progress Update – 11 March 2024

## Page 1

COM Reference RX Progress
  Update – 11 March 2024
Kent Lusted, Intel Corporation, IEEE P802.3dj Task Force Electrical Track
                               Chair
                        Rich Mellitz, Samtec





                                                 IEEE P802.3dj Task Force, March 2024                                                   1

## Page 2

Review: Adopted COM Ref
 RX Framework
  • At the January 2024 interim
   meeting, the TF adopted (related
   to COM):
       • New reference RX framework of
      RXFFE+1DFE
       • New MMSE coefficient
       optimization procedure




https://www.ieee802.org/3/dj/public/24_01/healey_3dj_01_2401.pdf





                                                                 IEEE P802.3dj Task Force, March 2024                                                   2

## Page 3

Review: Adopted MLSE Equation for
 Evaluation of Channels
  • At the January 2024 interim
   meeting, the TF adopted (related
   to COM) the MLSE Eq U1.c for
   evaluation
       • Implementation penalty = TBD
  • Note: No commitment to use
   MLSE effect in COM for any
    electrical interface or PMD



https://www.ieee802.org/3/dj/public/24_01/shakiba_3dj_01b_2401.pdf



                                                                 IEEE P802.3dj Task Force, March 2024                                                   3

## Page 4

COM Work Item List

Implemented and in Task Force test/use:
• RXFFE + 1 DFE framework and MMSE coef optimization   Thank you to Tobey P.-R. Li
                                                                                               for the thorough review of
                                                      COM v4.3 that identified
                                                                                          several bugs in the indexing.Currently in development:
• FFE Floating taps – operational but not optimal yet
• MLSE Eq U1.c – initial capability in place

In the queue:



                                                             IEEE P802.3dj Task Force, March 2024                                                   4

## Page 5

Current Status – 11 March 2024

• Starting from COM Version 4.3
     • “Release notes” at :
      https://www.ieee802.org/3/dj/public/adhoc/electrical/24_0229/lusted_3dj_elec_01
     a_240229.pdf
     • COM tool at: https://www.ieee802.org/3/dj/public/tools/index.html
• Functions added or changed in the COM version 4.4
     • CDF_inv_ev
     • Findbankloc
     • FOM_rxffe_floating_taps
     • MLSE_U3
     • MMSE
     • MMSE_FOM
     • read_ParamConfigFile



                                                             IEEE P802.3dj Task Force, March 2024                                                   5

## Page 6

Observations with COM v4.4
• Margin seems “quite a bit improved” from COM v4.3 (see slide 7)
      •  Initial bench testing was only for a few cases
• Feed back resolved indexing issues in COM 4.3
      • COM margin reporting that may be slightly pessimistic (in some cases)
      •  Expect improved COM margin as a result
• Floating taps are implemented but suboptimal
      • The keyword RXFFE_FLOAT_CTL can be either “FOM” (default if not specified) or “ISI”
• MLSE capability
      •  Initial implementation of U1.c function in code per shakiba_3dj_01_2401
      • Keywords for MLSE:
               •  0 = (no MLSE default if not specified),
               •  1 = U0 MLSE,
               •  2 = experimental MLSE (Do not Use),
               •  3 = U1.c MLSE

• Same limitations as v4.3
      • See slide 6 of
       https://www.ieee802.org/3/dj/public/adhoc/electrical/24_0229/lusted_3dj_elec_01a_240229.pdf


                                                             IEEE P802.3dj Task Force, March 2024                                                   6

## Page 7

Weaver_3dj_elec_01_230622 Example
        Old Method                   New Method                 New Method
      Local Search = 2                         Local Search = 2                         Local Search = 0
     FFE_OPT_METHOD = FV-LMS           num_ui_RXFF_noise =1024             num_ui_RXFF_noise = 4096
                                    FFE_OPT_METHOD = MMSE           FFE_OPT_METHOD = MMSE

     FOM:       13 dB                 FOM:       11 dB                 FOM:       11 dB
      TXFFE coefficients: [0 -0.05 0.95 0]        TXFFE coefficients: [0 0 1 0]             TXFFE coefficients: [0 0 1 0]
     SNR ISI:       28 dB                SNR ISI:       28 dB                SNR ISI:       28 dB
      CTLE DC gain:    -4 dB                 CTLE DC gain:   0 dB                  CTLE DC gain:   0 dB
     CTF peaking gain: -2.4 dB               CTF peaking gain: -0.084 dB            CTF peaking gain: -0.084 dB
     Symbol Available signal: 0.0074777      Symbol Available signal: 0.0092075      Symbol Available signal: 0.0092086
      *Die to die loss = 38.2359 dB             *Die to die loss = 38.2359 dB             *Die to die loss = 38.2359 dB
      run time = 0.923739 min                run time = 2.31487 min                 run time = 201.345 min
    WC All cases FAIL ... COM = 1.692 dB    WC All cases FAIL ... COM = 2.639 dB    WC All cases FAIL ... COM = 2.639 dB


                                                           Note: Channel used was KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_thru“Die to Die loss” is new in command window for v4.3
                                                                (see slide 10)
                                                                     IEEE P802.3dj Task Force, March 2024                                                   7

## Page 8

Next Steps

• Participants are asked to review COM code changes to ensure
 alignment with the adopted proposals per healey_3dj_01_2401 slides
 5-15 and shakiba_3dj_01b_2403
    • Need a few volunteers to cross check a few channel analysis results
• Please start using COM v4.4 in channel analysis and consider
  contributions for the electrical ad hocs and May interim
    • Floating taps may yield sub-optimal results. Caution urged here.
    • Initial U1.c MLSE function (U0 EQ also still in the code)
• Create COM configuration spreadsheets after more baseline COM
 parameter values are adopted
• Send bug reports or functional issues to Kent and Rich


                                                             IEEE P802.3dj Task Force, March 2024                                                   8

## Page 9

Summary

• The COM release v4.4 is focused on fixes to adopted RXFFE + 1 DFE
 framework and MMSE coef optimization and initial implementation of FFE
  floating tap and MSLE U1.c
     • Use caution with floating taps and MLSE
• We must get the adopted framework and functionality correct FIRST …
 then work on improving run time and adding the new adopted features
     • Other requests/changes/improvements/features/etc are not being considered at this
     time until the backlog is cleared
• More releases planned soon that incorporate the other adopted features
 and/or bug fixes
     • Next update in the electrical ad hoc meetings and May interim meeting


                                                             IEEE P802.3dj Task Force, March 2024                                                   9

## Page 10

Channel files used are from
 weaver_3dj_elec_01_230622
             Subdirectory: NPC_300mm_BP_800mm_NPC_300mm_room_temp

              KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_thru

KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_FEXT1   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_NEXT1

KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_FEXT2   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_NEXT2

KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_FEXT3   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_NEXT3

KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_FEXT4   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_NEXT4

KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_FEXT5   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_NEXT5

KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_FEXT6   KR_ch_3in_PCB_NPC_300mm_29AWG_BP_800mm_27AWG_NPC_300mm_29AWG_NEXT6





                                                                        IEEE P802.3dj Task Force, March 2024                                                  10

## Page 11

Main Configuration


  Parameter                                 Setting                          Units     Information          DIAGNOSTICS              1               logical           Parameter                  Setting                     Units                Information                                       Receiver testing
     f_b                                    106.25                      GBd                     DISPLAY_WINDOW            1               logical    package_tl_gamma0_a1_a2  [5e-4 0.00065 0.0003]                                                       RX_CALIBRATION                0                        logical
    f_min                                     0.05                       GHz                        CSV_REPORT               0               logical          package_tl_tau              0.006141              ns/mm                                      Sigma BBN step                5.00E-03               V
    Delta_f                                    0.01                       GHz                           RESULT_DIR       .\results\CRKR_{date}\                   package_Z_c       2 92 ; 70 70; 80 80; 100 10         Ohm                                                              ICN parameters
    C_d                   [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]         nF         [TX RX]            SAVE_FIGURES              0               logical             z_p (TX)                 ; 1 1 1 1; 1 1 1 1 ; 0.5 0.       mm                 [test cases to run]                    f_v                       0.278                  Fb
      L_s                           [0.13 0.15 0.14; 0.13 0.15 0.14 ]             nH        [TX RX]                Port Order                     [ 1 3 2 4 ]                          z_p (NEXT)               ; 1 1 1 1; 1 1 1 1 ; 0.5 0.       mm                    [test cases]                           f_f                       0.278                  Fb
    C_b                                 [0.3e-4 0.3e-4 ]                     nF         [TX RX]             RUNTAG            KR_set1_eval_                        z_p (FEXT)               ; 1 1 1 1; 1 1 1 1 ; 0.5 0.       mm                    [test cases]                      f_n                       0.278                  Fb
     R_0                                  5.00E+01                 Ohm                    COM_CONTRIBUTION           1               logical             z_p (RX)                 ; 1 1 1 1; 1 1 1 1 ; 0.5 0.       mm                    [test cases]                      f_2                      61.625                GHz
    R_d                                                  [ 50 50 ]                 Ohm        [TX RX]                                                                    C_p                 [0.4e-4 0.4e-4]                 nF                     [test cases]                      A_ft                      0.450                V
 PKG_NAME               PKG_HiR_CLASSB  PKG_HiR_CLASSB                       TX RX                       TDR and ERL options                                                       Operational                                                                A_nt                      0.450                V
    A_v                                    0.413                      V                            TDR                  1               logical        ERL Pass threshold              10                    dB
    A_fe                                    0.413                      V                                ERL                  1               logical     COM Pass threshold             3                     db                                           Parameter                   Setting
    A_ne                                    0.608                      V                           ERL_ONLY                0              ns              DER_0                   1.00E-04                                                          board_tl_gamma0_a1_a2   [0 6.44084e-4 3.6036e-05]    1.4 db/in @ 53.125G
  z_p select                                         [3]                                                       TR_TDR                   0.01                                  T_r                    0.00400                     ns                                               board_tl_tau                5.790E-03            ns/mm
       L                                  4                                              N                   4000             logical           FORCE_TR                 1                           logical                                           board_Z_c                   100             Ohm
   M                                  32                                                       TDR_Butterworth             1                          PMD_type                C2C                                                                    z_bp (TX)                   32            mm
                                                   filter and Eq                                                          beta_x                 0                      EW                    1                                                                    z_bp (NEXT)                  32            mm
      f_r                                      0.58                            *fb                               rho_x                   0.618                          MLSE                   0                           logical                                         z_bp (FEXT)                  32            mm
      c(0)                                      0.55                                  min            TDR_W_TXPKG              0               UI               ts_anchor                 1                                                                     z_bp (RX)                   32            mm
      c(-1)                                              [ -0.4:0.05:0 ]                               [min:step:max]            N_bx                  20                        sample_adjustment                  [ -8 8 ]                                                                  C_0                      [0.2e-4 0]                 nF
      c(-2)                                               [  0:.05:0.1 ]                                [min:step:max]         fixture delay time                  [ 0 0 ]                               Local Search                2                                                                    C_1                      [0.2e-4 0]                 nF
      c(-3)                                 0                                    [min:step:max]        Tukey_Window              1                                                                                  Filter: Rx FFE                                                           Include PCB                  0                        logical
      c(-4)                                 0                                    [min:step:max]                       Noise, jitter                      UI            ffe_pre_tap_len               6                          UI                                                     Seletions (rectangle, gaussian,dual_rayleigh,triangle
      c(1)                                 0                                    [min:step:max]            sigma_RJ                  0.01              UI           ffe_post_tap_len               24                         UI                                  Histogram_Window_Weight         gaussian                selection
    N_b                                 1                               UI                          A_DD                   0.02         V^2/GHz       ffe_pre_tap1_max              1                    (normalized)                                        Qr                        0.02                      UI
  b_max(1)                                   0.75                                      As/dffe1                eta_0                 4.00E-09         dB          ffe_post_tap1_max             1                    (normalized)
b_max(2..N_b)                                  0.3                                    As/dfe2..N_b            SNR_TX                 33                           ffe_tapn_max                1                    (normalized)
  b_min(1)                               0                                       As/dffe1             R_LM                   0.95                     FFE_OPT_METHOD         MMSE                                   FV-LMS or MMSE
b_min(2..N_b)                                  -0.15                            S      As/dfe2..N_b                                                             num_ui_RXFF_noise             1024
    g_DC                                        [-10:1:0]                      dB     [min:step:max]                                                                                                             Floating Tap Control
      f_z                                     42.50                       GHz                                                                            N_bg                   0          0 1 2 or 3 groups
     f_p1                                    42.50                       GHz                               baseline                                                N_bf                   4           taps per group
     f_p2                                   106.25                      GHz                         new                                                    N_f                    80           UI span for floating taps
  g_DC_HP                                       [-5:1:0]                                  [min:step:max]        relevant for RxFFE                                       bmaxg                      0.2        max DFE value for floating taps
   f_HP_PZ                                1.328125                     GHz                        adjusted in experiment                                     B_float_RSS_MAX              1             rss tail tap limit
 Butterworth                             1                                 logical     include in fr                                                                                N_tail_start                 25            (UI) start of tail taps limit
                                      This was updated to [-10:1:0]. Error in prior file.
              Note: the values in white boxes and red boxes listed here are not baseline proposed parameter values.


                                                                        IEEE P802.3dj Task Force, March 2024                                                  11

## Page 12

Configuration for Packages
            Adopted (green items))                              Not Adopted, reference only

           .START                          PKG_LowR_CLASSA                    [2.44 5.7] db                                             .START                            PKG_Module
                                            Table 93A–3 parameters                                                                                                            Table 93A–3 parameters
          Parameter                                     Setting                             Units      Information                              Parameter                                     Setting                             Units      Information
  package_tl_gamma0_a1_a2                          [ 0.0005 0.00089 0.0002 ]                                                            package_tl_gamma0_a1_a2                          [ 0.0005 0.00089 0.0002 ]
        package_tl_tau                             0.006141                     ns/mm                                               package_tl_tau                             0.006141                     ns/mm
         package_Z_c                     [87.5 87.5 ; 95 95 ; 100 100; 100 100]          Ohm                                              package_Z_c                     [87.5 87.5 ; 95 95 ; 100 100; 100 100]          Ohm
           R_d                                                     [ 50 50 ]                   Ohm        [TX RX]                                R_d                                                     [ 50 50 ]                   Ohm        [TX RX]
           z_p (TX)                        [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm        [test cases]                                z_p (TX)                       [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]         mm        [test cases]
          z_p (NEXT)                      [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm        [test cases]                               z_p (NEXT)                      [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]         mm        [test cases]
          z_p (FEXT)                      [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm        [test cases]                               z_p (FEXT)                      [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]         mm        [test cases]
           z_p (RX)                        [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm        [test cases]                                z_p (RX)                       [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]         mm        [test cases]
           C_p                                   [0.4e-4 0.4e-4]                        nF          [TX RX]                                C_p                                   [0.4e-4 0.4e-4]                        nF          [TX RX]
            A_v                                      [ 0.4057 0.4143 0.4143 0.4143]               V         Vf=0.400                                 A_v                                      [ 0.4057 0.4057 0.4057 0.4057]               V         Vf=0.400
            A_fe                                     [ 0.4057 0.4143 0.4143 0.4143]               V         Vf=0.399                                   A_fe                                      [ 0.4057 0.4057 0.4057 0.4057]               V         Vf=0.399
           A_ne                                         [ 0.600 0.600 0.600 0.600]                 V         Vf=0.400                                A_ne                                         [ 0.600 0.600 0.600 0.600]                 V         Vf=0.400
           .END                                                                                                               .END

           .START                            PKG_HiR_CLASSB                      [2.8 5.6 6.7 9.4] db                                        .START                                  PKG_Null
                                            Table 93A–3 parameters                                                                                                            Table 93A–3 parameters
          Parameter                                     Setting                             Units      Information                              Parameter                                     Setting                             Units      Information
  package_tl_gamma0_a1_a2                        [ 0.0005 0.00065 0.000293 ]                                                           package_tl_gamma0_a1_a2                      [5e-4 0.001 0.03]
        package_tl_tau                             0.006141                     ns/mm                                               package_tl_tau                             0.006141                     ns/mm
         package_Z_c                      [87.5 87.5 ; 95 95 ; 100 100; 78 78]           Ohm                                              package_Z_c                       [92 92 ; 70 70; 80 80; 100 100]            Ohm
           R_d                                                     [ 50 50 ]                   Ohm        [TX RX]                                R_d                                                     [ 50 50 ]                   Ohm        [TX RX]
           z_p (TX)                   [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm        [test cases]                                z_p (TX)                               [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]        mm        [test cases]
          z_p (NEXT)                  [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm        [test cases]                               z_p (NEXT)                             [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]        mm        [test cases]
          z_p (FEXT)                  [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm        [test cases]                               z_p (FEXT)                             [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]        mm        [test cases]
           z_p (RX)                   [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm        [test cases]                                z_p (RX)                               [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]        mm        [test cases]
           C_p                                   [0.4e-4 0.4e-4]                        nF          [TX RX]                                C_p                                         [0 0 ]                            nF          [TX RX]
            A_v                                      [ 0.4049 0.4114 0.4132 0.4173 ]               V         Vf=0.400                                 A_v                                         0.5                         V         Vf=0.400
            A_fe                                     [ 0.4049 0.4114 0.4132 0.4173 ]               V         Vf=0.399                                   A_fe                                        0.5                         V         Vf=0.400
           A_ne                                         [ 0.600 0.600 0.600 0.600]                 V         Vf=0.400                                A_ne                                      0.61                        V
           .END                                                                                                               .END

                                                             IEEE P802.3dj Task Force, March 2024                                                  12

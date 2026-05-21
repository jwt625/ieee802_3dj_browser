# Partial channel model impacts on COM for CR Channels

## Page 1

Partial Channel Model Impacts
             on COM for CR Channels


                      Sam Kocsis, Amphenol

                                January 2025



                       Related to comments #393 and 466





P802.3dj                                                                                           Jul 2024                                                                         1

## Page 2

Supporters

• TBD





  P802.3dj                                                                          JanJul 20242025                                                                         2

## Page 3

Background

• The partial host channel model parameters for CR compliance (COM), are specified
   in Table 179-16





  P802.3dj                                                                          JanJul 20242025                                                                         3

## Page 4

Background

• Partial host channel is only required* for CR compliance (COM)





                                                             C0 is physically    C1 is physically
                                                                                abutted next to Cp  abutted next to TP1





  P802.3dj                                                                          JanJul 20242025                                                                         4

## Page 5

Motivation

• There are currently (0) models posted to the TF page for CR (TP1-TP4)
• Lim_3dj_01a_2409 was used define the partial host channel model
• The decision was justified, but failed to correctly look at C0 and C1
   – If C0 is a package parameter, it should be compliance parameter setting applied for
     TX, RX, and KR testing
   – C1 is neither a package parameter, nor explicitly a “connector via”
   – If C0 and C1 are to remain only normative for CR (TP1-TP4) tests, the decision should
     take into the impact on TP1-TP4 data





  P802.3dj                                                                          JanJul 20242025                                                                         5

## Page 6

Supporting Data

• COM v4.70 (configuration file below)
• ERL for all > 8.7dB (8.25dB)
   – With no test fixture delay applied (Tfx)
• COM results for both CA-B and CA-C
   – Crosstalk not included





  P802.3dj                                                                          JanJul 20242025                                                                         6

## Page 7

Supporting Data (CA-B)





  Nominal 1.0m measurements @TP1-TP4 across an entire port (octal)


P802.3dj                                                                          JanJul 20242025                                                                         7

## Page 8

Supporting Data (CA-B)





  C0 and C1 parameters changed, all other parameters remain same


P802.3dj                                                                          JanJul 20242025                                                                         8

## Page 9

Supporting Data (CA-B)





             Delta COM is highest for the asymmetric cases


P802.3dj                                                                          JanJul 20242025                                                                         9

## Page 10

Supporting Data (CA-C)





  Nominal 1.5m measurements @TP1-TP4 across an entire port (octal)


P802.3dj                                                                          JanJul 20242025                                                                       10

## Page 11

Supporting Data (CA-C)





       Delta COM is trend is similar for physically longer CA types


P802.3dj                                                                          JanJul 20242025                                                                       11

## Page 12

Supporting Data (Conclusions)


                                          The impact of C0 and C1 is not
                                                         consistent across lanes

                                          Changing C0 and C1 values will likely
                                                 lead to a change for the partial host
                                               channel model parameters, below





             For cases where C0,C1=0, ILD2D is <40dB


P802.3dj                                                                          JanJul 20242025                                                                       12

## Page 13

Summary

• There are no cases where C0 and C1 “help” CR COM results
  – As defined in D1P3
• C0 and C1 are poorly defined in D1P3 and unequally stress CR (versus
  KR) and asymmetric (versus symmetric) test cases
• Further work needs to be done to determine the right allocations
  between package IL (mm), PCB IL (mm) for cases HL, HN, and HH
  – And continue to address more CA types, channel combinations, and settings
• Propose to set C0 and C1 = 0 and let future drafts update other
  parameters as necessary, as written in comment 466





  P802.3dj                                                                          JanJul 20242025                                                                       13

## Page 14

Back-up





P802.3dj                                                                          JanJul 20242025                                                                       14

## Page 15

COM Configuration (v4.70)


                                        Table 93A-1 parameters                                                                          I/O control                                                                 Table 93A–3 parameters                                   SAVE_CONFIG2MAT              0
  Parameter                                   Setting                               Units         Information         DIAGNOSTICS               1                 logical           Parameter               Setting                   Units                Information                                       Receiver testing
     f_b                                     106.25                         GBd                       DISPLAY_WINDOW             0                 logical    package_tl_gamma0_a1_a2 5e-4 0.00065 0.0003]                                                     RX_CALIBRATION               0                        logical
    f_min                                      0.05                           GHz                           CSV_REPORT               1                 logical          package_tl_tau            0.006141             ns/mm                                      Sigma BBN step                5.00E-03               V
    Delta_f                                     0.01                           GHz                              RESULT_DIR        .\results\HNHN_{date}\                    package_Z_c      92 ; 70 70; 80 80; 100         Ohm                                                             ICN parameters
    C_d                    [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]             nF             [TX RX]           SAVE_FIGURES               0                 logical             z_p (TX)          1 1 1; 1 1 1 1 ; 0.5       mm                 [test cases to run]                    f_v                       0.565                  Fb
      L_s                            [0.13 0.15 0.14; 0.13 0.15 0.14 ]                 nH            [TX RX]               Port Order                     [ 1 3 2 4 ]                            z_p (NEXT)         1 1 1; 1 1 1 1 ; 0.5       mm                    [test cases]                           f_f                       0.565                  Fb
    C_b                                  [0.3e-4 0.3e-4 ]                         nF            [TX RX]            RUNTAG               w_Cx                              z_p (FEXT)         1 1 1; 1 1 1 1 ; 0.5       mm                    [test cases]                      f_n                       0.565                  Fb
     R_0                                   50                      Ohm                      COM_CONTRIBUTION            1                 logical             z_p (RX)          1 1 1; 1 1 1 1 ; 0.5       mm                    [test cases]                      f_2                      60.000                GHz
    R_d                                               [ 46.25 46.25 ]                   Ohm           [TX RX]                                                                      C_p               [0.4e-4 0.4e-4]               nF                     [test cases]                      A_ft                      0.450                V
 PKG_NAME             PKG_HiR_CLASS_CRHN PKG_HiR_CLASS_CRHN                           TX RX                        TDR and ERL options                                                     Operational                                                              A_nt                      0.600                V
    A_v                                      0.385                          V                               TDR                   1                 logical        ERL Pass threshold            10                  dB
    A_fe                                     0.385                          V                                   ERL                   1                 logical     COM Pass threshold           3                   db                                           Parameter                   Setting
    A_ne                                     0.481                          V                              ERL_ONLY                 0                ns              DER_0                2.00E-04                                                        board_tl_gamma0_a1_a2       [0 5.95e-4 2.6e-5]       1.4 db/in @ 53.125G
  z_p select                                                  [ 1 ]                                                             TR_TDR                   0.005                                    T_r                  0.00400                   ns                                               board_tl_tau                5.790E-03            ns/mm
       L                                   4                                                   N                    7000               logical           FORCE_TR               1                        logical                                           board_Z_c                    92.5             Ohm
   M                                   32                                                              TDR_Butterworth              1                            PMD_type              C2C                                                                  z_bp (TX)                   70            mm
                                                          filter and Eq                                                              beta_x                  0                        EW                  1                                                                  z_bp (NEXT)                  70            mm
      f_r                                       0.55                                 *fb                                  rho_x                    0.618                           MLSE                 1                        logical                                         z_bp (FEXT)                  70            mm
      c(0)                                  1                                           min           TDR_W_TXPKG               0                 UI               ts_anchor               1                                                                   z_bp (RX)                   70            mm
      c(-1)                                  0                                             [min:step:max]           N_bx                   16                          sample_adjustment             [ -16 16 ]                                                               C_0                   [2.9e-5 2.9e-5]              nF
      c(-2)                                  0                                             [min:step:max]        fixture delay time                   [ 0 0 ]                                 Local Search              2                                                                  C_1                    [1e-5 1e-5]                nF
      c(-3)                                  0                                             [min:step:max]       Tukey_Window              1                                                                                  Filter: Rx FFE                                                        Include PCB                  1                        logical
      c(-4)                                  0                                             [min:step:max]               Z_t                     46.25         Ohm          ffe_pre_tap_len             6                        UI                                                          Seletions (rectangle, gaussian,dual_rayleigh,triangle
      c(1)                                  0                                             [min:step:max]                        Noise, jitter                       UI           ffe_post_tap_len            8                        UI                                  Histogram_Window_Weight         gaussian                selection
    N_b                                  1                                    UI                                 sigma_RJ                   0.01                UI          ffe_pre_tap1_max              0.7                                                                 Qr                        0.02                      UI
  b_max(1)                                    0.85                                              As/dffe1            A_DD                     0.02           V^2/GHz       ffe_post_tap1_max             0.7
b_max(2..N_b)                             0                                             As/dfe2..N_b             eta_0                  1.00E-08           dB            ffe_tapn_max                0.7
  b_min(1)                                0                                               As/dffe1             SNR_TX                    33.5                       FFE_OPT_METHOD        MMSE                                 FV-LMS or MMSE
b_min(2..N_b)                                   -0.15                                S          As/dfe2..N_b           R_LM                    0.95                         num_ui_RXFF_noise          4096
    g_DC                                         [-20:1:0]                          dB        [min:step:max]                                                                                                            Floating Tap Control
      f_z                                      42.50                           GHz                                                                                 N_bg                 2        0 1 2 or 3 groups
     f_p1                                     42.50                           GHz                                                                                        N_bf                 4         taps per group
     f_p2                                    106.25                          GHz                                                                                           N_f                  80        UI span for floating taps
  g_DC_HP                                         [-6:1:0]                                          [min:step:max]                                                             bmaxg                   0.2      max DFE value for floating taps
   f_HP_PZ                                 1.328125                          GHz                                                                                    B_float_RSS_MAX              0.1         rss tail tap limit
 Butterworth                              1                                       logical        include in fr                                                                                  N_tail_start               9          (UI) start of tail taps limit





         P802.3dj                                                                          JanJul 20242025                                                                       15

## Page 16

Background

• https://www.ieee802.org/3/dj/public/24_07/motions_3dj_2407.pdf





  P802.3dj                                                                          JanJul 20242025                                                                       16

## Page 17

Background

• https://www.ieee802.org/3/dj/public/24_07/motions_3dj_2407.pdf





  P802.3dj                                                                          JanJul 20242025                                                                       17

## Page 18

Background

• https://www.ieee802.org/3/dj/comments/D1p1/8023dj_D1p1_comments_final_cla
  use.pdf





                           https://www.ieee802.org/3/dj/public/24_09/lim_3dj_01a_2409.pdf



  P802.3dj                                                                          JanJul 20242025                                                                       18

# A path forward following lack of complete consensus on COM package models

## Page 1

A path forward following lack of complete consensus on COM package models


Liav Ben-Artsi – Marvell Technology





Contributor: Based on former work done by Richard Mellitz and jointly presented in benartsi_3df_01_2211





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Agenda

Recap on package model as presented Nov 2022


What can we agree upon?! - Justifying model construction


Package material loss consensus discussions ongoing, will
 be presented as part of consensus group presentation





      IEEEIEEEP802.3dfP802.3dj200 Gb/s,200400Gb/s,Gb/s, 800400Gb/s,Gb/s,and 1.6800Tb/s EthernetGb/s, andTask Force1.6 Tb/s Ethernet Task Force                                       2

## Page 3

Supporters





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       3

## Page 4

Recap on Assumptions/Former Work

A realistic package loss/mm for 40µ dielectric height + 27µ-45µ-27µ trace
  geometry was given as 0.21dB/mm (we will discuss possible cases of
  lowering loss); Other parts of the package model were optimistic - ~800µ
  core, 7-2-7 stack-up, no impedance manufacturing tolerance, etc.
Routing of Tx, or Rx lanes can easily be 40-45mm long, or even longer in
  congestion cases – Length in this stage to be TBD
3D extraction was matched with a four sections package model for COM
  much better correlation than with 802.3ck model
    • The 4 sections are required to match higher frequency characteristics compared to
     802.3ck. – Resulting COM run consistently better than when concatenating to
     extracted model (~0.2dB – probably some fine details are still left out when using
    matched model) – Slide #12





     IEEEIEEEP802.3dfP802.3dj200 Gb/s,200400Gb/s,Gb/s, 800400Gb/s,Gb/s,and 1.6800Tb/s EthernetGb/s, andTask Force1.6 Tb/s Ethernet Task Force                                       4

## Page 5

802.3dj suggested COM Model - Iteratively
adjust         g0, a1, a2, t

C O M M O D E L :  I E E E 8 0 2 . 3 A N N E X 9 3 A . 1 . 2 . 3

Also tune
    •      Zp, Zc, Cb, Cp

                                               TP0

 Cb                                                    Cp            Zc1, Zp1       Zc2, Zp2        Zc3, Zp3       Zc4, Zp4





              IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       5             Force

## Page 6

COM Model Results

  C O M M O D E L :  I E E E 8 0 2 . 3 A N N E X 9 3 A . 1 . 2 . 3



Die
side                                              TP0
  Cb                                                     Cp             Zc1, Zp1       Zc2, Zp2        Zc3, Zp3       Zc4, Zp4

      30ff   92 W, 12/30/45 mm  70 W, 1.0 mm    80 W, 1.0 mm  100 W, 0.5 mm   50ff

                                         t= 0.00644805          g0         = 0, a1= 0.0008455, a2= 0.000340225,





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       6

## Page 7

Frequency Domain Comparison

                                                                      Example case: 15 mm + 10 dB
(After concatenation, how well does the “model” channel match “HFSS” channel?)

                 ILDD                           RLDD





    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       7

## Page 8

Time domain SBR comparison

                                                                   Example case: 15 mm + 10 dB





                                                 The new model creates a response that is close to
                                                     the HFSS package (delay, pulse shape, pulse height)
                                                                      Better than the ck model





             IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force          8                           8             Force

## Page 9

Graphic View of Results

 I F PA C K A G E H A S A R O L L - O F F – N O T  I N F I T T E D C O M M O D E L





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       9

## Page 10

COM Config Settings

 C 2 M E X A M P L E

          Table 93A–3 parameters
               Parameter                       Setting                    Units
       package_tl_gamma0_a1_a2     [0 0.0008455 0.000340225]
              package_tl_tau                0.00644805             ns/mm
              package_Z_c          [92 92 ; 70 70; 80 80; 100 100]      Ohm


                C_d                              [0.4e-4 0.9e-4 1.1e-4 ;0 0 0 ]
                   L_s                                               [ .12 .15 .14; 0 0 0 ]
                C_b                                                     [ .3e-4 0 ]
               z_p select                                       [1 2 3]
                z_p (TX)                      [12 30 45 ; 1 1 1  ; 1 1 1 ; 0.5 0.5 0.5 ]
              z_p (NEXT)                             [0 0 0; 0 0 0;0 0 0 ;0 0 0 ]
               z_p (FEXT)                 [12 30 45 ; 1 1 1  ; 0.1 0.1 0.1 ; 0.58 0.58 0.58 ]
                z_p (RX)                              [0 0 0; 0 0 0;0 0 0 ;0 0 0 ]
                C_p                                       [0.5e-4 0]


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

Test Cases


                                        zp=15                zp=30                zp=45

C2M_PCB_93ohms_10dB_202208016_v2_thru1.s4p    concat_pkg_15mm_pcb_10dB    concat_pkg_30mm_pcb_10dB    concat_pkg_45mm_pcb_10dB

C2M_PCB_93ohms_26dB_202208016_v2_thru1.s4p    concat_pkg_15mm_pcb_26dB    concat_pkg_30mm_pcb_26dB    concat_pkg_45mm_pcb_26dB


   Channels are from akinwale_3df_elec_01_220921





             IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force         11                          11             Force

## Page 12

COM Results Comparison

                                COM results with the updated fitted
                                                    model (blue) are consistently higher
                                                         than with HFSS S-parameter
                                                            concatenation (green)
                                               The difference is usually 0.2-0.5 dB
                                               The “shortest” combination is an exception
                                          For the high loss channel, the new
                                                    model is closer to the HFSS results
                                                         than the ck model (red)
                                                  For the low loss channel, the ck model had
                                                                         worse COM in 2 cases!
                                       The fitted model is somewhat
                                                              optimistic…?
                                                 but in a more consistent way than the old
                                                                     model



             IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force         12                          12             Force

## Page 13

Conclusions & Recommendations

Providing a package model for COM to account for 200Gbps PAM4
  signaling requires “high amount of” details in higher frequency than
  before
Former .ck package model failed to supply required accuracy
A suggested higher details model showed relatively consistent results
  compared to concatenated 3D extracted model
Recommend adopting new, 4 TL model as the COM model;
  parameters yet to be decided according to consensus group work





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Backup





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Ali Ghiasi’s Suggested BGA Configuration

W W W. I E E E 8 0 2 . O R G / 3 / D F / P U B L I C / 2 2 _ 1 0 / 2 2 _ 0 9 2 7 / G H I A S I _ 3 D F _ 0 1 _ 2 2 0 9 2 7 . P D F





IEEEIEEEP802.3dfP802.3dj200 Gb/s,200400Gb/s,Gb/s, 800400Gb/s,Gb/s,and 1.6800Tb/s EthernetGb/s, andTask Force1.6 Tb/s Ethernet Task Force                                     15

## Page 16

Full Population of 512 Tx Lanes & 512 Rx Lanes

    9 2 X 9 2 B A L L - O U T M AT R I X
   A C C O R D I N G


No overhead was taken for CMOS,
  PCIe, or any addition signals
Routing of Tx, or Rx lanes can
   easily be 40-45mm long,
  or even longer in congestion cases





      IEEEIEEEP802.3dfP802.3dj200 Gb/s,200400Gb/s,Gb/s, 800400Gb/s,Gb/s,and 1.6800Tb/s EthernetGb/s, andTask Force1.6 Tb/s Ethernet Task Force                                     16

## Page 17

Expected Losses of Next Gen Material
ghiasi_3df_01_220927.pdf: “benartsi_3df_01b_2207 uses best ABF conventional
   27-45-27 µm construction and reports trace loss of 0.31 dB/mm @53 GHz (loss
   include transition via/BGA) • Benartsi loss expect to be lower ~0.22 dB/mm after
   accounting for improved surface roughness”





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     17

## Page 18

Expected Losses of Next Gen Material
ghiasi_3df_01_220927.pdf: “benartsi_3df_01b_2207 uses best ABF conventional
   27-45-27 µm construction and reports trace loss of 0.31 dB/mm @53 GHz (loss
   include transition via/BGA) • Benartsi loss expect to be lower ~0.22 dB/mm after
   accounting for improved surface roughness”





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     18

## Page 19

Adjusted Extraction of Loss/mm

40µ dielectric height ; 15µ copper thickness ; 27µ-45µ-27µ trace geometry
The resulting loss/mm ≈ 0.21dB
Conductivity was updated to correlate and account for high temperature
Correlates to the expected and measured loss/mm





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     19

## Page 20

S-parameter Concatenation (HFSS model)

                                                                   Example case: 15 mm + 10 dB





             IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force         20                          20             Force

## Page 21

TDR Verification of the Concatenation

                                                                   Example case: 15 mm + 10 dB
                    Good match on both sides





             IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force         21                          21             Force

## Page 22

COM model parameters
(pkg model added only at Tx/TP0 side)





                                            Table                                               93A-1                                                                   I/O control                                    Table 93A–3 parameters                                                                  Floating Tap Control
                                          parameters
                                          Parameter                 Setting              Units    Information          DIAGNOSTICS          1              logical           Parameter                  Setting                      Units                      N_bg                  3           0 1 2 or 3 groups
                                                  f_b                   106.25           GBd                    DISPLAY_WINDOW        0              logical     package_tl_gamma0_a1_a2               [0 8.455e-4 3.40225e-4]                                         N_bf                  3            taps per group
                                             f_min                    0.02             GHz                       CSV_REPORT           1              logical           package_tl_tau             6.448E-03               ns/mm                         N_f                   80           UIfloatingspan fortaps
                                                  Delta_f                   0.02             GHz                         RESULT_DIR     .\results\200GEL_C2M_host_{date}\    Path            package_Z_c                                                                                                                                                                                                                                                               [92 92; 70 70; 80 80; 100 100 ]         Ohm                     bmaxg                    0.2        maxfloatingDFEtapsvalue for
                                           C_d          [40 90 110; 40 90 110]*1e-6     nF         [TX RX]           SAVE_FIGURES          0              logical          ICNparameters& FOM_ILD                                                                               N_tail_start               24
                                                  L_s          [0.13 0.15 0.14; 0.13 0.15 0.14]   nH        [TX RX]               Port Order              [ 1 3 2 4 ]                                f_v                     0.371                     *Fb                    B_float_RSS_MAX               0.1
                                           C_b                 [30e-6 30e-6]           nF        [TX RX]            RUNTAG        C2M_eval_                                   f_f                     0.371        GHz f_r specified in first column
                                            z_p select                 1                            [test cases to run]    COM_CONTRIBUTION       0              logical                f_n                     0.371                  GHz
                                            z_p (TX)        [15 30 45; 1 10.5]1; 1 1 1; 0.5 0.5  mm       [test cases]             Local Search           2                                  f_2                   58.4375                 GHz
                                           z_p (NEXT)         [0 0 0; 0 0 0; 0 0 0; 0 0 0]    mm       [test cases]            Operational                                                A_ft                    0.600                   V
                                           z_p (FEXT)      [15 30 45; 1 10.5]1; 1 1 1; 0.5 0.5  mm       [test cases]      COM Pass threshold        3           dB                A_nt                    0.600                   V
                                            z_p (RX)           [0 0 0; 0 0 0; 0 0 0; 0 0 0]    mm       [test cases]
                                           C_p                   [50e-6 0]             nF         [TX RX]          ERL Pass threshold         7.3          dB      Histogram_Window_Weight                    Gaussian           gaussian. triangle, rectangle
                                           R_0                   50           Ohm                                                                                 sigma_r                    0.02           sigma in UI fo or gaus.. Wind
                                          R_d                    [50 50]          Ohm        [TX RX]              DER_0            1.00E-04
                                           A_v                    0.413             V                                  T_r             6.00E-03          ns        Table 92–12 parameters
                                               A_fe                    0.413             V                         FORCE_TR            1            5              Parameter                  Setting
                                          A_ne                   0.608             V                         PMD_type          C2C                    board_tl_gamma0_a1_a2 [0 3.8206e-04 9.5909e-05]
                                                      L                     4                                    BREAD_CRUMBS         0              logical            board_tl_tau               0.00579               ns/mm
                          M                    32             Samp/UI                  SAVE_CONFIG2MAT        1              logical            board_Z_c                100               Ohm
                                       samples_for_C2M             100            Samp/UI                     PLOT_CM            0              logical            z_bp (TX)                 407             mm
                                        T_O                   50             mUI                   TDR and ERL options                                   z_bp (NEXT)                407             mm
                                  AC_CM_RMS                0              V        [test cases]             TDR              1              logical           z_bp (FEXT)                407             mm
                                                             filter and Eq                                                                  ERL              1              logical            z_bp (RX)                 407             mm
                                                          f_r                     0.55                *fb                         ERL_ONLY            0              logical              C_0                    0                       nF
                                                         c(0)                       0.5                         min               TR_TDR             0.01            ns                C_1                    0                       nF
                                                           c(-1)                   [-0.34:0.02:0]                   [min:step:max]          N              1200                             Include PCB                 0                            logical
                                                           c(-2)                   [0:0.02:0.14]                    [min:step:max]            beta_x             0
                                                           c(-3)                   [-0.06:0.02:0]                   [min:step:max]             rho_x             0.618
                                                           c(-4)                   [0:0.01:0.03]                    [min:step:max]         fixture delay time         [0 0]          [ port1] port2  different for each test fixture
                                                         c(1)                    [-0.1:0.02:0]                    [min:step:max]       TDR_W_TXPKG          0
                                        N_b                   24                 UI                           N_bx              0             UI
                                          b_max(1)                 1                           As/dffe1          Tukey_Window          1                    updatedC2M    for 802.3df/dj
                                          b_max(2..N_b)                 0.3                        As/dfe2..N_b         Receiver testing
                                            b_min(1)                    0.3                          As/dffe1         RX_CALIBRATION         0              logical
                                           b_min(2..N_b)                 -0.15                       As/dfe2..N_b         Sigma BBN step       5.00E-03        V
                                         g_DC                     [-18:1:-8]            dB     [min:step:max]           Noise, jitter
                                                       f_z                     42.5             GHz                            sigma_RJ             0.01            UI
                                                f_p1                     42.5             GHz                        A_DD              0.02            UI
                                                f_p2                   106.25            GHz                              eta_0            4.00E-09      V^2/GHz
                                       g_DC_HP                   [-3:0.5:0]                     [min:step:max]          SNR_TX             32.5          dB
                                           f_HP_PZ                    0.6             GHz                        R_LM              0.95

             IEEE P802.3df 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force         22                          22             Force

## Page 23

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

# Module ERL: Process to determine ERL_min

## Page 1

Module ERL: Process to determine ERLmin
Relating to comments 66, 101, 191


Richard Mellitz, Samtec



November 2024 IEEE802.3dj Task Force Meeting, Vancouver, BC Canada





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Table of Contents

❑Rx Module Compliance Review
❑COM and ERL Experiment
❑DOE (Design of Experiments) Variables
❑Results and Recommendations





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Rx Module Compliance: Steps

❑Calibrate at TP1a using mated test fixture and frequency dependent
  attenuator (AKA ISI board). (Figure 176E–8a)
    • COM simulation at 3dB is used as a proxy until Rx compliance module data is
     better defined.
❑Verify ERL of the Module is greater then ERLmin
❑Remove the host Compliance board and plug in the module. (Figure
  176E–8a)
❑Verify the Module PMA has measured block error ratio better than
  1.45e-11
    • In simulations this equates to 3 dB of COM at the specified DER0




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Rx Module Compliance Experiment

T O D E T E R M I N E C O M A N D E R L



                                                HCB
     Pattern                        MCB                                        Use ISI board that has ~3 dB COM, adjust SNDR to tune                          ISI board       MTF
    generator

                               sekel_3dj_02_2407                                                                         Module
                                                                                                                        fails                                                 NO

     Pattern                                                                 Pass
                           ISI Board    MCB      Module plugged in
    generator                                            COM?

                                  Determine                       YES
                                                                         Module
                                     ERL
                                                                                                                        fails

                                                                            Pass
                       MCB     Module plugged in
                                                                      ERL?

                                                                        Module OK

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

Experiment: Compare COM to ERL for a
Distribution of Modules
 O N E C O M S C R I P T R U N F O R E R L A N D O N E F O R E R L
❑Adjust physical module parameters to yield a COM distribution
  centered on 3 dB
❑“Impactful” COM parameters are chosen for DOE

                                                    COM           Pattern
                                        ISI Board    MCB      Module (plugged in)
          generator


                               ERL
                              MCB      Module (plugged in)


        Module
                                   COM die model w Rd
                          Cp
            Pad                                        Package Zc Zp
                 Module board Zc Zp

 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

DOE parameters that cause noticeable
reflections

❑Other parameters were considered but these were the most
  impactful on COM
❑Impactful variables sensitized for reflection are required for a good
  experiment fit

                DOE parameter     Min            Max

                  Module Zp (mm)     10                20

                  Module Zc (Ohms)   70                130

                    package Zp (mm)    2                 10

                    package Zc (Ohms)   70                130

                  Cp (fF)             20                100

                  Rd (Ohms)          40                50

                  Nbx (UI)            0                 28

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

A large range yields a better fit prediction
even though it may not be actual





          A large range is like using a tablecloth
          to determine the contour and outline of a table
                rather than a using a single napkin.
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

Find ERLmin

❑Determine what value of ERL corresponds to COM = 3 dB plus experiment uncertainty
❑Set Nbx = 0 for ERL computation
     • RxFFE seems to be more effective at reducing far reflections DFE.
❑Recommend setting ERLmin to 7.3 dB for a C2M module





                                 R2 0.98           R2 0.96
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

Recommendations

❑Set Nbx = 0 for ERL computations
    • Apply to comment 192 and 101
❑Recommend setting ERLmin to 7.3 dB for a C2M module in 120G.3.2
  and in 120G.3.4
    • Update respective value in comment 66
❑ Base ERL determinations on compliance testing





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 11

COM spreadsheet – Main Body

                              Green cells were altered in experiment



                                   Table 93A-1 parameters                                                                    I/O control                                                          Operational                               SAVE_CONFIG2MAT                   0
  Parameter                                  Setting                          Units        Information         DIAGNOSTICS               1                logical           ERL Pass threshold      10                 dB                                                       Receiver testing
      f_b                                  106.25                     GBd                      DISPLAY_WINDOW             1                logical       COM Pass threshold      3                  db                        RX_CALIBRATION                    0                            logical
    f_min                                   0.05                       GHz                          CSV_REPORT               0                logical               DER_0         2.00E-05                                             Sigma BBN step                    5.00E-03                 V
    Delta_f                                  0.01                       GHz                           RESULT_DIR        .\results\C2M_{date}\                             T_r           0.00400                  ns                                                 ICN parameters
     R_0                                 50                   Ohm          [TX RX]           SAVE_FIGURES              0                logical             FORCE_TR          1                      logical                                  f_v                           0.278                     Fb
 PKG_NAME                PKG_TST_EQUIP  PKG_Module                          TX RX                Port Order                     [ 2 4 1 3 ]          input fi             PMD_type       C2M                                                                 f_f                           0.278                     Fb
  z_p select                                                [ 1 ]                                                RUNTAG             C2M_                           samples_for_C2M      100                                                       f_n                           0.278                     Fb
       L                                  4                                               COM_CONTRIBUTION           0                logical               T_O            50                                                        f_2                          60.000                  GHz
   M                                 32                                                             TDR and ERL options                       EW            1                                                          A_ft                          0.450                   V
                                                        filter and Eq                                                  TDR                   1                logical               MLSE            0                      logical                            A_nt                          0.450                   V
      f_r                                   0.565                           *fb                                ERL                   1                logical                ts_anchor          1
      c(0)                                    0.54                                      min             ERL_ONLY                0                logical           sample_adjustment     [ -12 12]                                              Parameter                         Setting
      c(-1)                                0                                         [min:step:max]          TR_TDR                 1                ns                 Local Search         0                                          board_tl_gamma0_a1_a2       [0 2.7784e-04  4.7955e-05]    1.0 db/in @ 53.125G
      c(-2)                                0                                         [min:step:max]          N                   1600              UI                                                    Filter: Rx FFE                                          board_tl_tau                    5.790E-03               ns/mm
      c(-3)                                0                                         [min:step:max]       TDR_Butterworth             1                                  ffe_pre_tap_len       5                    UI                             board_Z_c                      100                Ohm
      c(-4)                                0                                         [min:step:max]            beta_x                  1                                 ffe_post_tap_len      14                    UI                             z_bp (TX)                       0              mm
      c(1)                                 0                                         [min:step:max]             rho_x                  1                              ffe_pre_tap1_max       0.7              interpreted as +/-                      z_bp (NEXT)                      0              mm
    N_b                                 1                             UI                        TDR_W_TXPKG              0               UI             ffe_post_tap1_max      0.7              interpreted as +/-                      z_bp (FEXT)                      0              mm
  b_max(1)                                 0.85                                          As/dffe1              N_bx                  0               UI               ffe_tapn_max         0.7              interpreted as +/-                       z_bp (RX)                       0              mm
b_max(2..N_b)                            0                                        As/dfe2..N_b          fixture delay time                [ 0 1.7e-9]            S            FFE_OPT_METHOD   MMSE                                              C_0                                       [ 0 0 ]                     nF
   b_min(1)                               0                                            As/dffe1          Tukey_Window              1                             num_ui_RXFF_noise    1024                                               C_1                           [0 0.2e-4]                    nF
b_min(2..N_b)                                -0.15                           UI       NA if Nb=1                               Noise, jitter                                                           Floating Tap Control                                      Include PCB                      1                           logical
    g_DC                                      [-20:1:0]                      dB            [-20:1:0]              sigma_RJ                  0.01              UI                 N_bg            2    0 1 2 or 3 groups                                           Seletions (rectangle, gaussian,dual_rayleigh,triangle
      f_z                                   42.50                      GHz                           A_DD                   0.02              UI                  N_bf            4     taps per group                         Histogram_Window_Weight               gaussian                    selection
     f_p1                                  42.50                      GHz                                 eta_0                 1.00E-08        V^2/GHz                N_f            50    UI span for floating taps                           Qr                            0.02                       UI
     f_p2                                 106.25                      GHz                            SNR_TX                 33             dB                bmaxg           0.05   max DFE value for floating taps
  g_DC_HP                                      [-6:1:0]                                      [min:step:max]          R_LM                   0.95                            B_float_RSS_MAX       1      rss tail tap limit
   f_HP_PZ                              1.328125                     GHz                                                                                                          N_tail_start         15     (UI) start of tail taps limit
                                                                                                                     Host chip to Module (AUI)





      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

COM spreadsheet – Package section





                                                                         .START                         PKG_TST_EQUIP                 only Tx used
                                                                      Parameter                                  Setting                          Units        Information
                                                                  C_d                  [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]         nF           [TX RX]
                                                                               L_s                         [0.13 0.15 0.14; 0.13 0.15 0.14 ]            nH           [TX RX]
                                                                  C_b                                [0.3e-4 0.3e-4 ]                     nF           [TX RX]
                                                            package_tl_gamma0_a1_a2                     [ 0.0005 0.00065 0.000293 ]
                                                                         package_tl_tau                           0.006141                   ns/mm
                                                                      package_Z_c                   [87.5 87.5 ; 95 95 ; 100 100; 78 78]         Ohm                                                                  Green cells were
                                                                  R_d                                             [ 46.25 46.25 ]               Ohm          [TX RX]
                                                                        z_p (TX)                            [ 0 0 0 0 ; 0 0 0 0; 0 0 0 0  ; 0 0 0 0   ]       mm           [test cases]                                                                       z_p (NEXT)                          [ 0 0 0 0 ; 0 0 0 0; 0 0 0 0  ; 0 0 0 0   ]       mm           [test cases]         altered in experiment
                                                                       z_p (FEXT)                          [ 0 0 0 0 ; 0 0 0 0; 0 0 0 0  ; 0 0 0 0   ]       mm           [test cases]
                                                                        z_p (RX)                            [ 0 0 0 0 ; 0 0 0 0; 0 0 0 0  ; 0 0 0 0   ]       mm           [test cases]
                                                                  C_p                                                   [ 0 0 ]                          nF            [TX RX]
                                                                     A_v                                   0.413                      V           Vf=0.400
                                                                         A_fe                                  0.413                      V           Vf=0.399
                                                                   A_ne                                   0.45                       V           Vf=0.400
                                                                   .END


                                                                         .START                          PKG_Module                  only Rx used
                                                                      Parameter                                  Setting                          Units        Information
                                                                  C_d                  [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]         nF            [TX RX]
                                                                               L_s                         [0.13 0.15 0.14; 0.13 0.15 0.14 ]            nH           [TX RX]
                                                                  C_b                                [0.3e-4 0.3e-4 ]                     nF           [TX RX]
                                                                      Parameter                                  Setting                          Units        Information
                                                            package_tl_gamma0_a1_a2                      [ 0.0005 0.00089 0.0002 ]
                                                                         package_tl_tau                           0.006141                   ns/mm
                                                                      package_Z_c                  [87.5 87.5 ; 95 95 ; 100 100; 100 100]        Ohm
                                                                  C_b                                [0.3e-4 0.6e-4 ]                     nF           [TX RX]
                                                                  R_d                                                  [ 50 50 ]                 Ohm          [TX RX]
                                                                        z_p (TX)                            [ 0 0 0 0 ; 0 0 0 0; 0 0 0 0  ; 0 0 0 0   ]       mm           [test cases]
                                                                       z_p (NEXT)                          [ 0 0 0 0 ; 0 0 0 0; 0 0 0 0  ; 0 0 0 0   ]       mm           [test cases]
                                                                       z_p (FEXT)                          [ 0 0 0 0 ; 0 0 0 0; 0 0 0 0  ; 0 0 0 0   ]       mm           [test cases]
                                                                        z_p (RX)                            [ 0 0 0 0 ; 0 0 0 0; 0 0 0 0  ; 0 0 0 0   ]       mm           [test cases]
                                                                  C_p                                                   [ 0 0 ]                          nF            [TX RX]
                                                                     A_v                                   0.413                      V           Vf=0.400
                                                                         A_fe                                  0.413                      V           Vf=0.399
                                                                   A_ne                                   0.45                       V           Vf=0.400
                                                                   .END


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

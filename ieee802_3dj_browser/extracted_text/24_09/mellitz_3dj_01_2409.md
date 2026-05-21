# Low Loss C2M Hosts Models with Cabling between the Front Panel Connector and an ASIC Package

## Page 1

Low Loss C2M Hosts Models with Cabling between the Front Panel
Connector and an ASIC Package
Data for Comments: 189, 193, 194, 195 196, 412, 418, 522, 566

Richard Mellitz, Brandon Gore, Steve Krooswyk, John Abbott
Samtec


September 2024, Hamburg, Germany





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Supporters

❑Howard Heck, Intel
❑Mike Dudek, Marvel





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Table of contents

❑Front panel connector cabled to package modeling description
❑Front panel connector cabled to package modeling topology
❑COM Usage Example
     • HCB Emulation
     • Module E/O and package (electrical)
     • ASIC models
❑S-parameter report
❑File list
❑COM report
❑Summary
❑Backup (COM Configuration Sheets)



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Front Panel Connector Cabled to Package

M o d e l D e s c r i p t i o n

❑The models provided are channel topologies not previously considered and
  which broaden market potential
     • Background data for the resolution of comments (189, 193, 194, 195, 196, 412, 418, 522,
      566)
❑Channel models are between TP0 and the end of the connector pad on the
  module
     • Most of the channel is twin ax cable
     • Models with cabling lengths of 50 mm, 150 mm, 250 mm, and 500 mm are provided
     • Cable models have worse than expected skew
     • The 33 AWG twin ax cable differential impedance targets 92.5 
❑Not in the provided channel models
     • Package and die models
     • Module routing (HCB)
❑The usage model is intended to be flexible
     • A COM example is shown


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

Front Panel Connector Cabled to Package

To p o l o g y a n d L o c a t i o n o f s - p a r a m e t e r M o d e l s


                         Cable to
                        package                               OSFP                                50 mm to 500 mm
                        connector                                  Connecter
      ASIC                                                                            e/o
                    package            Max skew twin ax
                                                                                         Module
                                 33 AWG 92.5 

                                             Host
                                                                                                             ~TP1a     TP5d

                              s-parameters*    COM   COM                                                                              OFSP  COM    COM  COM
       die +  package                                                                                  Pad    trace     package + die
                            Host PCB
     model   model                                          model    model  model
                          Assembly**
                                      ❑  *Provided S-parameter channel models are between TP0 and
                                         1.1 dB to 7.7 dB                                                                    the end of the pad on the module
             TP0d           @ 53.125GHz
                                                                                                       •  HCB is not included but may be applied with the COM script                             TP0
                                      ❑  **In this example, “Host PCB Assembly” has no PCB routing
                                                                                                       •  Akin to references to routing on a PCB trace route
                                                                                                       •  Host interconnect loss of the model is 1.1 dB to 7.7 dB

                                      ❑  ~Tp1a is not really tp1a. Explanation on next slide

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

COM Example

❑The COM results are for one usage example and illustrates flexibility
❑The s-parameters end is at the OSFP pad.
      •  There are many options for usage in COM which were not available with Tp0 to TP1a models.
❑A note on ~TP1a in this example
      •  In practice an HCB includes an instrumented connector at TP1a
      • As in many other presentations, the COM example just adds HCB loss of a PCB trace to end of the OSFP pad
         calling this ~TP1a.
      • The OSFP pad to TP1a represent module and package.
      • The high end of the HCB loss in sekel_3dj_elec_01_240620 of 3.8 dB was used in the example.
      • Other channel models use 3.4 dB HCB loss (lim_3dj_01_2309, akinwale_3dj_01_2307,
       rabinovich_3dj_01_230116, sekel_3dj_elec_01_240620)
      • Adding a COM module package at ~TP1a completes the die-to-die channel
❑Improvements to this simple method are welcome and contributions could
      •  Include their own PCB or module routing instead
      •  Include their own HCB
      •  Refine the Rx added PCB trace models and C0/C1
      •  Refine the module package die model
      • Reduce the added module PCB trace loss to complement the module package loss


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

COM Usage Example: HCB Emulation

   M o d u l e R o u t i n g E m u l a t i o n


                         Cable to package
                           connector     50 mm to 500 mm        OSFP
                                                                     Connecter
        ASIC                                                                              e/o
                      package            Max skew twin ax
                                   33 AWG 92.5                                Module

                                                Host                                                            ~TP1a
                                                                          3.8 dB
                                    s-parameters     COM   COM                                                       OFSP  COM    COM  COM
         die +  package                                                        Pad    trace     package + die
      model   model                                          model    model  model

                                                                  Parameter               Setting
                                                            board_tl_gamma0_a1                    1.1 dB/in @
                                                                                                   [0 2.61e-4 5.75e-5]
                                                                    _a2                         53.125GThe configuration file                                                                        board_tl_tau           5.790E-03         ns/mm
                                                                    board_Z_c             100           Ohmchange here is to set
                                                                   z_bp (TX)               0          mm
Include_PCB to 1                                        z_bp (NEXT)             87         mm
and add 3.8 dB of PCB                                 z_bp (FEXT)              0          mm                                                                   z_bp (RX)              87       mm (3.8 dB)
trace                                                          C_0                    [0 0]               nF
                                                                  C_1                    [0 0]               nF
                                                                          Include PCB              1                   logical
    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

COM Usage Example: E/O and Module Package

 C O M m o d u l e p a c k a g e a n d d i e m o d e l


                    Cable to package
                       connector     50 mm to 500 mm        OSFP
                                                                 Connecter
     ASIC                                                                          e/o
                 package            Max skew twin ax
                               33 AWG 92.5                                Module

                                           Host                                                            ~TP1a      TP5d

  COM   COM               s-parameters               COM    COM    COM
     die +  package                                                    trace    package  +  die
  model   model                                          model    model    model

                                                                                                        .START                           PKG_Module ❑  The example uses a module model used in
     mellitz_3dj_COM_01a_240625.xlsx.                             package_tl_gamma0_a1_a2Parameter                                    [ 0.0005 0.00089Setting 0.0002 ]                  Units
                                                                                                          package_tl_tau                            0.006141                  ns/mm
 ❑  The number Zp selections need to be the same for               package_Z_c                   [87.5 87.5 ; 95 95 ; 100 100; 100 100]        Ohm
       all package models                                                                 z_pR_d(TX)               [8 8 8 8 8 8  ; 0 0 0 0 0[ 050; 500 0] 0 0 0 0  ; 0 0 0 0 0 0  ]    Ohmmm
                                                                                                     z_p (NEXT)             [8 8 8 8 8 8  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ]   mm
 ❑   There are 6 Zp cases selectors here.                                      z_p (FEXT)              [8 8 8 8 8 8  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ]   mm
         •  There we 4 case in                                                               z_pC_p(RX)               [8 8 8 8 8 8  ; 0 0 0[0.4e-40 0 0  ; 0.4e-4]0 0 0 0 0 0  ; 0 0 0 0 0 0  ]   mmnF
          mellitz_3dj_COM_01a_240625.xlsx                                       A_v                                    0.413                      V
                                                                                                         A_fe                                   0.413                      V
                                                                                              A_ne                                     0.45                       V
                                                                                                        .START                           PKG_Module

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

COM Usage Example: ASIC model

 C O M A S I C p a c k a g e a n d d i e m o d e l


                    Cable to package
                       connector     50 mm to 500 mm        OSFP
                                                                 Connecter
     ASIC                                                                          e/o
                 package            Max skew twin ax
                               33 AWG 92.5                                Module

                                           Host

                                s-parameters
  COM   COM                                COM    COM   COM
                           TP0
     die  + package                       New package name based on package B       trace     package +   die
  model   model             in mellitz_3dj_COM_01a_240625.xlsx       model    model   model
                                      .START                             PKG_HiR_CLASSB_top
         TP0d                Parameter                                        Setting                                Units      Information
                           package_tl_gamma0_a1_a2                             [ 0.0005 0.00065 0.000293 ]                                                                                               •  This example uses [8 24 30 45
                                    package_tl_tau                                0.006141                      ns/mm
                                   package_Z_c                         [87.5 87.5 ; 95 95 ; 100 100; 78 78]            Ohm            85 130] mm package lengths to
                                   R_d                                                      [ 46.25 46.25 ]                   Ohm         [TX RX]
                                     z_p (TX)                       [ 8 24 30 45 85 130; 0 0 0 0 0 0 ; 0 0 0 0 0 0; 0 0 0 0 0 0 ]     mm        [test cases]      create large ranges of ILdd
                                    z_p (NEXT)                     [ 7 23 29 45 84 129; 0 0 0 0 0 0; 0 0 0 0 0 0; 0 0 0 0 0 0 ]     mm        [test cases]
                                    z_p (FEXT)                      [ 8 24 30 45 85 130; 0 0 0 0 0 0 ; 0 0 0 0 0 0; 0 0 0 0 0 0 ]     mm        [test cases]
                                     z_p (RX)                       [ 7 23 29 45 84 129; 0 0 0 0 0 0; 0 0 0 0 0 0; 0 0 0 0 0 0 ]     mm        [test cases]      PKG_NAME     PKG_HiR_CLASSB_top PKG_Module
                                   C_p                                        [0.1e-4 0.1e-4]                          nF          [TX RX]                                                                                                                       z_p select                          [ 1 2 3 4 5 6]
                                    A_v                                        0.413                          V         Vf=0.400
                                       A_fe                                        0.413                          V         Vf=0.399
                                   A_ne                                         0.45                           V         Vf=0.400
                                    .END

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

S-parameters

❑Are betweenTP0 to OSFP pad
❑[ 1 3 ] are Tx ports
❑[ 2 4 ] are Rx ports (victim port)
❑50 mm, 150 mm, 250 mm, and 500 mm cables
❑Files
    • 1 Through, 5 FEXT, 6 NEXT





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

File list



Through                                                     FEXT                                                   NEXT
host_pkg_top_150mm_max_skew_cable_module_pin_pad_thru.s4p  host_pkg_top_150mm_max_skew_cable_module_pin_pad_fext1.s4p  host_pkg_top_150mm_max_skew_cable_module_pin_pad_next1.s4p
                                                            host_pkg_top_150mm_max_skew_cable_module_pin_pad_fext2.s4p  host_pkg_top_150mm_max_skew_cable_module_pin_pad_next2.s4p
                                                            host_pkg_top_150mm_max_skew_cable_module_pin_pad_fext3.s4p  host_pkg_top_150mm_max_skew_cable_module_pin_pad_next3.s4p
                                                            host_pkg_top_150mm_max_skew_cable_module_pin_pad_fext4.s4p  host_pkg_top_150mm_max_skew_cable_module_pin_pad_next4.s4p
                                                            host_pkg_top_150mm_max_skew_cable_module_pin_pad_fext5.s4p  host_pkg_top_150mm_max_skew_cable_module_pin_pad_next5.s4p
                                                                                                                       host_pkg_top_150mm_max_skew_cable_module_pin_pad_next6.s4p
host_pkg_top_250mm_max_skew_cable_module_pin_pad_thru.s4p  host_pkg_top_250mm_max_skew_cable_module_pin_pad_fext1.s4p  host_pkg_top_250mm_max_skew_cable_module_pin_pad_next1.s4p
                                                            host_pkg_top_250mm_max_skew_cable_module_pin_pad_fext2.s4p  host_pkg_top_250mm_max_skew_cable_module_pin_pad_next2.s4p
                                                            host_pkg_top_250mm_max_skew_cable_module_pin_pad_fext3.s4p  host_pkg_top_250mm_max_skew_cable_module_pin_pad_next3.s4p
                                                            host_pkg_top_250mm_max_skew_cable_module_pin_pad_fext4.s4p  host_pkg_top_250mm_max_skew_cable_module_pin_pad_next4.s4p
                                                            host_pkg_top_250mm_max_skew_cable_module_pin_pad_fext5.s4p  host_pkg_top_250mm_max_skew_cable_module_pin_pad_next5.s4p
                                                                                                                       host_pkg_top_250mm_max_skew_cable_module_pin_pad_next6.s4p
host_pkg_top_500mm_max_skew_cable_module_pin_pad_thru.s4p  host_pkg_top_500mm_max_skew_cable_module_pin_pad_fext1.s4p  host_pkg_top_500mm_max_skew_cable_module_pin_pad_next1.s4p
                                                            host_pkg_top_500mm_max_skew_cable_module_pin_pad_fext2.s4p  host_pkg_top_500mm_max_skew_cable_module_pin_pad_next2.s4p
                                                            host_pkg_top_500mm_max_skew_cable_module_pin_pad_fext3.s4p  host_pkg_top_500mm_max_skew_cable_module_pin_pad_next3.s4p
                                                            host_pkg_top_500mm_max_skew_cable_module_pin_pad_fext4.s4p  host_pkg_top_500mm_max_skew_cable_module_pin_pad_next4.s4p
                                                            host_pkg_top_500mm_max_skew_cable_module_pin_pad_fext5.s4p  host_pkg_top_500mm_max_skew_cable_module_pin_pad_next5.s4p
                                                                                                                       host_pkg_top_500mm_max_skew_cable_module_pin_pad_next6.s4p
host_pkg_top_50mm_max_skew_cable_module_pin_pad_thru.s4p    host_pkg_top_50mm_max_skew_cable_module_pin_pad_fext1.s4p   host_pkg_top_50mm_max_skew_cable_module_pin_pad_next1.s4p
                                                            host_pkg_top_50mm_max_skew_cable_module_pin_pad_fext2.s4p   host_pkg_top_50mm_max_skew_cable_module_pin_pad_next2.s4p
                                                            host_pkg_top_50mm_max_skew_cable_module_pin_pad_fext3.s4p   host_pkg_top_50mm_max_skew_cable_module_pin_pad_next3.s4p
                                                            host_pkg_top_50mm_max_skew_cable_module_pin_pad_fext4.s4p   host_pkg_top_50mm_max_skew_cable_module_pin_pad_next4.s4p
                                                            host_pkg_top_50mm_max_skew_cable_module_pin_pad_fext5.s4p   host_pkg_top_50mm_max_skew_cable_module_pin_pad_next5.s4p
                                                                                                                       host_pkg_top_50mm_max_skew_cable_module_pin_pad_next6.s4p




    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

Channel IL,RL, PST, and ICR plots





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

Channel plots to 100 GHz





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

NEXT and FEXT to 60 GHz and 100 GHz





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

COM Example Results are Promising

                              ❑Magenta diamond markers
                                         represent package lengths of
                                   45 mm or less.
                      ❑COM results here suggest
                                        cabled hosts can perform well.
                      ❑COM script is 4.7beta1




COM configuration starting reference is
https://www.ieee802.org/3/dj/public/adhoc/COM/24_0625/mellitz_3dj_COM_01a_240625.xlsx
Modified configuration is in back up slides and previously annotated


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     15

## Page 16

Thoughts in Summary

❑Short low loss channels are not always poor performers
❑Host ILDD can go down to 1.1 dB
❑Passing channel loss ranges are tempered by topology, components, and
  manufacturing choices
❑Channel models provide new flexibility using COM analysis
❑Consider words used before ‘up to at least’ to widen the market potential
     • Resolve comment 195 and 522 by defining two ranges acknowledging a wider market
       potential. One for hosts based on PCB routing and another for advanced (or other) routing
❑Previously, larger packages were not considered but may be possible
❑The following contributions would be considered useful to be used in future
  work which align to the models provided in this presentation
     • DAC cable models between connector pads
     • Module models starting at the connector pad


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     16

## Page 17

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 18

Backup Reference





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     18

## Page 19

COM Configuration Section 1





Parameter Keyword                                 Parameters Values                                                        I/O control                                Parameter                     Setting                    Units          nformatio   SAVE_CONFIG2MAT                0
    Parameter                                    Setting                                Units   nformation     DIAGNOSTICS                1                logical                                   Operational                                                                         Receiver testing
       f_b                                    106.25                         GBd              DISPLAY_WINDOW              1                logical       ERL Pass threshold               7                    dB                      RX_CALIBRATION                 0                          logical
      f_min                                     0.05                            GHz                 CSV_REPORT                0                logical     COM Pass threshold               3                    db                         Sigma BBN step                 5.00E-03                V
      Delta_f                                     0.01                            GHz                   RESULT_DIR          .\results\C2M_{date}\                    DER_0                   2.00E-05                                                                  ICN parameters
      C_d                    [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]              nF       [TX RX]      SAVE_FIGURES               0                logical               T_r                    0.00400                    ns                                 f_v                        0.278                    Fb
        L_s                           [0.13 0.15 0.14; 0.13 0.15 0.14 ]                 nH       [TX RX]          Port Order                       [ 1 3 2 4 ]           input fi          FORCE_TR                   1                          logical           required              f_f                        0.278                    Fb
      C_b                                   [0.3e-4 0.3e-4 ]                           nF       [TX RX]        RUNTAG              C2M_                         PMD_type                 C2C                                                       f_n                       0.278                    Fb
      R_0                                   50                       Ohm      [TX RX]   COM_CONTRIBUTION            1                logical        samples_for_C2M               100                                                        f_2                      60.000                 GHz
   PKG_NAME                 PKG_HiR_CLASSB_top PKG_Module                         TX RX                                                                  A_nt                     0.450                 V                                 A_ft                       0.450                 V
                             TDR and ERL options                                                     50
      TDR                                   1                                        logical                      1                                                   Parameter                   Setting
       ERL                                   1                                        logical                      0                         logical                             ts_anchor                   1
    z_p select                                              [ 1 2 3 4 5 6]                                               ERL_ONLY                 0                logical       sample_adjustment                    [ -12 12]                                       board_tl_gamma0_a1_a2        [0 2.61e-4 5.75e-5]        1.1 db/in @ 53.125G
         L                                    4                                                   TR_TDR                  0.005              ns             Local Search                  0                                                                if set to 2       board_tl_tau                 5.790E-03              ns/mm
    M                                   32                                            N                    1600              UI                                                        Filter: Rx FFE                                            board_Z_c                   100               Ohm
                                                              filter and Eq                                                TDR_Butterworth              1                             ffe_pre_tap_len                5                       UI                           z_bp (TX)                    0             mm
         f_r                                     0.565                                 *fb                       beta_x                   0                             ffe_post_tap_len                14                      UI                          z_bp (NEXT)                   87             mm
         c(0)                                      0.54                                       min             rho_x                   0.618                        ffe_pre_tap1_max                 0.7                 interpreted as +/-    COM to        z_bp (FEXT)                   0             mm
         c(-1)                                   0                                 [-0.34:0.02:0min:step:ma    TDR_W_TXPKG               1               UI         ffe_post_tap1_max                 0.7                 interpreted as +/-    COM to         z_bp (RX)                    87           mm (3.8 dB)
         c(-2)                                   0                                 [0:.02:0.14]min:step:ma         N_bx                   0               UI           ffe_tapn_max                   0.7                 interpreted as +/-    COM to           C_0                          [0 0]                     nF
         c(-3)                                   0                                0    min:step:ma     fixture delay time                     [ 0 0 ]              S        FFE_OPT_METHOD          MMSE                           FV-LMS or M          C_1                          [0 0]                     nF
         c(-4)                                   0                                0    min:step:ma     Tukey_Window               1                         num_ui_RXFF_noise              1024                                                    Include PCB                   1                         logical
         c(1)                                   0                                  [-0.2:0.02:0]min:step:ma                         Noise, jitter                                                               Floating Tap Control                                                    Seletions (rectangle, gaussian,dual_rayleigh,triangle
      N_b                                   1                                   UI                       sigma_RJ                   0.01              UI             N_bg                     2           0 1 2 or 3 groups                 Histogram_Window_Weight            gaussian                   selection
    b_max(1)                                    0.85                                           As/dffe1         A_DD                    0.02              UI               N_bf                     4            taps per group                             Qr                         0.02                      UI
  b_max(2..N_b)                              0                                         As/dfe2..N_b        eta_0                  1.00E-08        V^2/GHz            N_f                     50           UI span for floating taps
     b_min(1)                                 0                                             As/dffe1        SNR_TX                   33.5            dB             bmaxg                       0.2        max DFE value for floating taps
  b_min(2..N_b)                                   -0.15                                 UI    NA if Nb=1        R_LM                    0.95                        B_float_RSS_MAX                1              rss tail tap limit
      g_DC                                         [-20:1:0]                           dB    min:step:max]                                                                          N_tail_start                  15             (UI) start of tail taps limit
        f_z                                     42.50                           GHz
       f_p1                                    42.50                           GHz                              Host chip to Module (AUI)
       f_p2                                   106.25                           GHz
    g_DC_HP                                        [-6:1:0]                                       [min:step:max]
     f_HP_PZ                                1.328125                          GHz
   Butterworth                               1                                        logical   include in fr





        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     19

## Page 20

COM Configuration Section 2



                                                     .START                          PKG_HiR_CLASSB_top
                                                   Parameter                                    Setting                                Units   Information
                                           ackage_tl_gamma0_a1_a                          [ 0.0005 0.00065 0.000293 ]
                                                    package_tl_tau                             0.006141                       ns/mm
                                                   package_Z_c                     [87.5 87.5 ; 95 95 ; 100 100; 78 78]             Ohm
                                                 R_d                                                 [ 46.25 46.25 ]                   Ohm      [TX RX]
                                                     z_p (TX)                  [ 8 24 30 45 85 130; 0 0 0 0 0 0 ; 0 0 0 0 0 0; 0 0 0 0 0 0 ]      mm     [test cases]
                                                    z_p (NEXT)                 [ 7 23 29 45 84 129; 0 0 0 0 0 0; 0 0 0 0 0 0; 0 0 0 0 0 0 ]      mm     [test cases]
                                                    z_p (FEXT)                 [ 8 24 30 45 85 130; 0 0 0 0 0 0 ; 0 0 0 0 0 0; 0 0 0 0 0 0 ]      mm     [test cases]
                                                     z_p (RX)                  [ 7 23 29 45 84 129; 0 0 0 0 0 0; 0 0 0 0 0 0; 0 0 0 0 0 0 ]      mm     [test cases]
                                                 C_p                                   [0.1e-4 0.1e-4]                           nF       [TX RX]
                                                   A_v                                     0.413                           V      Vf=0.400
                                                      A_fe                                     0.413                           V      Vf=0.399
                                                  A_ne                                      0.45                           V      Vf=0.400
                                                  .END


                                                     .START                            PKG_Module
                                                   Parameter                                    Setting                                Units   Information
                                           ackage_tl_gamma0_a1_a                           [ 0.0005 0.00089 0.0002 ]
                                                    package_tl_tau                             0.006141                       ns/mm
                                                   package_Z_c                    [87.5 87.5 ; 95 95 ; 100 100; 100 100]            Ohm
                                                 R_d                                                     [ 50 50 ]                     Ohm      [TX RX]
                                                     z_p (TX)               [8 8 8 8 8 8  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ]       mm     [test cases]
                                                    z_p (NEXT)              [8 8 8 8 8 8  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ]       mm     [test cases]
                                                    z_p (FEXT)              [8 8 8 8 8 8  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ]       mm     [test cases]
                                                     z_p (RX)               [8 8 8 8 8 8  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ; 0 0 0 0 0 0  ]       mm     [test cases]
                                                 C_p                                   [0.4e-4 0.4e-4]                           nF       [TX RX]
                                                   A_v                                     0.413                           V      Vf=0.400
                                                      A_fe                                     0.413                           V      Vf=0.399
                                                  A_ne                                      0.45                           V      Vf=0.400
                                                     .START                            PKG_Module

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     20

## Page 21

Starting Configuation Sheet. Page 1

    m e l l i t z _ 3 d j _ C O M _ 0 1 a _ 2 4 0 6 2 5 . x l s x





                                     Table 93A-1 parameters                                                          stds ref.                                I/O control                                     stds ref.                                                  Table 93A–3 parameters                                                      stds ref.           SAVE_CONFIG2MAT                0
  Parameter                                    Setting                             Units      Information                              DIAGNOSTICS                1                logical                                     Parameter                    Setting                       Units                  Information                                                             Receiver testing
     f_b                                    106.25                       GBd                                       DISPLAY_WINDOW              1                logical                             package_tl_gamma0_a1_a2   [5e-4 0.00065 0.0003]                                                                           RX_CALIBRATION                 0                          logical
    f_min                                      0.05                         GHz                                            CSV_REPORT                0                logical                                      package_tl_tau              0.006141                ns/mm                                                             Sigma BBN step                 5.00E-03                V
    Delta_f                                     0.01                         GHz                                               RESULT_DIR          .\results\C2M_{date}\                                              package_Z_c        2 92 ; 70 70; 80 80; 100 10          Ohm                                                                                  ICN parameters
    C_d                     [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]           nF          [TX RX]               d1.0               SAVE_FIGURES               0                logical                                       z_p (TX)                   ; 1 1 1 1; 1 1 1 1 ; 0.5 0        mm                   [test cases to run]                                         f_v                        0.278                    Fb
      L_s                            [0.13 0.15 0.14; 0.13 0.15 0.14 ]              nH         [TX RX]                d1.0                   Port Order                       [ 1 3 2 4 ]           input fi                                     z_p (NEXT)                ; 1 1 1 1; 1 1 1 1 ; 0.5 0        mm                       [test cases]                                                  f_f                        0.278                    Fb
    C_b                                   [0.3e-4 0.3e-4 ]                        nF         [TX RX]                d1.0              RUNTAG              C2M_                                                      z_p (FEXT)                 ; 1 1 1 1; 1 1 1 1 ; 0.5 0        mm                       [test cases]                                          f_n                       0.278                    Fb
    R_0                                   50                     Ohm        [TX RX]            d1.0 cmt 396       COM_CONTRIBUTION            1                logical                                       z_p (RX)                   ; 1 1 1 1; 1 1 1 1 ; 0.5 0        mm                       [test cases]                                          f_2                      60.000                 GHz
    R_d                                                 [ 46.25 46.25 ]                 Ohm        [TX RX]                                                                                                               C_p                   [0.4e-4 0.4e-4]                   nF                       [test cases]                                           A_ft                       0.450                 V
 PKG_NAME                   PKG_HiR_CLASSB  PKG_Module                          TX RX        module is really TBD                   TDR and ERL options                                                                                    Operational                                                                                   A_nt                       0.450                 V
     A_v                                     0.413                        V                                               TDR                    1                logical                                 ERL Pass threshold               10                      dB
     A_fe                                     0.413                        V                                                    ERL                    1                logical                       COM Pass threshold               3                       db                                          d1.0 cmt 250              Parameter                     Setting
    A_ne                                      0.45                        V                                              ERL_ONLY                 0                logical                                   DER_0                   2.00E-05                                                                               board_tl_gamma0_a1_a2    [0 6.44084e-4 3.6036e-05]    1.4 db/in @ 53.125G
  z_p select                                                   [ 3 4]                                                                         TR_TDR                  0.005              ns            d1.0 cmt 48                      T_r                    0.00400                        ns                                         d1.0 176E.4.2              board_tl_tau                 5.790E-03              ns/mm
       L                                    4                                                                N                    1600              UI                                   FORCE_TR                   1                              logical               required for backward compatability                   board_Z_c                   100               Ohm
   M                                    32                                                                               TDR_Butterworth              1                                                  PMD_type                 C2C                                                                     d1.0 176E.4.2               z_bp (TX)                    32             mm
                                                          filter and Eq                                                                                   beta_x                   0                              d1.0 cmt 48              samples_for_C2M               100                                                                                          z_bp (NEXT)                   32             mm
      f_r                                      0.565                             *fb                        d1.0 cmt 60 (60 GHz)             rho_x                   0.618                            d1.0 cmt 48                 T_O                     50                                                                                           z_bp (FEXT)                   32             mm
      c(0)                                       0.54                                      min              d1.0 cmt 37          TDR_W_TXPKG               1               UI       ERL computed at TP1a           EW                     1                                                                                            z_bp (RX)                    32             mm
      c(-1)                                      [-0.34:0.02:0]                       [-0.34:0.02:0 [min:step:max]         d1.0 cmt 37               N_bx                   0               UI                d1.0                    MLSE                     0                              logical                                                            C_0                       [0.2e-4 0]                   nF
      c(-2)                                       [0:.02:0.14]                          [0:.02:0.14]  [min:step:max]         d1.0 cmt 37              fixture delay time                     [ 0 0 ]              S                                          ts_anchor                   1                                                                                       C_1                       [0.2e-4 0]                   nF
      c(-3)                                   0                             0      [min:step:max]                            Tukey_Window               1                                                     sample_adjustment                    [ -12 12]                                                                                               Include PCB                   0                         logical
      c(-4)                                   0                             0      [min:step:max]                                                     Noise, jitter                                                               Local Search                  0                                                                            if set to 2 validate resuults                                      Seletions (rectangle, gaussian,dual_rayleigh,triangle
      c(1)                                        [-0.2:0.02:0]                         [-0.2:0.02:0] [min:step:max]         d1.0 cmt 37               sigma_RJ                   0.01              UI            d1.0 cmt 271                                                                          Filter: Rx FFE                                                                  Histogram_Window_Weight            gaussian                   selection
    N_b                                   1                               UI                                d1.0                A_DD                    0.02              UI            d1.0 cmt 271                ffe_pre_tap_len                5                          UI                                          d1.0 cmt 72                  Qr                         0.02                      UI
  b_max(1)                                    0.85                                          As/dffe1           d1.0 cmt 279                eta_0                  1.00E-08        V^2/GHz    d1.0 cmt 269 straw poll          ffe_post_tap_len                14                         UI                                          d1.0 cmt 72
b_max(2..N_b)                               0                                        As/dfe2..N_b                               SNR_TX                   33.5            dB            d1.0 cmt 45              ffe_pre_tap1_max                 0.7                    interpreted as +/-      COM to change to W       d1.0 cmt 279
   b_min(1)                                 0                                            As/dffe1           d1.0 cmt 279             R_LM                    0.95                            d1.0 cmt 273             ffe_post_tap1_max                 0.7                    interpreted as +/-      COM to change to W       d1.0 cmt 279
b_min(2..N_b)                                   -0.15                             UI      NA if Nb=1                                                                                                                     ffe_tapn_max                   0.7                    interpreted as +/-      COM to change to W       d1.0 cmt 279
    g_DC                                         [-20:1:0]                        dB      [min:step:max]            d1.0                                                                                    FFE_OPT_METHOD          MMSE                                      FV-LMS or MMSE
      f_z                                      42.50                        GHz                               d1.0                                        Host chip to Module (AUI)                                   num_ui_RXFF_noise              1024
     f_p1                                     42.50                        GHz                               d1.0                                                                                                                                                         Floating Tap Control
     f_p2                                    106.25                        GHz                               d1.0                                                                                            N_bg                     2           0 1 2 or 3 groups                                            d1.0 cmt 72
  g_DC_HP                                         [-6:1:0]                                      [min:step:max]            d1.0                                                                                                    N_bf                     4            taps per group                                              d1.0 cmt 72
   f_HP_PZ                                1.328125                       GHz                               d1.0                                                                                                     N_f                     50           UI span for floating taps                                     d1.0 cmt 72
 Butterworth                                1                                    logical      include in fr                                                                                                          bmaxg                       0.2        max DFE value for floating taps
                                                                                                                                                                                                            B_float_RSS_MAX                1              rss tail tap limit
                                                                                                                                                                                                                                                            N_tail_start                  15             (UI) start of tail taps limit                                     d1.0 cmt 72





       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     21

## Page 22

.START                          PKG_LowR_CLASSA                    [2.44 5.7] db
                                                                                                                                                                                                                                       Table 93A–3 parameters
                                                                                                                                                                                            Parameter                                     Setting                             Units      Information
                                                                                                                                                                              package_tl_gamma0_a1_a2                          [ 0.0005 0.00089 0.0002 ]                                                       d1.0
                                                                                                                                                                                                       package_tl_tau                             0.006141                     ns/mm                              d1.0
                                                                                                                                                                                             package_Z_c                     [87.5 87.5 ; 95 95 ; 100 100; 100 100]          Ohm                               d1.0
                                                                                                                                                                             R_d                                                 [ 46.25 46.25 ]                 Ohm        [TX RX]            d1.0 cmt 396
                                                                                                                                                                                                z_p (TX)                        [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm        [test cases]              d1.0Starting Configuation
                                                                                                                                                                                              z_p (NEXT)                      [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm        [test cases]              d1.0
                                                                                                                                                                                               z_p (FEXT)                      [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm        [test cases]              d1.0
                                                                                                                                                                                                z_p (RX)                        [ 12 33 33 33  ; 1.8 1.8 1.8 1.8 ; 0 0 0 0  ; 0 0 0 0 ]     mm        [test cases]              d1.0
                                                                                                                                                                             C_p                                   [0.4e-4 0.4e-4]                        nF          [TX RX]               d1.0
                                                                                                                                                                                     A_v                                     0.413                        V         Vf=0.400           d1.0 cmt 434Sheet. Page 2                                                                                                     A_fe                                     0.413                        V         Vf=0.399           d1.0 cmt 434
                                                                                                                                                                                 A_ne                                      0.45                        V         Vf=0.400           d1.0 cmt 434
                                                                                                                                                                                 .END


                                                                                                                                                                                                .START                            PKG_HiR_CLASSB                      [2.8 5.6 6.7 9.4] db m e l l i t z _ 3 d j _ C O M _ 0 1 a _ 2 4 0 6 2 5 . x l s x
                                                                                                                                                                                                                                       Table 93A–3 parameters
                                                                                                                                                                                            Parameter                                     Setting                             Units      Information
                                                                                                                                                                              package_tl_gamma0_a1_a2                        [ 0.0005 0.00065 0.000293 ]                                                      d1.0
                                                                                                                                                                                                       package_tl_tau                             0.006141                     ns/mm                              d1.0
                                                                                                                                                                                             package_Z_c                      [87.5 87.5 ; 95 95 ; 100 100; 78 78]           Ohm                               d1.0
                                                                                                                                                                             R_d                                                 [ 46.25 46.25 ]                 Ohm        [TX RX]            d1.0 cmt 396
                                                                                                                                                                                                z_p (TX)                   [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm        [test cases]              d1.0
                                                                                                                                                                                              z_p (NEXT)                  [ 8 24 29 44 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm        [test cases]              d1.0
                                                                                                                                                                                               z_p (FEXT)                  [ 8 24 30 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm        [test cases]              d1.0
                                                                                                                                                                                                z_p (RX)                   [ 8 24 29 44 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm        [test cases]              d1.0
                                                                                                                                                                             C_p                                   [0.4e-4 0.4e-4]                        nF          [TX RX]               d1.0
                                                                                                                                                                                     A_v                                     0.413                        V         Vf=0.400           d1.0 cmt 434
                                                                                                                                                                                                 A_fe                                     0.413                        V         Vf=0.399           d1.0 cmt 434
                                                                                                                                                                                 A_ne                                      0.45                        V         Vf=0.400           d1.0 cmt 434
                                                                                                                                                                                 .END


                                                                                                                                                                                                .START                            PKG_Module
                                                                                                                                                                                                                                       Table 93A–3 parameters
                                                                                                                                                                                            Parameter                                     Setting                             Units      Information
                                                                                                                                                                              package_tl_gamma0_a1_a2                          [ 0.0005 0.00089 0.0002 ]                                            TBD
                                                                                                                                                                                                       package_tl_tau                             0.006141                     ns/mm                        TBD
                                                                                                                                                                                             package_Z_c                     [87.5 87.5 ; 95 95 ; 100 100; 100 100]          Ohm                         TBD
                                                                                                                                                                             R_d                                                      [ 50 50 ]                   Ohm        [TX RX]             TBD
                                                                                                                                                                                                z_p (TX)                       [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]         mm        [test cases]           TBD
                                                                                                                                                                                              z_p (NEXT)                      [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]         mm        [test cases]           TBD
                                                                                                                                                                                               z_p (FEXT)                      [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]         mm        [test cases]           TBD
                                                                                                                                                                                                z_p (RX)                       [8 8 8 8  ; 0 0 0 0  ; 0 0 0 0  ; 0 0 0 0 ]         mm        [test cases]           TBD
                                                                                                                                                                             C_p                                   [0.4e-4 0.4e-4]                        nF          [TX RX]            TBD
                                                                                                                                                                                     A_v                                      [ 0.4057 0.4057 0.4057 0.4057]               V         Vf=0.400            TBD
                                                                                                                                                                                                 A_fe                                      [ 0.4057 0.4057 0.4057 0.4057]               V         Vf=0.399            TBD
                                                                                                                                                                                 A_ne                                         [ 0.600 0.600 0.600 0.600]                 V         Vf=0.400            TBD
                                                                                                                                                                                 .END


                                                                                                                                                                                                .START                                  PKG_Null
                                                                                                                                                                                                                                       Table 93A–3 parameters
                                                                                                                                                                                            Parameter                                     Setting                             Units      Information
                                                                                                                                                                              package_tl_gamma0_a1_a2                      [5e-4 0.001 0.03]
                                                                                                                                                                                                       package_tl_tau                             0.006141                     ns/mm
                                                                                                                                                                                             package_Z_c                       [92 92 ; 70 70; 80 80; 100 100]            Ohm
                                                                                                                                                                             R_d                                                      [ 50 50 ]                   Ohm        [TX RX]
                                                                                                                                                                                                z_p (TX)                               [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]        mm        [test cases]
                                                                                                                                                                                              z_p (NEXT)                             [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]        mm        [test cases]
                                                                                                                                                                                               z_p (FEXT)                             [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]        mm        [test cases]
                                                                                                                                                                                                z_p (RX)                               [ 0 0 0 0 ;0 0 0 0 ; 0 0 0 0  ; 0 0 0 0   ]        mm        [test cases]
                                                                                                                                                                             C_p                                         [0 0 ]                            nF          [TX RX]
     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                        A_feA_v                                         0.50.5                         VV         Vf=0.400Vf=0.400     22
                                                                                                                                                                                 A_ne                                      0.61                        V
                                                                                                                                                                                 .END

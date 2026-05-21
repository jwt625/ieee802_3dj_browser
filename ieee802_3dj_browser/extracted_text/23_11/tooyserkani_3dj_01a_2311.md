# The Case for 36 dB C2M Insertion Loss at 200G

## Page 1

The Case for 36 dB C2M Insertion
Loss at 200G



 Pirooz Tooyserkani, Upen Reddy Kareti, Yi Tang


 November 12-16, 2023



IEEE P802.3dj Task Force, November 2023

## Page 2

List of Supporters


• Samuel Kocsis, Amphenol

•  Valery Kugel, Juniper Networks

•  Brian Welch, Cisco Systems

• Nathan Tracy, TE Connectivity

• Megha Shanbhag, TE Connectivity
•  Liav Ben-Artsi, Marvell

•  Phil Sun, Credo

•  Kapil Shrikhande, Marvell





          IEEE P802.3dj Task Force, November 2023                                                                                                               2                                                                                                                          Cisco Public

## Page 3

Higher Bandwidth System Requirement


• AI/ML is the driving force behind the push for higher bandwidth Ethernet
 Switch systems, hence next step is 200G/lane
• Advances in Silicon is now hitting 102.4T bandwidth doubling the current
 51.2T switch capacity
   • A 51.2T system is comprised of 512 SerDes with 64x 800GE front panel ports
   • At 102.4T the radix stays the same but the speed doubles to 64x 1.6T per port
   • Rack density for AI/ML cluster is a strong market priority and maintaining 2RU is a strong
   market need


    2RU 64-port switch: A crucial application requiring optimal support





          IEEE P802.3dj Task Force, November 2023                                                                                                               3                                                                                                                          Cisco Public

## Page 4

Building a 64 port 2RU Switch - options

 •  Single ASIC in a fixed box fanning
  out 512 SerDes to the front panel
  ports

 •  Option 1:
    •  Fully PCB routed (preferred due to
     cost) requires 36 dB C2M IL for 200G

 •  Option 2:
    • Fully PCB routed up to 32 dB
     channels, cabled interfaces to
                                                          64x1600G cages (e.g. QSFP-DD1600)     remaining ports

 •  VLC is not considered here due
   to rack density requirements (4RU
  minimum)

         IEEE P802.3dj Task Force, November 2023                                                                                                            44                                                                                                                          Cisco Public

## Page 5

Retimers


• 102.4T Systems must be significantly better than 51.2T system from
  thermal and power consumption perspective
   • End-user overall power consumption limitations must be taken care of due to facility
    limitations and green initiatives
   • Doubling the data rate limits the reaches using reasonably low-power SerDes
    architecture
   • Thermal aspect of the design is becoming very difficult with respect to system cooling
    solutions and is also a burden on overall system power consumption - higher fan speed

• Use of retimers -
   • Total system power consumption
   • System thermals is negatively affected by addition of retimers
   • Real estate - retimers require POLs, power filtering, heat sink and mounting holes which
     limits the PCB area usability

          IEEE P802.3dj Task Force, November 2023                                                                                                               5                                                                                                                          Cisco Public

## Page 6

102.4T – Implementation design study


   Shortest Channel 3.5”           Longest Channel 12”                                                    Longest Channel 14”





                                   102.4T
                                  ASIC
                                 512
                                  SerDes





             PCB Routed                                                             Cabled Host

                                                                                                                   ASIC to connector = 3.5”
                                                                                                                            Cable to Port = 14”



         IEEE P802.3dj Task Force, November 2023                                                                                                            66                                                                                                                          Cisco Public

## Page 7

Hybrid PCB and Cabled Solution

•  Supporting 32 dB channel loss requires
  a hybrid solution
•  This means 2/3 or 42 can be PCB                                                          102.4T
   routed and 1/3 or 22 ports require cable                                               ASIC512
                                                                                                               SerDes•  However, the hybrid solution does come
   with the following issues that needs to
  be addressed:
        • PCB Skew of P/N is fixed and
       does not vary much (temperature)
         after fabrication, but cable skew
      may vary from assembly to
       assembly due to bend/twist and
        temperature
                                  12 Ports Cabled    40 Ports PCB Routed    12 Ports Cabled        •  Assembly complexity is a
        disadvantage of cabled solutions





               IEEE P802.3dj Task Force, November 2023                                                                                                            77                                                                                                                                  Cisco Public

## Page 8

Challenges with Cabled Host
•  At 100G with cabled ports, we see evidence that P/N skew is causing problems. At 200G
 we expect it to be much more severe

•  Cable skew can occur during manufacturing (tolerance) or during installation of the cable
  (cable twist/bend) – It is important to limit cable skew to a reasonable value, including
  temperature impact and it is Important to limit the variability of cable skew for systems once
  deployed

• Skew leads to pulse shrinkage, increases insertion loss in the channel, and degrades the
 SNR

•  The negative effects of P/N skew are currently observed in cabled hosts operating at 100G
  per lane

•  While the impact can be mitigated at 100G, it is expected to worsen with the transition to
 200G (UI of 9.4ps)

• A more detailed explanation of the impact of skew will be provided in a future presentation




          IEEE P802.3dj Task Force, November 2023                                                                                                               8                                                                                                                          Cisco Public

## Page 9

Cable Frequency Domain Measurements

                                                              •                                       Performance of multiple cables
                                  was measured in the frequency
                                     domain under various realistic
                                            conditions

                                                              •                                                Significant skews were detected
                                                     in straight cables provided by
                                              multiple cable suppliers

                                                              •                                 Skew intensifies when the cables
                                           are twisted or bent

                                                              •                                          Increased insertion loss as a
                                     consequence of skew

                 Note: the data shown is for 100G cable, 200G cable data - TBD
         IEEE P802.3dj Task Force, November 2023                                                                                                            99                                                                                                                          Cisco Public

## Page 10

Find Paths to Both Implementations




                                    102.4T                                                                                              102.4T                                                                                                                                           ASIC
                                   ASIC                                                                                        512
                                  512                                                                                            SerDes
                                   SerDes





     PCB Implementation: max 36 dB IL               Cabled/Hybrid Implementation:
      (manageable PCB routing skew)              max 32 dB IL (with Undeterministic cable skew)

•  Must support both PCB routed design, and cabled host systems
•  2x1 stacked connector design is needed for both cases
•  Cabled ports are needed for flexibility in system design and implementation




         IEEE P802.3dj Task Force, November 2023                                                                                                            1010                                                                                                                          Cisco Public

## Page 11

36 dB Routed vs. 32 dB Cabled

•  Complexity Comparison:
   • Despite the challenge posed by a 36 dB C2M equalizer, its complexity maybe comparable to a 32
   dB equalizer designed to handle high cable skew

•  Additional Loss from Cable Skew:
   • A 32 dB channel with cable skew incurs an effective additional insertion loss, necessitating the use
    of a 32+ dB equalizer to compensate for the loss and ensure the preservation of signal integrity

•  Manageable Skew in PCB:
   • Skew in PCB can be effectively managed, providing more predictable performance. In contrast,
    cabled solutions have more complicated skew mechanisms, which needs to be addressed

•  Advantages of PCB Routed Front Panel:
   • A PCB routed front panel offers several benefits, including lower cost, improved thermal
    performance, and reduced assembly complexity, when compared to a hybrid solution

•  Advantages of Cabled Host:
   • Cabled host provides lower loss compared to PCB routed board and reduced in route density
    (skew managed)
          IEEE P802.3dj Task Force, November 2023                                                                                                               11                                                                                                                          Cisco Public

## Page 12

Find Paths to Both Implementations


  The RX equalization capabilities required for both 36dB PCB and 32dB Cabled C2M channels are similar



                                 FFE_Post_Tap_Length = 80 taps

                                                                                Available Tools & Ongoing Studies:
                                                                                                                            •  Reduction of noise (eta_0)
                                                                                                                            •  Increase of taps and equalizer reach (UI)
(dB)                                                                                                                            • CDR sampling point optimization
COM
                                                                                                                            •  Relaxation of tap limits
                                                                                                                            • MLSE





                                                                                                     Bump to Bump IL (dB)

                                                                                                               Skew Modeled (UI)                   Cable / 0.21 UI Skew                     Cable / 0.32 UI Skew                   PCB / 0.21 UI Skew
                                                                                     PCB


                        32dB Cabled C2M                               36dB PCB C2M
                               with 0.32UI skew                                          with 0.21UI skew
                                                                                                                                                  12                                                                                                                              Cisco Public

## Page 13

Conclusions and next step


• A crucial application: 2RU 64 ports switch
   • Ensuring consistent performance and supporting high-volume manufacturing is critical
   • Economic, power and performance considerations require PCB routed solution
   • Standardization shall support both PCB and cabled host implementations


•  Call to action:
   • Collective efforts to enable both PCB and cabled implementations
    •  Insertion loss: a minimum of 36dB C2M, must be analyzed in tandem with power optimization
    • Skew: study and establish the skew limit
    • 2x1 stacked connector: meeting SI performance requirements





          IEEE P802.3dj Task Force, November 2023                                                                                                               13                                                                                                                          Cisco Public

## Page 14

Table 93A-1 parameters                                                                                  I/O control                                                                                Table 93A–3 parameters
     Parameter                           Setting                      Units        Information                    DIAGNOSTICS                      1                       logical                    Parameter                            Setting                               Units
        f_b                              106.25                   GBd                                 DISPLAY_WINDOW                   1                       logical             package_tl_gamma0_a1_a2          [0 0.0008455 0.000340225]
       f_min                               0.05                    GHz                                     CSV_REPORT                      1                       logical                   package_tl_tau                      0.00644805                     ns/mm
       Delta_f                              0.01                    GHz                                         RESULT_DIR               .\results\C2M_B_{date}\                                 package_Z_c                [92 92 ; 70 70; 80 80; 100 100]              Ohm
       C_d            [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]      nF            [TX RX]                      SAVE_FIGURES                     0                       logical
         L_s                    [0.13 0.15 0.14; 0.13 0.15 0.14 ]          nH            [TX RX]                            Port Order                               [ 1 3 2 4 ]                                        Parameter                            Setting
       C_b                           [0.3e-4 0.3e-4 ]                  nF            [TX RX]                     RUNTAG                   C2M_B                                  board_tl_gamma0_a1_a2            [0 6.44084e-4 3.6036e-05]                  1.5 db/in @ 56G
     z_p select                               [12]                                        [test cases to run]              COM_CONTRIBUTION                  0                      logical                     board_tl_tau                         5.790E-03                     ns/mm
      z_p (TX)        1 1 1 1 1 1 1 1 1; 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 ;   mm           [test cases]                                           Operational                                                    board_Z_c                          100                     Ohm
     z_p (NEXT)       0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0; 0 0 0 0 0 0 0 0 0 0 0 0   mm           [test cases]                    ERL Pass threshold                       9.7                 dB                      z_bp (TX)                          125                  mm
     z_p (FEXT)       1 1 1 1 1 1 1 1 1; 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 ;   mm           [test cases]             COM Pass threshold                   3                  db                     z_bp (NEXT)                         0                   mm
      z_p (RX)        0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0; 0 0 0 0 0 0 0 0 0 0 0 0   mm           [test cases]                  VEC Pass threshold                 10.69073041             db                     z_bp (FEXT)                         125                  mm
 PKG_Tx_FFE_preset                     0                                                                  DER_0                          2.67E-05                                         z_bp (RX)                          0                   mm
       C_p                           [0.5e-4 0.5e-4]                  nF            [TX RX]                                T_r                           4.00E-03                 ns                        C_0                              [0.2e-4 0]                           nF
       R_0                            50                Ohm                                      FORCE_TR                       1                       logical                      C_1                              [0.2e-4 0]                           nF
       R_d                              [50 50]               Ohm           [TX RX]                       PMD_type                 C2Mcom                                            Include PCB                         0                                      logical
       A_v                                 0.5                    V             vp/vf=                    EW                          1
       A_fe                                 0.5                    V             vp/vf=                                     TDR and ERL options
      A_ne                                0.5                    V                                         TDR                          1                       logical                                       Seletions (rectangle, gaussian,dual_rayleigh,triangle
          L                             4                                                                         ERL                          1                       logical            Histogram_Window_Weight                 gaussian                             selection
     M                             32                                                                ERL_ONLY                       0                       logical                      Qr                                0.02                                   UI
                                                     filter and Eq                                                          TR_TDR                           0.01                   ns
          f_r                                0.75                         *fb                                  N                           2000
          c(0)                               0.54                                  min                        TDR_Butterworth                    1                       logical                                                  ICN parameters
         c(-1)                              [-0.4:0.02:-0.3]                   [-0.4:0.02:0]   [min:step:max]                        beta_x                        0                                                     f_v                               0.594                             Fb
         c(-2)                              [0:0.02:0.04]                     [0:0.02:0.2]    [min:step:max]                         rho_x                           0.618                                                          f_f                                0.594                             Fb
         c(-3)                              [-0.04:0.02:0]                   [-0.04:0.02:0]   [min:step:max]                 TDR_W_TXPKG                     0                                                  f_n                               0.594                             Fb
         c(-4)                            [-0.02:0.02:0.04]                [0.02:0.02:0.02]  [min:step:max]                      N_bx                         0                      UI                           f_2                              79.688                          GHz
          c(1)                             [-0.04:0.02:0.04]                [-0.12:0.02:0.04]  [min:step:max]                      fixture delay time                              [ 0 0 ]                                                 A_ft                               0.450                          V
       N_b                            1                           UI                                    Tukey_Window                     1                                             A_nt                              0.450                          V
     b_max(1)                         1                                       As/dffe1                                                 Noise, jitter
   b_max(2…N-b)                    [0.3 0.2*ones(1,22)]                          As/dffe2…N_b                       sigma_RJ                          0.01                     UI                                                           Floating Tap Control
     b_min(1)                          0                                       As/dffe1                      A_DD                            0.02                     UI                      N_bg                           0                 0 1 2 or 3 groups
   b_min(2…N-b)                    [-0.2 - 0.2*ones(1,22)]                         As/dffe2…N_b                         eta_0                          6.00E-09             V^2/GHz                     N_bf                            3                   taps per group
       g_DC                                 [-20:1:0]                   dB        [min:step:max]                     SNR_TX                         33                 dB                        N_f                             120                   UI span for floating taps
          f_z                                42.5                    GHz                                     R_LM                            0.95                                      bmaxg                                0.2              max DFE value for floating taps
        f_p1                               42.5                    GHz                                    11-2022 BenArtsi pkg        oif2022.065.02                                            B_float_RSS_MAX                           0.1                     rss tail tap limit
        f_p2                             106.25                   GHz                                      highlighted are under re-consideration                                                             N_tail_start                         61                      (UI) start of tail taps limit
     g_DC_HP                                [-6:1:0]                                  [min:step:max]
      f_HP_PZ                          1.328125                  GHz                                       MLSE                         1                                                                               Receiver testing
    Butterworth                        1                             logical        include in fr                                                                                             RX_CALIBRATION                       0                                      logical
   Raised_Cosine                       0                             logical        include in fr             AC_CM_RMS                            0                                        Sigma BBN step                        5.00E-03                         V
      RC_Start                          6.70E+10                    Hz        start freq for RCos
      RC_end                          7.97E+10                    Hz      end freq for RCos
                                                                                                                           1.25E-08
  ffe_pre_tap_len                       4                           UI
  ffe_post_tap_len                       80                           UI
  ffe_tap_step_size                      0                                                                                          Batch control options
ffe_main_cursor_min                     0                                                           BATCH_RUN                      1                       logical
 ffe_pre_tap1_max                          0.7                                                            CHANNEL_DIR                   ..\Channels\All\
 ffe_post_tap1_max                         0.7   ffe_tapn_max                            0.7                           COM 4.1
     ffe_backoff                         0

 Sample adjustment                        [0 0]                     phase                                 Values of parameters in the highlighted fields are being assessed.     ts_anchor                         0


                                                                                                                                        14                                                                                                             Cisco Public

## Page 15

Thank you!





                                                                                                                                               15                                                                                                                         Cisco Public

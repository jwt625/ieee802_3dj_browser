# Accounting for Mode Conversion

## Page 1

Accounting for Mode Conversion

Addressing
unsatisfied D2.1 modal ERL comments: 253, 254, 256, 257, 258, 259, 261, 262, 264, 265, 266, 267, 268
unsatisfied D2.2 modal ERL comments :121, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134,135
D2.3 comments 40, 41


Richard Mellitz (Samtec)
Brandon Gore (Samtec)
Adam Gregory (Samtec)
Tim Wig (Samtec)


January 2026, Austin, TX, IEEE P802.3dj Interim





  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Supporters

❑Jason Chan, Arista
❑Howard Heck, TE Connectivity
❑Xu Jiang, LUXSHARE-ICT
❑Upen Reddy Kareti, Cisco Systems Inc.
❑Rohan Phadke, Arista
❑Rick Rabinovich, Keysight
❑Jeremy Stephens, AMD
❑Scott Sommers, Molex
❑Jim Weaver, Arista
❑Geoff Zhang, AMD


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Agenda

❑Background
❑ERL Fundamentals and Modal Approach
❑Broadened Coverage and Correlation Studies
❑C2M Experiment Results
❑Specification Alternatives
❑Options Summary





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Background

❑Unclear impact: How modal 200 Gb/s specifications affect performance is
  not well understood.
❑Limited evidence: Few studies link CM reflection mask excursions to
   receiver voltage impairments for 200 Gb/s 802.3dj context.
❑Current parameters: SCMR and VCM expected to bound CM noise
     • Covering: C2D, D2C, and CM-to-CM conversions.
❑Gap in COM: DD2DD modal conversion at TX/RX is not included in COM
   calculations.
❑Prior work: “Moving toward ERL CC/DC/CD specification”
  mellitz_3dj_adhoc_01a_251030
❑Expanded scope: Includes CA and C2M host channels (beyond KR).
❑Goal: Define best path for accounting CM in the standard.


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

Reflection CDF ERL Review

                                                             Data
                                                                  pattern                               Convert reflection
                                                                                                              magnitude to dB = ERL                             ⊗                                                               probability                                                                               DER0


                                                                                            Reflection magnitude

     RL vs. frequency                                                                                 “Convolve the UI sampled                                 Reflection Pulse
                                                                                                 reflection response with                              Response
                                                                                    the symbol sequence to                                                       Sampled
                                                                                      estimate the probability
                                                                                                 distribution of effective•  Return Loss (RL): A frequency-domain metric indicating the magnitude
                                                                                                  reflection magnitude.   of signal reflections at a port.
•  Limitation: RL masks only describe reflections versus frequency and ignore timing effects.
•  Effective Return Loss (ERL): A statistical metric that accounts for timing and cumulative impact of reflections on
   the sampled signal, providing a more realistic performance measure.
•  Modal ERL: Applies ERL methodology to RLcc, RLcd, and RLdc instead of RLdd.
Next slide shows how modal ERL impacts a pulse response—with and without common-mode reflections.

   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

Common Mode Reflections: Effect on a
Pulse Response

R e v i e w  f r o m m e l l i t z _ 3 d j _ 0 1 a _ e l e c t _ 2 5 0 8 2 8


❑COM ignores mode-conversion
   reflections at TP0 and TP5 (e.g., RLcc,
   RLcd, RLdc).
❑A modal-aware COM variant was used to
   estimate worst-case impact of common-                      Connector transit time
  mode reflections on performance.
                                                                       Connector re-reflection transit time
❑Purpose: Sensitivity analysis only; not a
   proposal to replace COM in the
   standard.
❑Common-mode effects are strongest
   within the channel, particularly at
   connectors near the port, and are
   typically much smaller than reflections
  between transmitter (Tx) and receiver
   (Rx) terminations


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

Coordination with Prior Work and Broadened Coverage

 KR (backplane) and Modal COM       Expanded Scope (CA & C2M)

❑Modal ERL and SCMR_CH data       ❑Cable Assemblies (CA):
   reported                                                 • Early indications and from
                                                      ellison_3dj_01a_2511 suggest SCMR_CH ❑Correlations observed between                                                    ranges
   modal ERL, SCMR_CH, and Modal-                                                                  • More complete CA data is forthcomong
   aware COM (Modal ΔCOM)
                       ❑C2M Host Channels:
 ❑Channels data in:                                                                  • Extensive dataset across skew and CM
   mellitz_3dj_adhoc_01a_251030                                                   impairments
                                                                  • Channels are ideal for correlation
                                               between modal ERL, SCMR, and modal-
                                                aware COM
                                                                  • Channel data:
                                                     kareti_3dj_elec_01a_240111




 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

C2M Modal ERL Study Objectives

❑Correlate modal ERL, modal masks, and modal ΔCOM to assess spec
  effectiveness.
❑Tx skew cases as Tx common-mode stress proxy
❑Compute Modal ΔCOM = Modal-aware COM minus Reference COM
❑Dataset: Host channels consistent with 2RU, 64-port, 512-radix
  system design.
❑Goal: Understand COM impact for no skew, max tolerable skew, and
  excessive skew.





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

C2M Host Experiment Setup

                                                     TP1a                                  TP0
                                                          Modal mask


                ± 1.5                                                COM &
    Ref B pkg                                                      Module Pkg
                  ps                                                     MODAL  Len = 45 mm                         Host Channels  Conn                  Len = 4 mm               skew                                                  COM

       SCMR 15 dB ~                                                        Measure          Sweeps:                                    kareti_3dj_elec_02_240111
         ± 1.5 ps skew                                                        Modal               •  Rx ERLCC =
                                                       ERL_DC/CD/CC          [100 1 2 3 4 5];
Apportioned skew impaired channels                                                          •  Rx ERLDC/CD =
      •  kareti_3dj_elec_02_240111                                                      [100 10 12 15 20];
      •  No Skew, Max Tolerable, Excessive                Report:
Sweeps:                            ❑Modal ΔCOM = Modal-aware COM minus Reference COM
      • Modal ERL as proxy for Rx package CM RL (TP1a)
                                 ❑Modal ERL into host at TP1a      •  Tx CM reflection emulated with Tx package skew
Other Parameters in C2M COM spreadsheet (in   ❑SCMR_CH between TP0 and TP1a
backup)
                                 ❑Modal mask failures

   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

Modal COM and SCMR_CH* Track
Channel Skew Impairments
 C H A N N E L S PA S S I N G R E F E R E N C E C O M                                          *Ppeak=DER0





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

Comparative Results for Skew-Impaired Channels




Skew-Impaired Channels:
❑  Modal COM tracks skew well

❑   RLcc masks: Many false passes/fails                                                    No Skew
                                           Modal COM❑   RLcd masks: Loosely track skew,
     false negatives

Threshold Comparison:                                             Blue markers   Red markers
                                                                              Max                                                                                             fail RLcd masks   fail RLcc masks❑  Channels failing RLDC mask may
                                                                                                            Tolerable    have negligible Modal COM
    impact                                                                               Skew



                                          Host &
                                                                                                          Excessive
                                     Module
                                                                                       Skew                                         ERLDC < 17 dB


                  Takeaway: Modal COM is a more reliable indicator than RL masks for interoperability.

    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

Masks vs Modal ERL: Efficacy &
Recommendation

❑RLcc:
      • Many false passes/fails.
      • Does not correlate with performance.
      • Good design tool, not for interoperability.
❑For these COM 3 dB hosts, modal COM
   decreases with more CC reflection (ERLcc)
❑RLdc & RLcd:
      • Masks often fail channels by small excursions → pessimistic.
      •  RLdc and RLcd interplay and take together are good indicators common mode non-linearity.
      •  Together = better indicators.
Recommendation:
❑remove common-to-common mode reflections specifications
❑Let SCMR handle common-mode issues.
❑Specify both RLcd and RLdc.
❑Consider Modal ERL for better coverage.



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

Results Summary
F O R A L L C H A N N E L S R E V I E W E D S O FA R  ( T H O U S A N D S ) , N O T
O N LY C 2 M H O S T S

❑ERLcc ranged between 2 dB and 5 dB
    • CC reflections are always high
    • This occurs because destructive coupling is used to significantly improve DD
     performance.
❑ERLcd and ERLdc is 12.5 dB and 50 dB
❑SCMR ranged between 3.4 dB and 40 dB
❑Modal COM was minimized (< 0.1 dB) by
    • KR:     and     min = 17 dB and SCMR min = 15 dB          ERLcd     ERLdc
    • C2M:     and     min = 17 dB and SCMR min = 12 dB            ERLcd     ERLdc




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Option 1 – Full Modal ERL Implementation


   section                                                                  tx                                  rx                      channel tx or rxModal Mask References in d2.3
                                           ERLcc    ERLdc    ERLcd    ERLcc    ERLdc    ERLcd    ERLcc    ERLdc    ERLcd
   178.9.2 Transmitter characteristics          remove    17 db    17 db
   178.9.3 Receiver characteristics                                                 17 dB    17 dB
   178.10 Channel characteristics                                                                            17 db    17 db
   179.9.4 Transmitter characteristics          remove    17 db    17 db
   179.9.5 Receiver characteristics                                                 17 dB    17 dB
   179.11 Cable assembly characteristics                                                           remove    17 db    17 db
   176C.6.3 Transmitter characteristics         remove    17 db    17 db
   176C.6.4 Receiver characteristics                                                17 dB    17 dB
   176C.7 Channel characteristics                                                                            17 db    17 db
   176D.6.4 Host output characteristics         remove    17 db    17 db
   176D.6.5 Module output characteristics       remove    17 db    17 db
   176D.6.6 Host input characteristics                                              17 db    17 db
   176D.6.7 Module input characteristics                                            17 db    17 db
                  ❑Remove all CM masks                      key
               replace with new row     ❑Add section describing modal ERL                add new row
                 ❑Add ERLCD and ERLDC respective tables
                                          • Note: use ERL setting for Modal ERL

   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Option 2 - Channel Only ERL implementation


     section                                                                  tx                                    rx                      channel tx or rx
Modal Mask References in d2.3
                                            ERLcc     ERLdc    ERLcd    ERLcc    ERLdc     ERLcd    ERLcc    ERLdc    ERLcd
     178.9.2 Transmitter characteristics          remove
     178.9.3 Receiver characteristics                                                           keep mask
    178.10 Channel characteristics                                                                               17 db    17 db
     179.9.4 Transmitter characteristics          remove  keep mask
     179.9.5 Receiver characteristics                                                           keep mask
    179.11 Cable assembly characteristics                                                             remove    17 db    17 db
    176C.6.3 Transmitter characteristics         remove  keep mask
    176C.6.4 Receiver characteristics                                                          keep mask
    176C.7 Channel characteristics                                                                               17 db    17 db
    176D.6.4 Host output characteristics         remove  keep mask
    176D.6.5 Module output characteristics       remove  keep mask
    176D.6.6 Host input characteristics                                                         keep mask
    176D.6.7 Module input characteristics                                                      keep mask

                        key           ❑Remove all RLCC masks
                 replace with new row
                       ❑Remove Channel RLCD Masks                  add new row
                     ❑Add ERLCD and ERLDC to respective channel tables
                       ❑Keep Tx RLdc and Rx RLcd ,masks

   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     15

## Page 16

Option 3- Remove All CM Masks


Modal Mask References in d2.3   section                                                                  tx                                  rx                      channel tx or rx
                                           ERLcc    ERLdc    ERLcd    ERLcc    ERLdc    ERLcd    ERLcc    ERLdc    ERLcd
   178.9.2 Transmitter characteristics          remove
   178.9.3 Receiver characteristics                                                       remove
   178.10 Channel characteristics                                                                                  remove
   179.9.4 Transmitter characteristics          remove   remove
   179.9.5 Receiver characteristics                                                       remove
   179.11 Cable assembly characteristics                                                           remove           remove
   176C.6.3 Transmitter characteristics         remove   remove
   176C.6.4 Receiver characteristics                                                      remove
   176C.7 Channel characteristics                                                                                  remove
   176D.6.4 Host output characteristics         remove   remove
   176D.6.5 Module output characteristics       remove   remove
   176D.6.6 Host input characteristics                                                     remove
   176D.6.7 Module input characteristics                                                   remove

       ❑Remove All CM Masks sections and respective table
             entries



   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     16

## Page 17

Option 4 – Compromise: Remove Channel CM Masks


ModalsectionMask References in d2.3                            tx                                    rx                      channel tx or rx
                                           ERLcc     ERLdc    ERLcd    ERLcc    ERLdc     ERLcd    ERLcc    ERLdc    ERLcd
    178.9.2 Transmitter characteristics          remove
    178.9.3 Receiver characteristics                                                           keep mask
   178.10 Channel characteristics                                                                                    remove
    179.9.4 Transmitter characteristics          remove  keep mask
    179.9.5 Receiver characteristics                                                           keep mask
   179.11 Cable assembly characteristics                                                             remove           remove
   176C.6.3 Transmitter characteristics         remove  keep mask
   176C.6.4 Receiver characteristics                                                          keep mask
   176C.7 Channel characteristics                                                                                    remove
   176D.6.4 Host output characteristics         remove  keep mask
   176D.6.5 Module output characteristics       remove  keep mask
   176D.6.6 Host input characteristics                                                         keep mask
   176D.6.7 Module input characteristics                                                      keep mask

        ❑Remove all RLCC masks
        ❑Remove Channel RLCD Masks
       ❑ Keep Tx RLdc and Rx RLcd ,masks

   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     17

## Page 18

Options Summary

❑Option 1 – Full Modal ERL Implementation
     • Most coverage
     • Biggest .3dj schedule impact
❑Option 2: Channel Only ERL implementation
     • Better coverage than just all masks
     •  Still big .3dj schedule impact because adding modal ERL
❑Option 3: Remove all CM Masks
     • Simplest, least schedule impact
     • No Rx CM reflection control.
❑Option 4: Compromise: : Remove Channel CM Masks
     • Minimal impact schedule
     • Rely on SCMR_CHs
     • Mask efficacy still undetermined and remains a risk
❑Postpone Option 1 or 2 for SA revisions with more complete CA data



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     18

## Page 19

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 20

Backup





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 21

Host COM spreadsheet





config_com-4p12p0_802p3dj_d2p3_200G_C2M_TP0_TP2_Egress_25_11_14.xlsx          Values and settings in the spread sheet may not be align with a standard. Please check before using
                                data rate, die load, ref impedance                                                                I/O control                                                             Operational
   Parameter                            Setting                            Units       Information             DIAGNOSTICS               1                  logical              ERL Pass threshold            7.3                dB
      f_b                             106.25                      GBd                         DISPLAY_WINDOW             1                  logical         COM Pass threshold          3                 db
     f_min                              0.05                        GHz                             CSV_REPORT               1                  logical                 DER_0              0.00002
     Delta_f                             0.01                        GHz                        WRITE_CSV_TRANSPOSED          0                  logical                      T_r               0.00400                 ns
     C_d             [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]          nF           [TX RX]                RESULT_DIR        .\results\C2M_{date}\                          FORCE_TR              1                     logical                        for legacy but required
      L_s                    [0.13 0.15 0.14; 0.13 0.15 0.14 ]              nH           [TX RX]               SAVE_FIGURES              0                  logical                PMD_type            C2C          for MMSE use C2C only
     C_b                           [0.3e-4 0.3e-4 ]                       nF           [TX RX]                   Port Order                     [ 1 3 2 4 ]                          EW                 0
     R_0                              46.25                   Ohm     changed for 2.1            RUNTAG            C2M_Ergress_                              MLSE                0                     logical
  PKG_NAME             PKG_HiR_CLASSB PKG_Module                            TX RX           COM_CONTRIBUTION            0                  logical                   ts_anchor              1
   z_p select                                        [ 4 4 ]                                             DO_NOT_COMPUTE_COM          0                  logical              sample_adjustment         [-24 24]
        L                              4                                                                   TDR and ERL options                                    Local Search             0
    M                             32                                                           TDR                   1                  logical             TS_SRCH_MODE           middle           full-sweep, middle         only of local_search=2
                                                            filter and Eq                                                        ERL                   1                  logical                                                                               Filter: Rx FFE
       f_r                               0.55                             *fb                              ERL_ONLY                0                 ns                   ffe_pre_tap_len            5                   UI                          d_w
       c(0)                               0.54                                       min                  TR_TDR                 0.005                                    ffe_post_tap_len           8                   UI                           N_fix-d_w+1
       c(-1)                            0                                       [ -0.34:.02:0]  [min:step:max]             N                   1600                logical              ffe_pre_tap1_max            0.7               (normalized)              w_max(d_w) and -w_min(d_w)
       c(-2)                            0                                       [ 0.14:.02:0]   [min:step:max]           TDR_Butterworth             1                                  ffe_post_tap1_max           0.7               (normalized)            w_max(d_w+2) and -w_min(d_w+2)
       c(-3)                            0                                          [min:step:max]                beta_x                  0                                    ffe_tapn_max              0.7               (normalized)                     all other fixed w_max and w_min
       c(-4)                            0                                          [min:step:max]                 rho_x                  0.618                                num_ui_RXFF_noise         4096
       c(1)                             0                                        [ -0.2:.02:0]   [min:step:max]          TDR_W_TXPKG              1                 UI                                                              Floating Tap Control
     N_b                            1                               UI                                 N_bx                  16                ??                    N_bg                2     0 1 2 or 3 groups                         N_wg
   b_max(1)                            0.85                                           As/dffe1                 fixture delay time                   [ 0 0 ]                                     N_bf                4     taps per group                             N_wf
 b_max(2..N_b)                        0                                          not used             Tukey_Window              1                                       N_f                50    UI span for floating taps                    Nmax-d_w-1
   b_min(1)                          0                                             As/dffe1                      Z_t                   46.25                                 bmaxg                0.05   max FFE value for floating taps              all floating w_max and w_min
 b_min(2..N_b)                        0                               S          not used                  P_peak                1.00E-07                                        N_tail_start             9      (UI) start of tail taps limit         not supposed to be used but untested
     g_DC                                [-20:1:0]                        dB            [-20:1:0]                    Noise, jitter, and quantization                 UI                                                      s-parameters processing
       f_z                              42.50                        GHz                                   sigma_RJ                  0.01               UI                 ZERO_PAD              1                     logical
      f_p1                              42.50                        GHz                             A_DD                   0.02           V^2/GHz       zero_pad_tukey_window_in_fb       0.2                    fb
      f_p2                            106.25                       GHz                                    eta_0                 7.90E-09            dB                           flim              6.70E+10              Hz
   g_DC_HP                                [-6:1:0]                                       [min:step:max]              SNR_TX                  33.5
    f_HP_PZ                         1.328125                       GHz                             R_LM                   0.95
                                                                                              N_qb                  6                     bits
                                                                                                            P_qc                 1.00E-07      changed for 2.2

                                                               ERL parameters

    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     21

## Page 22

Host COM spreadsheet: Package section



                                                      .START                              PKG_HiR_CLASSB
                                                    Parameter                                       Setting                            Units       Information
                                           package_tl_gamma0_a1_a2                            [ 0.0005 0.00065 0.000293 ]
                                                     package_tl_tau                               0.006141                    ns/mm
                                                   package_Z_c                        [87.5 87.5 ; 95 95 ; 100 100; 78 78]          Ohm
                                                 R_d                                                     [ 46.25 46.25]                 Ohm          [TX RX]
                                                      z_p (TX)                       [ 8 24 45 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm          [test cases]
                                                    z_p (NEXT)                     [ 8 24 44 44 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm          [test cases]
                                                     z_p (FEXT)                     [ 8 24 45 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm          [test cases]
                                                     z_p (RX)                       [ 8 24 44 44 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]    mm          [test cases]
                                                 C_p                                      [0.4e-4 0.4e-4]                       nF           [TX RX]
                                                    A_v                                       0.385                        V          Vf=0.400
                                                       A_fe                                       0.385                        V          Vf=0.399
                                                  A_ne                                       0.481                        V          Vf=0.400
                                                  .END


                                                      .START                              PKG_Module
                                                    Parameter                                       Setting                            Units       Information
                                           package_tl_gamma0_a1_a2                             [ 0.0005 0.00089 0.0002 ]
                                                     package_tl_tau                               0.006141                    ns/mm
                                                   package_Z_c                       [87.5 87.5 ; 95 95 ; 100 100; 100 100]          Ohm
                                                 R_d                                                     [ 46.25 46.25]                 Ohm          [TX RX]
                                                      z_p (TX)                      [0 0 4 10  ; 1.8 1.8 1.8 1.8  ; 0 0 0 0  ; 0 0 0 0 ]      mm          [test cases]
                                                    z_p (NEXT)                    [0 0 4 10  ; 1.8 1.8 1.8 1.8  ; 0 0 0 0  ; 0 0 0 0 ]      mm          [test cases]
                                                     z_p (FEXT)                    [0 0 4 10  ; 1.8 1.8 1.8 1.8  ; 0 0 0 0  ; 0 0 0 0 ]      mm          [test cases]
                                                     z_p (RX)                      [0 0 4 10  ; 1.8 1.8 1.8 1.8  ; 0 0 0 0  ; 0 0 0 0 ]      mm          [test cases]
                                                 C_p                                      [0.4e-4 0.4e-4]                       nF           [TX RX]
                                                    A_v                                       0.385                        V          Vf=0.400
                                                       A_fe                                       0.385                        V          Vf=0.399
                                                  A_ne                                       0.481                        V          Vf=0.400
                                                  .END

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     22

## Page 23

COM command modifying parameters

% Build ERL modal string
ERL_modal.str = ['[ ' mat2str(ERL_CMC(j)) ' ' mat2str(ERL_CMC(j)) ' ' mat2str(ERL_CC(i)) ' ]'];
%% Call function and get base struct **************
% tempStruct = com_ieee8023_4p12p0_Modal_VTF( ...
tempStruct = com_ieee8023_( ...
      config_file, 0, 0, channel_file(ifile).str, ...
     'OP.DEBUG', WINDOWS, ...
    'OP.DISPLAY_WINDOW', WINDOWS, ...
    'OP.DO_NOT_COMPUTE_COM', NO_COM, ...
     'param.P_peak', '1e-7', ...
      'param.Z_t','46.25','param.Z0','46.25',...
      'OP.pkg_len_select','3',...
          ' param.num_ui_RXFF_noise','1024',...
     'param.Txnskew','1.5e-12',...
     'param.TX_modal_ERL_spec', '[ 100 100 100 ]', ...
     'param.RX_modal_ERL_spec', ERL_modal.str ...
       );


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     23

# S-Parameter Stop Frequency Impact on COM and ERL

## Page 1

S-Parameter Stop Frequency Impact on COM and ERL



Richard Mellitz, Samtec


 Comment Reference# 47


 IEEE P802.3dj Task Force Interim January 2025, Phoenix, AZ





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Supporters

❑Steve Sekel, Wilder Technologies
❑Ray Schmelzer, Wilder Technologies





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Purpose

❑Evaluate the impact of s-parameter frequency range on COM and
  ERL computations





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Process

❑Compute COM for a collection of posted s-parameter channel files
    • COM 4.8beta2 was modified to limit s-parameters stop frequency using a
     parameter “flim”
❑Since this is an existence proof, only C2M channels were used
❑Channels were used where s-parameter channels stop frequency
  were greater than or equal to 100 GHz
    • C2M Configuration parameter were based .3dj D1.3
❑Compute COM using flim set to 67, 80, 85, 90, and greater than 100
  GHz
❑Compute delta COM and delta ERL
    • COM = COM(flim >100 GHz) – COM(flim)
    • ERL = COM(ERL > 100 GHz) – ERL(flim)


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

COM setup




                          Package B                      Package A
                               (Hi Radix)       Channels      (Low Radix)
                         45 mm                          4,10 mm


 ❑Since this is an existence proof, only the above configuration was
    utilized
     • Many more are possible
❑COM Parameters taken from d1.3 Annex 176D.6.2 (COM reference
   model)
❑COM configurtaion follows


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

COM Configuration Spreadsheet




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



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

COM Package Configuration Spreadsheet



                                                                      .START                       PKG_HiR_CLASSB
                                                                   Parameter                              Setting                           Units
                                                                 C_d               [0.4e-4 0.9e-4 1.1e-4 ;0.4e-4 0.9e-4 1.1e-4 ]         nF
                                                                              L_s                      [0.13 0.15 0.14; 0.13 0.15 0.14 ]             nH
                                                                 C_b                              [0.3e-4 0.3e-4 ]                     nF
                                                                 R_d                                         [ 46.25 46.25 ]               Ohm
                                                             package_tl_gamma0
                                                                                                                                                   [ 0.0005 0.00065 0.000293 ]
                                                                   _a1_a2
                                                                       package_tl_tau                        0.006141                  ns/mm
                                                                   package_Z_c                [87.5 87.5 ; 95 95 ; 100 100; 78 78]         Ohm
                                                                      z_p (TX)           [ 45 45 45 45 ; 2 2 2 2; 1.3 1.3 1.3 1.3 ; 1.5 1.5 1.5 1.5  ]  mm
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
                                                                       package_tl_tau                        0.006141                  ns/mm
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

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

Channel Contribution List (220 Channels)

❑akinwale_3df_01_2307
❑gore_3dj_elec_02_231026a
❑kareti_3dj_02_2309
❑kareti_3dj_elec_02_240111
❑rabinovich_3dj_01_230116
❑weaver_3dj_elec_02_230831
❑Mated Test Fixture (MTF, January 2025) from Steve Sekel





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

Snapshot: COM and ERL vs. flim

                                        ❑Setting stop frequency
                                                       (flim) to 67 GHz seems to
                                         have a big impact on
                              COM and ERL
                                        ❑Setting flim to 80 GHz
                                         does not appear to be
                                              high enough to
                                                      significantly limit COM
                                        ❑Details follow





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

COM vs. Stop Frequency (flim)
                                       ❑COM may be up to 0.75
                                                             dB when the stop
                                                                       frequency (flim) is set to
                                                                67 GHz
 67 GHz              80 GHz           85 GHz            90 GHz    ❑COM may be up to 0.5
                                                             dB when the stop
                                                                       frequency (flim) is set to
                                                                80 GHz
                                       ❑COM may be up to
                                                                       0.045 dB when the stop
                                                                       frequency (flim) is set to
                                                                85 GHz
                                       ❑COM may be up to 0.02
                                                             dB when the stop
                                                                       frequency (flim) is set to
                                                                90 GHz
                                                     ❑Next: consider when
                                                COM is between 2.5 dB
                                                                and 4 dB
                                     Note y-axis scale is different


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

ERL vs. Stop Frequency (flim)
                                        ❑ERL may be up to 6
                                                  dB when the stop
                                                           frequency (flim) is
                                                                  set to 67 GHz
 67 GHz              80 GHz           85 GHz            90 GHz    ❑ERL may be up to
                                                                0.8 dB when the
                                                             stop frequency (flim)
                                                                                       is set to 80 GHz or 85
                                                 GHz
                                        ❑ERL may be up to
                                                                0.4 dB when the
                                                             stop frequency (flim)
                                                                                       is set to 90 GHz
                                               ❑Next: consider when
                                        COM is between 2.5
                                                  dB and 4 dB
                                     Note y-axis scale is different

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

ERL for COM between 2.5 dB and 4.0 dB

                        ❑ERL range is reduced to +3/-0.1 dB
                            when the stop frequency (flim) is set
                                    to 67 GHz
                    ❑COM range is reduced to +0.3/-0.1
                             dB when the stop frequency (flim) is
                                      set to 67 GHz
                         ❑Recommend: Go back to specifying
                                ERL on if COM is less than 4 dB only.
                       ❑Maybe COM is not important if
                                  channel is around 3 dB of COM.
                                                     • More work required to prove this


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

Positive and negative COM

❑Positive COM means the actual (full bandwidth) COM would be
  lower
    • From a channel perspective, this means the channel has extra margin
    • From a Rx compliance test perspective, this means the Rx needs to tolerate
      less noise and potential a for false Rx mission pass
❑Negative COM means the actual (full bandwidth) COM would be
  higher
    • From a channel perspective, this means the channel has negative margin
    • From a Rx compliance test perspective, this means the Rx needs to tolerate
    more noise and a potential for false mission Rx fail





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Options
 ❑Option A: Allow stop frequency = 67 GHz (no change) but account for HF
     differences in COM, ERL, and Rx testing.
        •  If, after specified filtering, significant power exists above the stop frequency or the stop
        frequency is near a local resonance or anti-resonance, differences in COM and ERL are to be
        accounted for.
        • Pro: Allows existing instrumentation
        • Con: no standard way to determine how to “account”
 ❑Option B: Require S-parameter stop frequency of 100 GHz
        • Pro: Not hard to do in simulation
        • Con: Hard on equipment requirements
 ❑Option C: Require Rx Device to ignore bandwidth above 67 GHz
        • Pro: Easy on equipment requirements
        • Con: Not practical for Rx devices
 ❑Option D: Require stop frequency = 85 GHz
        • Pro: little COM or ERL impact
        • Con: Still hard on instrument requirements


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Summary

❑67 GHz Stop frequency can impact COM and ERL results
❑Recommend: Option D
    • Increase stop frequency to 85 GHz
    • Minimal impact on COM (< 0.05 dB) and ERL (< 0.3 dB)
❑Recommend specifying ERL only when COM is < 4.0 dB





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     15

## Page 16

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

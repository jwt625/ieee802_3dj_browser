# Transmit Quality Metric Approach for Coherent Specifications

## Page 1

Transmit Quality Metric approach for Coherent Specifications

Supporting Contribution for D1.0 comment 384



Eric Maniloff, Lukas Jakober, Ian Betty – Ciena



IEEE P802.3dj




May 2024, Annapolis, MD





                                                                                                                 IEEE 802.3dj

## Page 2

What do we mean by a TQM?


• A normative measure of transmitter induced performance penalty in dB relative to an ideal
  transmitter = TQM
      •  Tx only RSNR Penalty (TQM) determined using a captured DUT Tx output waveform and a Reference Rx.
       Proposal is developed in this contribution.

• TQM is NOT intended as a replacement for individual parametric specifications
      •  Parametric specifications (worst-case values) are necessary for Rx design

• TQM IS intended to bound the overall transmit performance
      •  Allowing all Tx parameters to be at worst case values would be unrealistic and prohibitive on ROSNR
              •  Today our coherent ROSNR specifications assume this DOES NOT take place; however, the overall transmit performance
           bound is not specified. This is a hole in our methodology.
      •  A compliant Tx would require meeting both parametric and TQM specifications

• Adopting a TQM may allow the relaxation of some individual parametric specifications





                     Copyright © 2024 OIF
                                                                                                         2
                     oif20XX.nnn.vv                                                                                                                                                                   2
                                                                                                               IEEE P802.3dj

## Page 3

Background Primer on Methodology for Modem
Performance Measurement Analysis





                                                                                                       IEEE P802.3dj

## Page 4

Analysis Methodology: ESNR and ESNRref


      •  For a basic modem Tx to Rx fiber connection over a         •  The noise tolerance of a communication system is
       patch-cord with optional ASE noise loading:              determined by the minimum required ESNR at the
                              ASE Noise                   FEC input, ESNRref. Under AWGN conditions,
                                                        ESNRref is only a function of the modulation format
                                                 and the maximum BER tolerated by the FEC. E.g.                   Tx                  Rx
                                                                                                    •  400ZR, 16QAM
       the signal-to-noise ratio at the FEC input (ESNR) may be           •  CFEC, 1.25E-2 BER
       described assuming a noise model which includes signal        FEC threshold
       loss/conversion ahead of noise addition:                                                                                                    •  RS+BCH 1.1E-2 BER
                                                      FEC thresholdTx/Line/Rx
mathematical                      ESNR
Reduction model- Not Physical                           𝐸𝐶!"#$!%&    ⋅𝑆                               𝐸𝑆𝑁𝑅=
                                                        𝑁'($ + 𝑁!"#$!
                                                    𝐸𝐶!"#$!%&
                                  =                                                                  400ZR ESNRref                                                  𝑁𝑆𝑅'($ + 𝑁𝑆𝑅!"#$!
                                                                     = 13.55 dB

               Where:

                           •   𝐸𝐶!"#$!: Eye-closure term, representing signal     •   𝑁𝑆𝑅%&$: ASE noise-to-signal ratio
                         loss                                                             •   𝑁𝑆𝑅!"#$!: Modem implementation noise-to-signal ratio           400ZR BERthresh
                           •    𝑆: Signal power                                                                                                      = 1.25E-2
                           •    𝑁%&$: ASE noise power
                           •   𝑁!"#$!: Modem implementation noise power


                     Copyright © 2024 OIF
                                                                                                         4
                     oif20XX.nnn.vv                                                                                                                                                                   4
                                                                                                              IEEE P802.3dj

## Page 5

Analysis Methodology:             DRSNR                     RSNRase, RSNRth,


•  The (optical) SNRase at the modem input is defined as                  •   For an ideal modem (𝑁𝑆𝑅!"#$!= 0 and
                           𝑆      1                           𝐸𝐶!"#$!= 1), the theoretical RSNR, RSNRth, is equal to the                 𝑆𝑁𝑅'($ =   =
                             𝑁'($   𝑁𝑆𝑅'($                             reference ESNR:
•   Furthermore, the performance of an implementation can be
   characterized by its Required SNRase (RSNRase) at the modem                                      %&     %&
                                                                 𝑅𝑆𝑁𝑅+, =  1 ⋅𝐸𝑆𝑁𝑅)$*  −0  = 𝐸𝑆𝑁𝑅)$*    input
                             𝑆      1
                  𝑅𝑆𝑁𝑅'($ =   =•   where:                           )𝑁'($   𝑁𝑆𝑅'($
                                                                                            •   For typical modem implementations,          •     !𝑁!"# : Maximum ASE noise that can be added before the BER FEC
            threshold is reached.                                                        𝑅𝑆𝑁𝑅'($ > 𝑅𝑆𝑁𝑅+,
          •   𝑁𝑆𝑅!"#: Maximum ASE noise-to-signal ratio                                    •   Therefore, the quality of a modem may be quantified by the
•  RSNRase may be measured or can be calculated analytically       RSNR Penalty, ΔRSNRmodem, due to modem implementation
   based on ESNRref :                                                 noise and modem eye-closure:


                        𝐸𝐶!"#$!%&                                 Δ𝑅𝑆𝑁𝑅!"#$! = 𝑅𝑆𝑁𝑅'($(𝐸𝐶!"#$!, 𝑁𝑆𝑅!"#$!)/𝑅𝑆𝑁𝑅+,
          𝐸𝑆𝑁𝑅)$* =
                    𝑁𝑆𝑅'($ + 𝑁𝑆𝑅!"#$!
                                      %&
        𝑁𝑆𝑅'($ = 𝐸𝐶!"#$! ⋅𝐸𝑆𝑁𝑅)$*   −𝑁𝑆𝑅!"#$!                     •  The analytical calculation of RSNRase is only feasible if eye-
                                                                        closure and implementation noise are known. These values
                                                              can be estimated via a noise loading experiment.                                                     %&                                      %&
     𝑅𝑆𝑁𝑅'($ =  𝐸𝐶!"#$! ⋅𝐸𝑆𝑁𝑅)$*   −𝑁𝑆𝑅!"#$!



                                                                                                     5
                                                                                                                                                                                                          5
                                                                                                       IEEE P802.3dj

## Page 6

Analysis Methodology: Experimental noise loading determination of ECmodem, NSRmodem,
and DRSNRmodem


 •  The noise loading experiment assumes the previously
    defined relationship between ESNR and SNRase:
                       𝐸𝐶!"#$!%&
         𝐸𝑆𝑁𝑅=
                    𝑁𝑆𝑅'($ + 𝑁𝑆𝑅!"#$!
                               1
             =
                   𝐸𝐶!"#$!(𝑁𝑆𝑅'($+𝑁𝑆𝑅!"#$!)

         𝐸𝑁𝑆𝑅= 𝐸𝐶!"#$!(𝑁𝑆𝑅'($+𝑁𝑆𝑅!"#$!)
            = 𝐸𝐶!"#$!𝑁𝑆𝑅'($ + 𝐸𝐶!"#$!𝑁𝑆𝑅!"#$!                                                                       3.  Calculate the 1st order MMSE fit (slope 𝑎 and            = 𝑎⋅𝑁𝑆𝑅'($ + 𝑏
                                                                             offset 𝑏) in the vicinity of the FEC threshold over
 •  The experiment is conducted as follows:                         the range where the measured ENSR vs. NSRase
                                                                         relationship is linear. Then      1.  Increment the ASE noise level at the modem
          input in steps and measure SNRase as well as its                      𝐸𝐶!"#$!:    = 𝑎
         corresponding BER at the FEC input for each                       𝑁𝑆𝑅!"#$!9    = 𝑏/ 𝐸𝐶!"#$!:
          step.


            &                    -                         .  ↔{𝐵𝐸𝑅&  , 𝐵𝐸𝑅-  , … , 𝐵𝐸𝑅(.)}            4.  The estimated RSNRase and the DRSNRmodem     𝑆𝑁𝑅'($                            , 𝑆𝑁𝑅'($                                              , … , 𝑆𝑁𝑅'($
                                                  may be calculated as follows:

                                                                                                                              %&
      1. Use the known ESNR(BER) relationship (slide 4)                                                                     𝑅𝑆𝑁𝑅'($9   =  𝐸𝐶!"#$!:      ⋅𝐸𝑆𝑁𝑅)$* %& −9𝑁𝑆𝑅!"#$!                                          '
        and calculate all 𝐸𝑁𝑆𝑅(') and 𝑁𝑆𝑅)*+ points
                                                               Δ𝑅𝑆𝑁𝑅!"#$! = 𝑅𝑆𝑁𝑅'($/𝑅𝑆𝑁𝑅+,9  6                                                  6
                                                                                                       IEEE P802.3dj

## Page 7

Analysis Methodology: Example of RSNR Penalty in dB and
Modem Impairment Allocation

                                                Definitions:
                                                                    •  RSNRase: Required signal-to-noise ratio to
                                                 achieve the required post-FEC Frame Error Ratio.                          RSNRase
             RSNRth            RSNR Margin                         •  RSNRth: Theoretically required signal-to-noise
                                                               ratio given an ideal modem.

      RSNR Penalty                                                                    • RSNR Penalty: Difference between RSNRase and
                                           RSNRth in dB
                                                                    • RSNR Margin: Difference between the actual
                                              SNRase and RSNR in dB


                                                                    • The combined modem implementation penalty so
                                                               far defined as NSRmodem and ECmodem, is a
                                                        function of Tx and Rx implementations,


                                                            𝑁𝑆𝑅,-.+, = 𝑁𝑆𝑅/0 + 𝑁𝑆𝑅10
                                                              𝐸𝐶,-.+, = 𝐸𝐶/0 ⋅ 𝐸𝐶10

                                                                                                      7
                                                                                                                                                                                                            7
                                                                                                         IEEE P802.3dj

## Page 8

Reference Rx and TQM





                                                                                                        IEEE P802.3dj

## Page 9

Introducing a Reference Rx

                                                                              •  For a TQM implementation intended to bound the•  For evaluating a Tx only RSNR Penalty TQM, a
                                                                  overall Tx performance, a Type 2 Rx is required  measurement using a Reference Rx is required.
                                                                                              •  Equalizer provides realistic compensation of Tx
                                                                                   distortion vs. Tx noise.
                                  (Virtual) Loaded          +                      •  Appropriate Rx clock recovery and carrier recovery
                      ASE Noise                                 bandwidths for the signal defined       Signal Capture
                                                                                              • OE front must be characterized and its
                                                               implementation penalty (SNRref,rx, ECref,rx) must                                                 Reference
       Tx                                               be calibrated.                                            Rx
                                                                              •  Applying the analysis methodology developed in
        SNRtx                                            SNRref,rx
                   Using Signal Capture, virtual noise                        the previous Section on the collected data from         ECtx     loading is performed. This requires only    ECref,rx
                  a single Tx output capture.                             the Reference Rx measurement we can extract,

                                                                         𝑁𝑆𝑅234,1+6 = 𝑁𝑆𝑅/0 + 𝑁𝑆𝑅1+6,10
• Two classes of Reference Rx can be considered:                                                                             𝐸𝐶234,1+6 = 𝐸𝐶/0 ⋅ 𝐸𝐶1+6,10
       •  Type 1 - Golden Rx: Unrealistic complexity, able to
        fully-compensate Tx impairments. See 4x4MIMO in [1]       where NSRmodemàNSRDUT,ref and ECmodemàECDUT,ref
       •  Type 2 - Typical Rx: Representative of a typical
       performance. See 2x2MIMO in [1]                        Note: NSRtx and NSRref,rx are often defined, spec’d, or referred to in
                                                                    terms of their inverse, SNRtx and SNRref,rx, respectively. SNR is
                                                                                     typically preferred when dB units are used to avoid the negative
                                                                                sign.
    [1] Q. Fan et al, ITU-T WD06-33, Berlin                                                                 9
                                                                                                                                                                                                                 9
                                                                                                              IEEE P802.3dj

## Page 10

Analysis Methodology: Tx only RSNR Penalty Extraction


 • Based on the measurements using the reference Rx and with virtual noise
   loading (SNRvase) and the Reference Rx calibration data, the Tx only
  RSNR Penalty, DRSNRtx, can be therefore be calculated:
                                                 89                                     89
         𝑅𝑆𝑁𝑅7)*+ =   𝐸𝐶/0 ⋅𝐸𝑆𝑁𝑅1+6   −𝑁𝑆𝑅/0

             𝚫𝑹𝑺𝑵𝑹𝒕𝒙= 𝑹𝑺𝑵𝑹𝒗𝒂𝒔𝒆/𝑹𝑺𝑵𝑹𝒕𝒉

 • Where:

     +         𝑁𝑆𝑅/0 = 𝑁𝑆𝑅234,1+6 − 𝑁𝑆𝑅1+6,10
         -          𝐸𝐶/0 = 𝐸𝐶234,1+6/𝐸𝐶1+6,10





               Copyright © 2024 OIF
                                                                                                  10
               oif20XX.nnn.vv                                                                                                                                                               10
                                                                                                      IEEE P802.3dj

## Page 11

Conclusion: TQM Proposal


                                                                                                                  (Virtual) Loaded
• Define a normative Reference Rx                   Signal Capture        ASE Noise
  (Type 2) which will provide:
     • Pre-FEC BER                                                                                   Reference
                                              Tx
     • SNR at the FEC input (aka ESNR)                                                   Rx
                                                                    SNRtx                                         SNRref,rx     •  SNRref,rx, ECref,rx
                                                                           ECtx                                               ECref,rx

                                                                                      Using Signal Capture, virtual noise loading is performed.
                                                                                              This requires only a single Tx output capture.• Conduct (virtual) noise loading
  experiment using a captured DUT Tx
  output waveform and a Reference Rx       • Our proposal is to capture in 802.3dj
  to extract:                                  coherent clauses:
     • Tx only RSNR penalty, DRSNRtx, in dB.                • TQM = DRSNRtx = Tx only RSNR penalty
     •  SNRtx, ECtx                                                     in dB (normative with a maximum spec)
                                                                                  •  SNRtx, ECtx in dB (informative)





                 Copyright © 2024 OIF
                 oif20XX.nnn.vv                                                                                                                                                               11
                                                                                                         IEEE P802.3dj

## Page 12

EVM & TCC

   EVM


                                      EVM provides a measure of SNR based on
                                                            deviations of measured symbols from
                                                                 theoretical symbols





                                           𝑃$))")
        𝐸𝑉𝑀𝑑𝐵= 10 ⋅log'(
                                   𝑃!%*
                                        TCC provides a comparison of the SNR
    TCC                                                      margin between a perfect transmitter and a
                                                               transmitter under test, as measured by a
                                                          reference receiver



 See: Q. Fan & X. Liu, TH2A.26, OFC 2024





                                                                                                                                                                                                     12
                                                                                                        IEEE P802.3dj

## Page 13

Aside: Tx only RSNR Penalty vs TCC



•  Tx only RSNR Penalty is related to TCC as         •  Comparing the noise loading component of
   follows:                                             %&    TCC to Tx only RSNR Penalty with ECtx = 1:                                              %&
                               𝐸𝐶+3 ⋅𝐸𝑆𝑁𝑅)$*   −𝑁𝑆𝑅+3                𝑅𝑆𝑁𝑅'($
                 =      Δ𝑅𝑆𝑁𝑅+3 =
                𝑅𝑆𝑁𝑅+,                                   𝑅𝑆𝑁𝑅+,                                 𝜎!"#            𝜎+,&$-#          Reference:                                                =                                  𝑅𝑁𝑆𝑅+,                                #      #         #       #     OFC2024,                 =                                                       "𝜎$%& + 𝜎'&(,'*   𝜎./. + 𝜎%
                                              %&                                               TH2a.26                               𝐸𝐶+3 ⋅𝐸𝑆𝑁𝑅)$*   −𝑁𝑆𝑅+3
                                 𝐸𝐶+3 ⋅𝑅𝑁𝑆𝑅+,                  •  Where:
                 =
                          𝑅𝑁𝑆𝑅+, −𝐸𝐶+3 ⋅𝑁𝑆𝑅+3                          •   𝜎+,- , 𝜎1#$'2-     : Theoretical noise variance at the FEC
                               𝐸𝐶+3 ⋅𝜎+,-                                 threshold
                 =
                                 𝜎+,- −𝐸𝐶+3 ⋅𝜎+3-                                    •   𝜎+3- : Tx implementation noise variance
                                                                                               •   𝜎)$*,)3-      : Reference Rx implementation noise variance
•  Assuming no eye-closure, i.e. ECtx = 1,                          •    >𝜎'($                                                                                      -   , 𝜎565-    : Maximum tolerated (virtual) ASE noise
                         -                      -                               variance at the input of the (Reference) Rx                      𝜎+,                  𝜎+,
     Δ𝑅𝑆𝑁𝑅+3 =  -     - =                                    -     -      -          -                       •   𝜎+,- = 𝜎+3- + >𝜎'($- + 𝜎)$*,)3-      : The total noise variance at                   𝜎+, −𝜎+3                               ?𝜎+3 + >𝜎'($ + 𝜎)$*,)3 ) −𝜎+3
                                                                           the FEC threshold in a (virtual) noise loading
                               𝜎+,-                     𝜎+,-                                                                     experiment is the sum of all the implementation- and          =                 =                                                      -      -
                                                                (ASE) loading noise variances.                   ?𝜎+3- + >𝜎'($- + 𝜎)$*,)3-    ) −𝜎+3-     >𝜎'($ + 𝜎)$*,)3




              Copyright © 2024 OIF
                                                                                                 13
             oif20XX.nnn.vv                                                                                                                                                               13
                                                                                                    IEEE P802.3dj

## Page 14

Thanks!





                                                                                                                                                                                                   14
                                                                                                     IEEE P802.3dj

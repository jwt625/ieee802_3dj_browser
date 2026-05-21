# Supporting presentation

## Page 1

Supporting presentation for
comments #337 & #338

Eduardo Temprana, Bernd Huebner, Tom Williams

Cisco





September 16th, 2025

P802.3dj Interim Meeting, Minneapolis, Sep 2025

## Page 2

Submitted Comments

## Page 3

Opening remarks

• A Reference Post Equalizer was proposed to compensate transmit I-Q skew and quadrature
 phase error
• The recommended 2x2 real MIMO with four T-spaced FIR filters per polarization may mask
 other transmitter impairments (crosstalk, frequency-dependent mismatch, etc.)
• Comment #338 proposes a simpler equalizer that achieves the same goal without any possible
 unwanted impairment masking

              2x2 real MIMO                       2x2 lattice + FIRs
                   (Current)                              (Proposed)





                 (Same for Y-pol)                               (Same for Y-pol)

## Page 4

Methodology

• ETCC results are generated from an analysis on real data from publicly available
 OFC 2025 Plugfest 800ZR dataset from OIF [1,2]
• Tx waveforms from seven different vendors captured with a Keysight OMA/RTO
• Processing done according to ETCC calculation in IEEE P802.3dj/D2.1, Annex
 185A (without receiver deembedding)





 [1] OIF 400ZR and 800ZR Transmitter Quality Metric Measurements White Paper OFC 2025 Plugfest,
 April 2025, Pfeifle et al. (Keysight)
 [2] Relevant data related to Transmitter Quality Metric development and validation

## Page 5

Data processing flow



                                        RTO Data


                                                                    Noise
                                                                    Loading


                                   DSP             DSP


                                                                    Ref.
                                                   BER



                                                   ETCC

## Page 6

ETCC DSP pipeline

                                                            4th-power FFT


                                                           Bessel Thomson w/ 0.55*BR BW
                                                                                                     s.p.s.
                                                  1.8                     Root-raised cosine w/ 0.1 roll-off


                                                     Power clock tone per polarization               DSP

                                                               31-tap T-spaced 2x2 CMA/RDE/LMS


                                                            4th-power w/ inner & outer symbols
                                                                                                    s.p.s.
                 1
                                                                 5-tap T-spaced 2x2 real MIMO per pol.


                                                           Optimized thresholds

## Page 7

ETCC flow



                 BER vs.
                                         Error counting
                     SNRVASE

                ENSR vs.      Estimation of ENSR
                     NSRVASE      from BER
  ETCC
                       ECTRx        Linear fit to ENSR vs.
                     NSRTRx      NSRVASE curve

                       ECTx      Deembed using known
                     NSRTx       ECRx, NSRRx

                   ΔRSNRTx
                  ETCC

## Page 8

Comment 337. Reference Equalizer Taps

                                                            4th-power FFT


                                                           Bessel Thomson w/ 0.55*BR BW
                                                                                                     s.p.s.
                                                  1.8                     Root-raised cosine w/ 0.1 roll-off


                                                     Power clock tone per polarization               DSP

                                                          N-tap T-spaced 2x2 CMA/RDE/LMS


                                                            4th-power w/ inner & outer symbols
                                                                                                    s.p.s.
                 1                     5-tap T-spaced 2x2 real MIMO per pol.


                                                           Optimized thresholds

## Page 9

Comment 337. Reference Equalizer Taps

## Page 10

Comment 338. Post Reference Equalizer Implementation

                                                            4th-power FFT


                                                           Bessel Thomson w/ 0.55*BR BW
                                                                                                     s.p.s.
                                                  1.8                     Root-raised cosine w/ 0.1 roll-off


                                                     Power clock tone per polarization               DSP

                                                               31-tap T-spaced 2x2 CMA/RDE/LMS


                                                            4th-power w/ inner & outer symbols
                                                                                                    s.p.s.
                 1                     5-tap T-spaced 2x2 real MIMO per pol.
                                                     2x2 Lattice + 2x1 5-tap T-spaced FIR per pol.

                                                           Optimized thresholds

## Page 11

Comment 338. Post Reference Equalizer Implementation

       2x2 real MIMO                2x2 lattice + FIRs
           (Current)                     (Proposed)

          XIIn         HII-X     +    XIOut                                                        XIIn           +      HI-X    XIOut
                                                                                         KIQ-X                      HIQ-X

                      HQI-X                                                       KQI-X
                                          XQIn         +      HQ-X   XQOut      XQIn      HQQ-X   +    XQOut


                   H  T-spaced 5-tap adaptive FIR

                       K   Adaptive scaler (1-tap)

## Page 12

Comment 338. Post Reference Equalizer Implementation

       2x2 real MIMO                2x2 lattice + FIRs
           (Current)                     (Proposed)

## Page 13

Thank you – questions?

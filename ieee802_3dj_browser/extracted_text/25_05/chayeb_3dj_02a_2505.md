# ETCC Analysis on OFC Plugfest Data

## Page 1

ETCC Analysis on OFC Plugfest Data
IEEE P802.3dj TM - New Orleans, LA, USA - May 2025




Ahmad El-Chayeb - Keysight Technologies
Joerg Pfeifle – Keysight Technologies

                                                                                                                                                     1

## Page 2

Agenda

                                                                                     Start
➢ETCC Background
                                                                      Estimate SNR
➢ETCC Post-Processing Draft Implementation                           noise
                                                                Demodulate
 ➢OFC2024 Plugfest Data (400ZR+)                                      Load                                                         BER(EVM)

 ➢OFC2025 Plugfest Data (400ZR)                                        loop

                                                                                                     Plot BER vs. SNR
 ➢OFC2025 Plugfest Data (800ZR)
                                                                                    Convert to ENSR vs. NSR
 ➢Summary and Remarks
                                                                                  Perform linear fit to points
                                                                                                  within a limited BER range
 ➢Areas for Further Study
                                                                                           Evaluate ETCC




                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data                                                  2

## Page 3

ETCC Background


 • Methodology for extended transmitter constellation
  closure (ETCC) as a coherent transmitter quality
  metric (TQM) has been outlined in several
  contributions in OIF, IEEE and ITU

 • It comprises a single waveform capture from a
   transmitter under test using a reference receiver

 • The reference receiver post-processing comprises
   virtual noise loading, signal demodulation and
  analysis for each virtual noise level and a fitting
  procedure from which the ETCC value is determined

                                                        IEEE P802.3dj D1.5 – Annex 185A
                                                                                                                                                       3
                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 4

ETCC Post-Processing Draft Implementation

                        Skipped here, instead use the SNR loaded
            Start          using Matlab AWGN-function for the x-axis
                                                                   FEC limit
                       Leverage previous “EVM script” (latest version       Estimate SNR
                           oif2018.391.04), more filter taps, no noise loading noise                             Alternative: stream into OMA software       Demodulate
 Load      BER(EVM)                         Estimate BER from EVM per polarization and
                         then take arithmetic average for combined BER           loop
          Plot BER vs. SNR                                           FEC limit

     Convert to ENSR vs. NSR

     Perform linear fit to points                                First guesstimate for good BER range: 1e-3 – 5e-7     within a limited BER range
          Evaluate ETCC     So far w/o intrinsic receiver noise calibration.


                                                                                                                                                       4
                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 5

OFC2024 Plugfest Data (400ZR+) Compared to fan_3dj_02a_2407

                                    Demod with EVM script (oif2018.391.04),
                                                                                                 Available to OIF                                                      settings see slide 11         From fan_3dj_02a_2407.pdf                                                                         members or
                                                                                          through
                                                                                           Keysight
                                                                          3.4 dB

                                                                    Demod fails for                                                                                    6.8 dB
                                                                              3 Tx waveforms

                                                                            Tx G
                                                                                                                                                     Font color to                                                                            Tx F
                                                                            Tx A    compare with                                                                                                                                                fan_3dj_02a_2407
                                                                            Tx D


4 Tx show similar behavior up to ~30 dB virtual SNR

                                                                                                                                                          5
                                                            IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 6

OFC2024 Plugfest Data (400ZR+) Compared to fan_3dj_02a_2407 – Continued

                                        Demod with OMA software,
                                                            settings see slide 11        From fan_3dj_02a_2407.pdf


                                                                         3.4 dB

                                                                                  6.8 dB



                                                                                                Tx G
                                                                                                Tx E
                                                                                                Tx B
                                                                                                Tx C     Font color to                                                                                                Tx F                                                                                                Tx A     compare with                                                                                                                                             fan_3dj_02a_2407

                                                                                                Tx D


 Very similar behavior up to ~30 dB virtual SNR

                                                                                                                                                       6
                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 7

Preliminary OFC2024 Plugfest ETCC Results Compared to kota_3dj_02_2407


                  Vendor          A    B    C    D     E     F    G
                  Rx1                  1.5     2.7     3.4     1.3     2.6     3.0     2.6
 oif2024.430.01        Rx2                  1.1     2.2     3.2     0.9     2.2     2.5     2.2
                  Rx3                  1.3     2.9     3.4     1.3     2.5     2.9     3.2
                  Rx4                  1.1     2.4     2.9     1.0     2.1     2.6     2.7
              EVM script demod     1.5       -           -        1.6       -        2.4     2.6
 This contribution:
              OMA SW demod      1.5     2.0     3.0     1.7     2.8     2.4     2.7


 Similar trends!
 Methodology seems to be useful in principle
 Need consensus on detailed reference receiver post-processing




                                                                                                                                                       7
                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 8

OFC2025 Plugfest Data (400ZR)

            Demod with EVM script (oif2018.391.04),           Demod with OMA software,
                 settings see slide 11                                      settings see slide 11





Demod converges
for 7 of 10 Tx

                                                                                                                                                                8
                                                                  IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 9

OFC2025 Plugfest Data (800ZR)
                                                                                                                        All data points
                                                                                                         within BER range
         Demod with EVM script (oif2018.391.04),          Demod with OMA software,    that is excluded
              settings see slide 11                                     settings see slide 11         from fitting





Demod converges
only for one Tx

                                                                                                                                                                9
                                                                  IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 10

Preliminary OFC2025 Plugfest ETCC Results




                  Vendor        A   B   C   D   E    F   G   H        I     J
              EVM script demod  2.3   3.0   2.5   2.3     -        -      2.6   2.3   2.6     -
 400ZR          OMA SW demod    2.3   2.9   2.3   2.3   2.7   2.6   2.7   2.3   2.6   2.9

                  Vendor        K    L   M    N   O    P    Q    R
 800ZR          EVM script demod   -       1.8      -         -         -         -         -         -
             OMA SW demod   NaN   2.1    2.5    2.4   NaN  NA    2.2    2.3

                                               Legend:
                                                                                 -      Demodulation failed
                                        NaN   Fitting procedure failed
                                       NA   Module missed during measurement session

                                                                                                                                                      10
                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 11

Demodulator Settings


 • EVM script (oif2018.391.04)                           • OMA software demod:
  • Changes compared to OIF-400ZR-03.0 Appendix C:          • Pre-processing algorithms:
                                                                                               •  Transmitter Phase Response Equalizer (used for 800ZR only)    • OSNR = Inf (no noise loading for EQ training)
                                                                                                •  PolStokesAlign    • numTaps = 45
                                                                                                • Frequency Offset Compensation    •  receiveFilter = ‘RootRaisedCosine’
    •  receiveBT = 0.2                                                                        • Custom IQ demodulator
                                                                                                •  Constellation: 16QAM
                                                                                               •  Result Length: 1000 Symbols • EVM script (oif2018.391.04) available to
                                                                                                • Measurement Filter: Root Raised Cosine  OIF members or through Keysight
                                                                                                • Reference Filter: Raised Cosine
                                                                                                •  Alpha/BT: 0.2
 These settings are also described in OFC-2025-                                                                                                •  Filter Length: 45
 TQM-White-Paper-4_17.pdf available via:                                                                                                • Convergence: 5E-07
 https://www.oiforum.com/wp-content/uploads/OFC-                                                                                                • Frequency Estimation: Normal
 2025-TQM-White-Paper-4_17.pdf


                                                                                                                                                      11
                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 12

Summary and Remarks


 • Draft implementation of ETCC reference receiver post-processing flow with T&M toolsets
   delivers qualitatively comparable results to fan_3dj_02a_2407 and kota_3dj_02_2407

 • Reference receiver post-processing needs to be defined with high-level of detail to ensure
  consistent results across different implementations

 • Need close collaboration between transceiver and test equipment vendors – suggested
  main areas “for further study” see next slide





                                                                                                                                                      12
                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 13

ETCC Post-Processing Draft Implementation

                        Skipped here, instead use the SNR loaded
            Start          using Matlab AWGN-function for the x-axis                                                   estimation            FEC limit               FFS                       Leverage previous “EVM script” (latestSNRaseversion       Estimate SNR
                           oif2018.391.04), more filter taps, no noise loading noise                             Alternative: stream into OMA software       Demodulate              Demod.         FFS Load                          Digital      BER(EVM)                                          counting                         Estimate BER from EVM per polarizationbitand                                                 vs.                         then take arithmetic averageFFSforestcombined BER           loop                      BER
          Plot BER vs. SNR                                           FEC limit

     Convert to ENSR vs. NSR

     Perform linear fit to points                                First guesstimate for good BER range: 1e-3 – 5e-7     within a limited BER range    FFSrange                                     Fit
          Evaluate ETCC     So far w/o intrinsic receiver noise calibration.                      FFS!


                                                                                                                                                      13
                                                         IEEE P802.3dj - May 2025 - ETCC Analysis on OFC Plugfest Data

## Page 14

Thank you





                                                                                                                                                    14

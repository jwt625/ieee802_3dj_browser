# Transmitter Optimization, TDECQ and Inter-op

## Page 1

TRANSMITTER OPTIMIZATION, TDECQ
  AND INTER-OP
       MARK KIMBER, DOMINIK SZYMANSKI, MATT PRIOR, ED FRLAN - 24 FEB 2025





1   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 2

Overview

      •  TDECQ and what it measures
      •  Simulations
               •  Impact of TDECQ on BER Sensitivity and BER Floor
      •  Measurements
               •   Single mode measurements
               •  Multimode measurement with FEC bins
      •  Interpretation of results – SNR and Distortion
      •  Recommendations for managing transmitter performance
      •  Proposed Specification Changes

       Note: This presentation deals with equalization and distortion at the transmitter. A mixture of TDECQ
        (simulation – 500 m NDSF) and TECQ (measured data) are used but the focus is on equalization and
        distortion and not on dispersion.


2   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 3

TDECQ and what it measures

      •  TDECQ is a measure of eye closure
      •  TDECQ measures the impact of the transmitter on receiver sensitivity at the SER level
      •  The transmitter impact on receiver sensitivity is due to:
             • Unequalizable frequency response and distortion components
             • Receiver noise amplification cause by the receiver having to equalize the transmitter
      •   It is NOT a direct measure of the BER floor and not intended to give any indication of
       performance at any other BER other than the specified SER
      •  Can we use TDECQ to infer a better indication of transmitter performance?





3   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 4

TDECQ and what it measures




                                                                                                                  This is what TDECQ is defined
                                                                                                                  to fundamentally measure




                                                                   TDECQ Impact

  Can TDECQ tell us anything
  about this area?





      Assumption : TDECQ only shifts the Rx sensitivity curve and the slope is unchanged – IDEAL SCENARIO

4   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 5

Typical LPO System





          SERDES/DSP                                                                               TIA                                    Host Port                            Modulator                                            Host Port       SERDES/DSP             (TxFIR Taps)                                                                                   (with AGC)                                                                        500 m                                           CTLE + AGC +
                                                                   NDSF                                                         Driver
           Frequency response                        Frequency response     Frequency response                  Frequency response                           Input termination
                                                             Distortion                 Distortion                            Noise                                           - Frequency response
                                                                        RIN                                      Distortion                               CTLE Stage
                                                                                                                                                                            - Frequency response
                                                                                                                                                                            - Distortion
                                                                                                                             VGA Stage
                                                                                                                                                                            - Frequency response
                                                                                                                                                                            - Distortion
                                                                                                                              ADC
                                                                                                                                                                            - Frequency response
                                                                                                                                                                            - Quantization noise
                                                                                                                                                                            - Linearity





5   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 6

Simulation Setup
                                                                                 PRBS15Q
                                                                                     60 frames
                                                                                                   1,966,020 symbols
                                                                                                  Gray Coded
                                             Port fully equalized to here
                                                       (before AGC)

                                  OIF                                                                                 OIF                                                                                                               SERDES/DSP          SERDES/DSP           Ideal 13 dB                                                               TIA                 Ideal 13 dB                                                                  Modulator                                                               (3 pre, 18 post,             (TxFIR Taps)          Host Port                                                                 (with AGC)           Host Port                                                                        500 m                                        6dB CTLE +                                                                 1 DFE)
                                                                   NDSF                                       AGC + Driver
          20 GHz Bessel BW                        40 GHz Bessel BW        Case 1: Ideal Linear 35 GHz Bessel       0.7 A/W Responsivity                    20 GHz Bessel BW
          1 Vppd Output Swing                                                   1 Vppd Output Swing      Case 2: 35 GHz Bessel MZM          30 GHz Bessel BW                            5.5 ENOB
          6 tap TxFIR (3 pre)                                                       -40 dB xtalk           No RIN                             11pA/rtHz noise                            0.5V FSRange                                                         LF cut 100 kHz                                                                                                          -40 dB xtalk                           20 mUI Jrms                                               No THD                                                                                                            LF cut 50 kHz
                                                                                          No THD
                             TP1a measurement point     Driver AGC used
                                                                             to keep driver           TP2 measurement point                                 (6dB CTLE + 5 tap FFE)
                                                                        output constant                   (5 tap FFE)

 Taps{1} = [-0.019 0.065 -0.252 0.438 -0.217 0.009]; % Over equalized Taps{2} = [-0.019 0.065 -0.232 0.478 -0.197 0.009]; %                        Case 1: Fully linear system
 Taps{3} = [-0.019 0.065 -0.212 0.518 -0.177 0.009]; %                                                            Case 2: Non-linearity introduced by MZM Taps{4} = [-0.019 0.065 -0.192 0.558 -0.157 0.009]; % Fully equalized
 Taps{5} = [-0.019 0.065 -0.172 0.598 -0.137 0.009]; %                                                                                    (only non-linearity in link)
 Taps{6} = [-0.019 0.065 -0.152 0.638 -0.117 0.009]; %
 Taps{7} = [-0.019 0.065 -0.132 0.678 -0.097 0.009]; % Under equalized



6   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 7

TP1a Eye Diagrams




EYE
                                                                                                                                   Does not include the
                                                                                                                            6dB CTLE equalizerRAW





EYE
EQUALIZED


         Taps 1 – Over Equalized                      Taps 2                             Taps 3                 Taps 4 – Host Port Fully Equalized
                                   Measured at TP1a before AGC
    7   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 8

TP1a Eye Diagrams (2)




EYE
                                                                                                                                   Does not include the
                                                                                                                            6dB CTLE equalizerRAW





EYE
EQUALIZED


                 Taps 5                             Taps 6                     Taps 7 – Under Equalized
                                   Measured at TP1a before AGC
    8   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 9

TP2 Eye Diagrams – Ideal Linear Modulator (1)




EYE
RAW





EYE
EQUALIZED


            Taps 1 – Over Equalized                       Taps 2                               Taps 3                   Taps 4 – Host Port Fully Equalized
                                                                                       Best visually optimized Tx

    9   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 10

TP2 Eye Diagrams – Ideal Linear Modulator (2)




EYE
RAW





EYE
EQUALIZED


                    Taps 5                               Taps 6                       Taps 7 – Under Equalized



    10   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 11

Simulation Results – Ideal Linear Modulator


                                                                                                                              Best raw
                                                                                                                          eye visually





                                                                                                                                            Over EQ                               Under EQ




                                                                                                                             Best raw
                                                                                                                         eye visually





                                                                                                                                            Over EQ                            Under EQ


                                                                                                                 BER(Q) is estimated BER from Q


11   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 12

TP2 Eye Diagrams – MZM Modulator 3dB ER (1)




EYE
RAW





EYE
EQUALIZED


            Taps 1 – Over Equalized                       Taps 2                               Taps 3                   Taps 4 – Host Port Fully Equalized
                                                                                       Best visually optimized Tx

    12   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 13

TP2 Eye Diagrams – MZM Modulator 3dB ER (2)




EYE
RAW





EYE
EQUALIZED


                    Taps 5                               Taps 6                       Taps 7 – Under Equalized



    13   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 14

Simulation Results – MZM Modulator 3dB ER


                                                                                                                              Best raw
                                                                                                                          eye visually





                                                                                                                                            Over EQ                               Under EQ




                                                                                                                             Best raw
                                                                                                                         eye visually





                                                                                                                                            Over EQ                            Under EQ


                                                                                                                 BER(Q) is estimated BER from Q


14   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 15

TP2 Eye Diagrams – MZM Modulator 4dB ER (1)




EYE
RAW





EYE
EQUALIZED


            Taps 1 – Over Equalized                       Taps 2                               Taps 3                   Taps 4 – Host Port Fully Equalized
                                                                                       Best visually optimized Tx

    15   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 16

TP2 Eye Diagrams – MZM Modulator 4dB ER (2)




EYE
RAW





EYE
EQUALIZED


                    Taps 5                               Taps 6                       Taps 7 – Under Equalized



    16   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 17

Simulation Results – MZM Modulator 4dB ER


                                                                                                                              Best raw
                                                                                                                          eye visually





                                                                                                                                            Over EQ                               Under EQ




                                                                                                                             Best raw
                                                                                                                         eye visually





                                                                                                                                            Over EQ                            Under EQ


                                                                                                                 BER(Q) is estimated BER from Q


17   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 18

TP2 Eye Diagrams – MZM Modulator 5dB ER (1)




EYE
RAW





EYE
EQUALIZED


            Taps 1 – Over Equalized                       Taps 2                               Taps 3                   Taps 4 – Host Port Fully Equalized
                                                                                       Best visually optimized Tx

    18   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 19

TP2 Eye Diagrams – MZM Modulator 5dB ER (2)




EYE
RAW





EYE
EQUALIZED


                    Taps 5                               Taps 6                       Taps 7 – Under Equalized



    19   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 20

Simulation Results – MZM Modulator 5dB ER


                                                                                                                              Best raw
                                                                                                                          eye visually





                                                                                                                                            Over EQ                               Under EQ




                                                                                                                             Best raw
                                                                                                                         eye visually





                                                                                                                                            Over EQ                            Under EQ


                                                                                                                 BER(Q) is estimated BER from Q


20   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 21

TP2 Eye Diagrams – MZM Modulator 6dB ER (1)




EYE
RAW





EYE
EQUALIZED


            Taps 1 – Over Equalized                       Taps 2                               Taps 3                   Taps 4 – Host Port Fully Equalized
                                                                                       Best visually optimized Tx

    21   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 22

TP2 Eye Diagrams – MZM Modulator 6dB ER (2)




EYE
RAW





EYE
EQUALIZED


                    Taps 5                               Taps 6                       Taps 7 – Under Equalized



    22   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 23

Simulation Results – MZM Modulator 6dB ER


                                                                                                                              Best raw
                                                                                                                          eye visually





                                                                                                                                            Over EQ                               Under EQ




                                                                                                                             Best raw
                                                                                                                         eye visually





                                                                                                                                            Over EQ                            Under EQ


                                                                                                                 BER(Q) is estimated BER from Q


23   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 24

Simulation Summary





                                                                                                      Best raw
                                                                                                   eye visually                                                                                                                                            •  BER floor is more sensitive to
                                                                                                                            distortion when Ceq < 0dB
                                                                                                                                            •   Distortion needs to be limited





24   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 25

MZM Distortion

         3 dB ER                4 dB ER                5 dB ER                6 dB ER





                                1.01138117 %                                          1.88538071 %                                                                                                 5.2479737 %
         Largest Non-linearity    -0.7511887 %                    Largest Non-linearity    -2.5820818 %                                                                              Largest Non-linearity    -8.4590574 %


                      Rule of thumb – Distortion < 3% is usually acceptable for performance
                        Indicates that ER should be kept < 4.5 dB





25   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 26

Measured using TDECQ derived parameters   Other Tx Metrics                                                                              SNR = 10*log10(Signal power/G)2
                                                                             SNDR = 10*log10((Signal power/G)2 + aver (Level variance))

                                  SNR                         Ideal Linear  3dB MZM    4dB MZM    5 dB MZM    6dB MZM
                                       Taps        TP1a        TP2
                                                1          62.5          68.7          68.7          61.7          63.1          68.4
                                                2          56          19.8          19.9          19.9          20          20.2
                                                3          20.1          19.4          19.5          19.6          19.6          19.8
                                                4          18.9          19.3          19.3          19.4          19.5          19.6
                                                5          18.9          19.3          19.3          19.4          19.5          19.7
                                                6          19.1          19.3          19.3          19.3          19.7          20
                                                7          19.9          19.2          19.3          19.4          19.6          20.4

                                  SNDR                        Ideal Linear  3dB MZM    4dB MZM    5 dB MZM    6dB MZM
                                       Taps        TP1a        TP2
                                                1           7.1           8.4           8.5           9.8           9.8          10.4
                                                2          15.5          17.6          17.6          17.7          17.8          17.8
                                                3          17.4          17.6          17.6          17.7          17.8          17.8
                                                4          17.6          17.6          17.7          17.7          17.8          17.8
                                                5          17.6          17.6          17.6          17.7          17.8          17.8
                                                6          17.6          17.6          17.6          17.7          17.8          18
                                                7          17.7          17.6          17.6          17.7          17.8          18.1

                   •  Under equalization slightly degrades Tx SNR
                        •  Only noise included in Tx side is -40dB crosstalk so degradation should be small
                   •  Increasing ER slightly increases Tx SNR
                   •  No clear correlation with BER floor performance (expected as G calculated for 2.4e-4)

26   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 27

Measurement setup



                                                                         TDECQ, Ceq measured                                                                Scope


                                     VOA
                   MZM      AWG                             (Lab Grade)

                                                                          TIA on EVB           BERT


                                                                      BER Waterfall Plots


27   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 28

TX ER = 4dB                 FIR: -0.15/1.3/-0.15 AWG=750           FIR: -0.1/1.2/-0.1 AWG=690

TDECQ IEEE 802.3cd
Bessel 4th 26.6GHz
TX ER = 4dB                                   CEQ = -0.12, TDECQ = 0.80dB                      CEQ = 0.09, TDECQ = 0.88dB
                                        FIR: -0.05/1.1/-0.05 AWG=630                FIR: 0/1/0 AWG=580
Note
AWG output swing
adjusted for different tap
settings to keep optical
ER at 4 dB as measured                                                                     CEQ = 0.84, TDECQ = 1.46dB                                             CEQ = 0.41, TDECQ = 1.07dB
on the scope for all FIR
settings.                                          FIR: 0.05/0.9/0.05 AWG=520           FIR: 0.1/0.8/0.1 AWG=470





                                                CEQ = 1.35, TDECQ = 1.99dB                        CEQ = 2.03, TDECQ = 2.77dB

28   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 29

SM Measured Performance - 1
                                                                                  ER_outer = 4 dB
     •  TDECQ and Rx Sensitivity track each other as expected
     •  Ceq and TDECQ track each other
     •  BER floor
           •  Tracks TDECQ for Ceq > 0.75 dB                                                                                                                                                                                                                                                                                                                                                                                                                                                     division           •  Fairly flat for 0.2 dB < Ceq < 0.75 dB
           •  Goes in opposite direction for Ceq < 0.25 dB                                                                                per                                                                                                                                                                    dBm
     •  BEST TDECQ = BEST Rx SENSITIVITY                                                                                                  0.5
     •  BEST TDECQ ≠ BEST BER FLOOR                                                                                             Over EQ                              Under EQ
     •  As TDECQ increases (for Ceq > 0 dB)
           •  Tx SNR is decreasing
           •  Rx equalization of the Tx results in noise
            amplification (Ceq increases)
           •  Caveat: Reasonable and smooth frequency response                                                                                                                                                                            division
                                                                                                                                                                 per            implied
     •  For Ceq < 0.5 dB, Tx SNR might be improving but signal                                                                                                                                        decade
                                                      1      phase is being distorted

                                                                                            Over EQ                              Under EQ

29   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 30

TX ER = 5dB               FIR: -0.15/1.3/-0.15 AWG=940             FIR: -0.1/1.2/-0.1 AWG=870

TDECQ IEEE 802.3cd
Bessel 4th 26.6GHz
TX ER = 5 dB                                  CEQ = -0.11, TDECQ = 1.54dB                      CEQ = 0.13 TDECQ = 1.26dB
                                        FIR: -0.05/1.1/-0.05 AWG=810                FIR: 0/1/0 AWG=750
Note
AWG output swing
adjusted for different tap
settings to keep optical
ER at 5 dB as measured                                                                     CEQ = 0.85, TDECQ = 1.48dB                                             CEQ = 0.49, TDECQ = 1.25dB
on the scope for all FIR
settings.                                          FIR: 0.05/0.9/0.05 AWG=680           FIR: 0.1/0.8/0.1 AWG=470





                                                CEQ = 1.35, TDECQ = 1.95dB                        CEQ = 2.08, TDECQ = 2.72dB

30   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 31

SM Measured Performance - 2



                                                                                                                                                                                                                division                                                                                                                                                                                                 division
                                                                              per                                                                        per
                                                                              dBm                                                                                                                                                 decade
                                                                              0.5                        1


                   Over EQ                              Under EQ                   Over EQ                              Under EQ




                •  Ceq doesn’t change with ER indicating that the frequency is not changing
                •  BER Floor is very sensitivity to ER and low Ceq indicating that the high ER has distortion
                      •  Combination of driver + MZM distortion
31   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 32

Simulation vs Measurement (Single Mode)





                            Optimum BER Floor

                                                                                                 Optimum BER Floor





              Simulated – only MZM THD                Measured (4dB case) – MZM and driver THD

    •  Good agreement with trends between simulation and measurement
    •  Both simulation and measurement indicate that Ceq ~0.3-0.5dB for best BER floor with moderate THD levels
    •  Lowest TDECQ does not align with best BER floor
    •  Transmitter should be tuned for TDECQ and Ceq limits

32   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 33

Multimode Module Measurements - 1


     Switch used to generate Tx signal and measure BER





                                                                                                           13 = Fully equalized                                     13 = Fully equalized
                                                                                                                                  host port                                                 host port                                                                                                                                                                                                                                                                                                                                                                                                                       division                                                                                                                                                                                                           division                                                                                                                                                         per
                                                                            per
                                                                            dBm                                                                                                                                                   decade
                                                                            1.0                        1
                                                                                   Over EQ                              Under EQ
                  Over EQ                              Under EQ



                        Same trend using MM optics and switch environment


33   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 34

Multimode Module Measurements - 2





                                                                        13 = Fully equalized
                                                                                         host port                                                                                                                                                                                                                                                                                                                                           division
                                                                                                                            per
                                                                                                                                                                                                                                                        decade
                                         1


                                            Over EQ                                        Under EQ




                                                 •  FEC Bins follow BER Floor trend
                                                 •  Best FEC Bin for Ceq > 0 dB
34   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 35

Some thoughts…

         •   For a smooth Tx (driver + modulator) frequency response:
                 •  Ceq is indicating how much equalization is required to equalize (or                        Tx FIR equalizer
                   flatten) the Tx frequency response
                 •  TDECQ (for Ceq > 0 dB) is giving an indication of link SNR penalty                                   Ceq < 0 dB
                        •  Lower TDECQ = More open Tx eye                                                               s21                               •   Better Tx SNR                                                                                      Ceq = 0 dB
                               •  Lower Rx noise amplification due to equalizer          Tx
         •   Simulations and measurements are telling us that Tx peaking is bad                                     Ceq > 0 dB
         •  Ceq is showing when the Tx is starting to be over peaked
                                                                            Frequency
         •  Ceq < 0 dB results in degraded performance
                 •   0.5 dB < Ceq < 1 dB tends to be close to optimum for SM optics

         •   Equalization at the Tx improves                                                                                                                                                 Post-EQ
                 •   Tx SNR (by a small amount)                                                                                                           (Rx EQ)
                 •   Link SNR (significantly) by reducing noise amplification of Rx EQ                                     Pre-EQ                                                                                   division
         •   Equalization of the Tx by the Rx does not improve Tx SNR                                                               (Tx EQ)                                per
                 •   Degrades link SNR by introducing noise amplification
                                                                                                                                                                                                                                                                                                                                                   decade
                                                        1         •  These measurements appear to be quite fundamental (i.e. not linked to
           implementation) and apply widely
                                                                                                                                                Tx SNR improving (Ceq > 0dB)


35   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 36

What about TDECQ – 10 log Ceq?




                                                      TDECQ (dB) Ceq (dB)   TDECQ-10log(Ceq)
                                                                                   0.8       -0.12      0.92
                                                                              0.88       0.09      0.79
                                                                              1.07       0.41      0.66
                                                                              1.46       0.84      0.62
                                                                              1.99       1.35      0.64
                                                                              2.77       2.03      0.74

                 •  TDECQ – 10 log Ceq was used as a metric to try and avoid over peaked transmitters
                 •  Limit was set at 3.4 dB

                 •  This data indicates that:
                       •  TDECQ – 10 log Ceq does show correlation with best performance
                       •  The limit was set too high as TDECQ – 10 log Ceq is the unequalizable ISI
                             •  TDECQ and Ceq are more correlated than previously considered
                             •  Most transmitters appear to be bandwidth limited
                       •  The delta between good and worse performance is too small to accurately detect



36   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 37

TDECQ and Ceq - what it measures




                                                                                                                  This is what TDECQ is defined
                                                                                                                  to fundamentally measure


                                                                   TDECQ Impact
                                                                          Ceq < 0 dB

                                                                          Ceq > 0 dB
                                         Ceq increasing

                                                                                                      Tx SNR decreasing, BER Floor
                                                                                                                     increasing with increasing
                                                                                     TDECQ for Ceq > 0 dB


                           Cartoon to show impact of TDECQ and Ceq on BER Curve


37   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 38

Conclusions


         •  TDECQ by itself is not adequate to determine transmitter performance
              •  TDECQ gives a measure of transmitter SNR impairment for Ceq > 0 dB
         •  The combination of TDECQ and Ceq can be used to better infer transmitter performance
         •  For a smooth frequency response transmitter Ceq can be used to determine transmitter peaking
              •  Keeping Ceq > 0 dB avoids transmitter peaking
              •  Practically, 0.5 dB < Ceq <1 dB appears to be optimum in these measurements
         •  Pre-equalization (Tx EQ) improves transmitter SNR
              •  Post equalization (Rx EQ) does not improve SNR
              •  Majority of transmitter equalization should be done at the transmitter
                    •   i.e. Do not rely on the Rx equalizer to equalize the transmitter
         •  ER should not be pushed to a high value (>~4dB) to avoid modulator non-linearity (MZM)
         •  Minimum FEC bin count appears to align with minimum BER Floor





38   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 39

Possible Changes ro Specifications

      •  Introduce Ceq lower limit of 0 dB
               •   Limit over peaking of transmitter
      •  Introduce upper limit on Tx ER
               •  Suggest 4.5 dB upper limit on ER
               •   Limit distortion introduced by MZM modulator

      •   Will help maximize inter-op performance in volume link deployment





39   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

## Page 40

THANK YOU





40   | TRANSMITTER OPTIMIZATION   | MAY 13, 2025   |  IEEE802.3dj May 2025 Interim

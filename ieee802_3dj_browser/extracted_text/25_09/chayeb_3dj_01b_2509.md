# Codeword Error Ratio TDECQ

## Page 1

Codeword Error Rate TDECQ





Ahmad El-Chayeb – Keysight Technologies
David Leyba – Keysight Technologies


Addressing comments #179, #180, #181 and #182 against IEEE P802.3dj D2.1

                                                                                                                                                         1

## Page 2

Supporters

• Ali Ghiasi, Marvell/Ghiasi Quantum
• Adee Ran, Cisco
• Chris Cole, Coherent
• Fred Tang, Broadcom
• Hai-Feng Liu, Independent
• Joerg Pfeifle, Keysight Technologies
• John Calvin, Keysight Technologies
• Mark Kimber, Semtech
• Mike Dudek, Marvell
• Vasu Parthasarathy, Broadcom





 * Special thanks and credit to Vasu Parthasaray (Broadcom) and Fred Tang (Broadcom) for providing experimental data





                                                                                                                                                       2
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 3

AGENDA


1.  Introduction

2. Codeword Error Rate TDECQ

3.  Experimental Data – Sampling Scope Architecture

4.  Experimental Data – Real-Time Scope Architecture

5. Implementing CER TDECQ in the Draft – Suggested Remedy

6. Summary





                                                                                                                                                    3

## Page 4

Introduction

• The current definition of TDECQ is calculated at a theoretical pre-FEC target SER that assumes errors are
  uncorrelated and randomly distributed and was never intended to correlate to BER or BER floor.

• chayeb_3dj_01c_2507 proposed three different methods to calculate a CER TDECQ that correlates to link
  performance and leverages the existing test infrastructure.

• Straw poll TF-8 showed strong interest from the working group to see further refinement of the CER TDECQ
  methodology proposed in chayeb_3dj_01c_2507.

• This presentation provides additional test data and proposes adopting the rectangular (hyper-cubical) calculation
  method to estimate the codeword error ratio penalty, CER TDECQ.

• The new proposed metric, CER TDECQ, would be added as an additional transmitter metric for optical
  transmitters in clauses 180, 181, 182 and 183.

• This presentation addresses comments #179, #180, #181 and #182 against IEEE 802.3dj D2.1





                                                                                                                                                       4
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 5

Codeword Error Rate TDECQ

Unwrapping the Histogram – Calculating the probability of error for each sample



• An approach to calculate CER TDECQ by computing
  the probability of error per PAM4 symbol for each
  individual sample point.

• This approach unwraps the TDECQ histograms and
  uses an iterative approach to find the maximum
  intrinsic noise to achieve the target CER.

• The method proposed accurately predicts the
  codeword error rate for a given intrinsic noise value,
  however it is computationally expensive as it requires
 ~64K convolutions per sigma value.





                                                                                                                                                       5
                                                      IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 6

Hyper-Cubicle TDECQ

Three-Dimensional Visualization


• A geometric approach to calculate the probability of k
  errors in a d-symbol codeword using residual vectors to
  compute the probability of errors.

• This approach uses an iterative approach to add a d-
  dimensional noise vector to the set of residual vectors
  defined by subtracting the nominal value of the PAM4
  symbol from each individual sample point.

• This method is relatively fast and can accurately
  calculate the penalty for inner and outer FEC PMDs

• This presentation proposes adopting this method for
  calculating CER TDECQ





                                                                                                                                                       6
                                                      IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 7

Hyper-Spherical TDECQ

Reduction to a Singular Dimension



• Hyper-Spherical CER TDECQ is an approximation that
  reduces the d-dimensional residual vector into a singular
  hyper-sphere to simplify the CER TDECQ calculation

• Hyper-Spherical TDECQ is an efficient approximation
  that is computationally equivalent to the current SER
 TDECQ.

• Hyper-Spherical CER TDECQ can only be used to
  approximate the power penalty for inner FEC PMDs
  (does not work for outer FEC PMDs)





                                                                                                                                                       7
                                                      IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 8

Experimental Data – Sampling Scope Architecture

• Data collected from 8 different modules (different vendors)

• All modules were running at 212.5 Gbps with KP4 FEC encoding

• Penalty calculated using for two reference equalizers:
     1.   15-tap FFE
     2.   15-tap FFE + 1T DFE

• Modules 1, 2, 5 and 6 have similar very TDECQ results despite the different FEC bin count

• CER TDECQ seems to be penalizing modules with higher FEC bin counts




              Data Rate                                                    TDECQ        CER TDECQ        TDECQ        CER TDEC
  Module                   Pattern   OMA (dBm)   ER (dB)     RLM     Ceq (dB)                                                                FEC Bin Count
               (Gbps)                                                                       (FFE) (dB)          (FFE) (dB)         (+DFE) (dB)        (+DFE) (dB)

     1          212.5     SSPRQ       1.804        4.368        0.986         0.72            2.14                 2.08                 1.78                 1.86                2

     2          212.5     SSPRQ       1.816        4.371        0.986         0.72            2.19                 2.25                 1.79                 1.86                2

     3          212.5     SSPRQ       1.781        5.034        0.995         1.04            3.83                 4.92                 3.59                  4.7                7

     4          212.5     SSPRQ       1.769        5.004        0.995         1.05            3.89                 4.93                 3.64                  4.7                7

     5          212.5     SSPRQ       1.237        3.528        0.957          0.1             2.12                 2.52                 1.89                 3.01                7

     6          212.5     SSPRQ        1.24        3.546        0.958         0.09            2.14                 2.59                  1.9                   3.1                7

     7          212.5     SSPRQ       0.389        2.831        0.986         0.84            3.06                 3.19                 2.58                  2.8                7

     8          212.5     SSPRQ       0.389        2.835        0.988         0.85            3.07                 3.24                 2.54                 2.98                7

                                                                                                                                                       8
                                                       IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 9

Experimental Data – Sampling Scope Architecture


• Vasudevan Parthasarathy and Fred Tang collected data using a similar test setup as in chayeb_3dj_01_2505.

• The Tx FIR taps were swept in both directions increasing the asymmetry between the first pre and post cursors.

• Post-FEC errors are observed as the asymmetry increases (poor Tx Group Delay variations).

• Again, CER TDECQ seems to be penalizing transmitters with poor GDV that has post FEC errors.

• Test Setup:

      • 8x200G Module TX => Keysight Sampling Scope

      • Pattern Gen: On chip SSPRQ pattern generator

      • AOP for TDECQ measurement is about +1.5dBm

      • Rise Time is 20-80%

      • Ceq is measured by Keysight scope using the IEEE 802.3 draft option from pulldown menu





                                                                                                                                                       9
                                                      IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 10

Experimental Data – Sampling Scope Architecture

                          Ln0                  FIR1       FIR2       FIR3       FIR4       FIR5       FIR6       FIR7       FIR8      Default      FIR9       FIR10      FIR11      FIR12      FIR13      FIR14      FIR15      FIR16
                            FIR1                 3         3         3         3         3         3         3         3         3         3         3         3         3         3         3         3         3
                            FIR2                19        14        9         4           -1          -6         -11        -16        -21        -26        -31        -36        -41        -42        -42        -42        -42
                            FIR3                102       107       112       117       121       121       121       121       121       121       121       121       121       117       112       107       102
  Data Rate
                            FIR4                  -42        -42        -42        -42        -41        -36        -31        -26        -21        -16        -11          -6          -1         4         9        14        19
                            FIR5                 2         2         2         2         2         2         2         2         2         2         2         2         2         2         2         2         2
                              Lvl0              0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0    0 2 -1 0
                    Sum                168       168       168       168       168       168       168       168       168       168       168       168       168       168       168       168       168
                        ER                   3.03       2.98       2.97       2.91       2.90       2.93       2.93       2.90       2.92       2.90       2.89       2.89       3.00       2.91       3.00       2.88       2.95
                       Ceq                  1.21       1.05       0.92       0.77       0.69       0.71       0.75       0.74       0.76       0.76       0.75       0.74       0.71        0.8        0.94       1.07       1.23
                     RLM                 0.996      0.994       0.99       0.983      0.978      0.978      0.986       0.99       0.989      0.988      0.993      0.992      0.991      0.991      0.993      0.993      0.988
    212G            TDECQ (FFE)              3.03       2.84       2.42       2.21       2.03       1.97       1.92       1.87       1.84       1.84       1.79       1.84       1.84       1.93       2.09       2.29       2.55
               CER TDECQ (Outer FEC)         3.19       2.92       2.76       2.15       2.02       2.05       1.88       1.89        1.8        1.89       1.78       1.82       1.95       1.93        2.1        2.24       2.54
                  TDECQ (+DFE)             2.49       2.39       2.15       1.94       1.84       1.75       1.76       1.59       1.61       1.57       1.53       1.53       1.52       1.61       1.75       1.91       2.03
             CER TDECQ (Outer FEC, +DFE)      3.07       2.81       2.61        2.4        2.23       2.17       2.01        1.9        1.81       1.81       1.75       1.75       1.77       1.79       1.99       2.17       2.25
                        ER                   3.07       2.97       3.00       2.96       2.98       2.97       2.93       2.92       2.91       2.91       2.93       2.92       2.97       2.94       2.99       2.92       2.86
                       Ceq                  1.55       1.39       1.22        1.1        0.99       1.03       1.04       1.05       1.06       1.08       1.06       1.04       1.04       1.11       1.25       1.37       1.54
                     RLM                 0.993       0.99       0.987       0.98       0.972      0.976      0.983      0.989      0.987      0.987      0.992      0.993      0.992      0.991      0.989       0.99       0.991
                   TDECQ (FFE)              2.61       2.49       2.24       2.05       1.93       1.97       1.95       1.94       1.95       1.88       1.86       1.86       1.89       1.95        2.1        2.26        2.5
    227G      CER TDECQ (Inner FEC, FFE)       2.63       2.48       2.23       2.04       1.93       1.96       1.95       1.93       1.93       1.87       1.84       1.85       1.89       1.94       2.09       2.27       2.51
                  TDECQ (+DFE)             2.05       1.98       1.86       1.65       1.56       1.59       1.58       1.58       1.55       1.52       1.49       1.51       1.49       1.51       1.67        1.8        1.99
             CER TDECQ (Inner FEC, +DFE)      2.15        2.1        1.93       1.73       1.63       1.64       1.65       1.62       1.55       1.57       1.51       1.55       1.51       1.54       1.72       1.85       2.06
               H. Sph. TDECQ (Inner FEC, FFE)     2.57       2.45        2.2        2.01       1.91        1.9        1.92       1.92       1.88       1.86       1.78       1.78       1.84       1.94       2.08       2.21       2.49
               H. Sph. TDECQ (Inner FEC, +DFE)     0.78       0.85       0.82       0.69       0.68       0.72       0.76       0.76       0.62        0.7         0.6        0.62       0.53        0.5        0.55       0.57       0.71


212G only
AOP (60s max)          OMA                  FIR1       FIR2       FIR3       FIR4       FIR5       FIR6       FIR7       FIR8      Default      FIR9       FIR10      FIR11      FIR12      FIR13      FIR14      FIR15      FIR16
      1.8                     -0.08               NL       NL       NL      1.86E-08   2.80E-08   9.19E-09   3.24E-09   9.20E-10   2.68E-11   1.83E-11   4.67E-12   6.72E-12   6.37E-12   3.40E-12   2.85E-12   2.20E-12   4.95E-12
      1                     -0.88               NL       NL       NL      1.97E-08   3.23E-08   1.27E-08   5.34E-09   1.77E-09   7.80E-11   3.31E-11   1.51E-11   1.24E-11   1.77E-11   6.29E-12   6.36E-12   5.93E-12   2.02E-11
      0                      -1.88               NL       NL       NL      4.14E-08   4.94E-08   2.51E-08   1.20E-08   4.28E-09   3.12E-10   1.51E-10   9.43E-11   7.28E-11   8.73E-11   3.65E-11   3.80E-11   4.31E-11   1.11E-10
       -1                     -2.88               NL       NL       NL      1.23E-07   8.96E-08   4.51E-08   2.44E-08   1.08E-08   1.67E-09   8.80E-10   6.01E-10   5.80E-10   5.56E-10   3.51E-10   3.43E-10   3.65E-10   9.72E-10
       -2                     -3.88               NL       NL       NL      1.49E-06   4.91E-07   2.05E-07   1.10E-07   5.69E-08   1.70E-08   1.09E-08   9.18E-09   7.20E-09   6.97E-09   5.28E-09   5.17E-09   5.61E-09   1.31E-08
       -3                     -4.88                                                 5.53E-05   8.82E-06   2.18E-06   1.10E-06   5.55E-07   2.51E-07   1.90E-07   1.62E-07   1.21E-07   1.18E-07   1.09E-07   1.21E-07   1.31E-07   2.68E-07
       -4                     -5.88                                                            4.10E-04   9.20E-05   2.32E-05   9.11E-06   5.37E-06   3.80E-06   3.01E-06   2.50E-06   2.33E-06   2.45E-06   2.78E-06   3.31E-06   7.49E-06
       -5                     -6.88                                                                                              3.20E-04   1.69E-04   9.63E-05   6.75E-05   5.43E-05   4.49E-05   6.98E-05   8.90E-05   1.06E-04   3.02E-04

                                                                                                                               Red: post-FEC seen during 60s gate time
                                                                                                                                  NL: CDR does not lock           10
                                                      IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 11

Experimental Data – Real Time Scope Architecture

Bandlimited RJ - Simulated Test Case



• ran_3dj_02a_2407 and oif2024.449.02 demonstrated
  receivers with performance issue related to bandlimited
  random jitter

• Using a captured real signal and applying 400fs of
  bandlimited RJ in MATLAB

• Comparing standard TDECQ and Hyper-Spherical TDECQ,
 we can see that Hyper- Spherical TDECQ is sensitive to the
  lower frequency bandlimited RJ


• NOTE: On a Sampling Oscilloscope, the spectrum of the RJ
  will be aliased, and will appear uncorrelated.





                                                                                                                                                      11
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 12

Implementing CER TDECQ in the Draft – Suggested Remedy


• This presentation proposes adding CER TDECQ as an additional transmitter interoperability metric and using the
  rectangular (hyper-cubical) method for calculating the penalty.

• The new penalty metric will be simply called Codeword Error Ratio Transmitter and Dispersion Eye Closure
  Quaternary or CER TDECQ and should be implemented in clauses 180, 181, 182 and 183.

• CER TDECQ is measured using an SSPRQ pattern and is calculated using the equalized waveform and all
  optimized parameters from the TDECQ measurement.

• CER TDECQ will be measured using the same reference receiver and reference equalizer defined for TDECQ to
  ensure correlation between the two metrics (TDECQ and CER TDECQ).

• The proposed limits for CER TDECQ are the same as the existing TDECQ limits; however, these limits can be
  refined in the next draft based on more experimental data.

• The text below is suggested to implement CER TDECQ in IEEE 802.3dj





                                                                                                                                                      12
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 13

CER TDECQ

TDECQCER is calculated using the equalized waveform and all optimized parameters from the TDECQ
measurement.

𝐶𝐸𝑅𝐿𝜎= 1 −𝐺𝐿𝜎 and 𝐶𝐸𝑅𝑅𝜎= 1 −𝐺𝑅𝜎 are the codeword error ratios given a noise rms value, 𝜎,
associated with the left and right histograms. With 𝐺𝐿𝜎 and 𝐺𝑅(𝜎) the rate of correctable codeword.

𝐶𝐸𝑅𝜎  is the larger of 𝐶𝐸𝑅𝐿𝜎 𝑎𝑛𝑑 𝐶𝐸𝑅𝑅(𝜎) and it must be less than 𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡. An iterative process is
used to find 𝜎𝑔, the maximum 𝜎 that does not exceed the codeword error rate target.

                          𝜎𝑔=    arg max  𝐶𝐸𝑅𝜎
                                           𝐶𝐸𝑅𝜎≤𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡

The RMS noise, R, that can be added by a receiver is given by

                       𝑅=  𝐶𝑒𝑞−2𝜎𝑔2 + 𝜎𝑠2





                                                                                                                                                       13
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 14

CER TDECQ – Continued

𝑇𝐷𝐸𝐶𝑄𝐶𝐸𝑅 is given by

                                                               𝜎𝑟𝑒𝑓
                            𝑇𝐷𝐸𝐶𝑄𝐶𝐸𝑅= 10 log10
                                            𝑅

𝜎𝑟𝑒𝑓 is the RMS noise that can be added by a receiver and achieve the target error rate if the input signal is
ideal, given by

                                           𝑂𝑀𝐴𝑂𝑢𝑡𝑒𝑟
                                   𝜎𝑟𝑒𝑓=
                                                6𝑄𝑡

Where 𝑄𝑡 is consistent with the target error rate and can be calculated as:

                                            4
                         𝑄𝑡=  2 𝑒𝑟𝑓𝑐−1   𝑆𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡
                                            3





                                                                                                                                                       14
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 15

Generating 𝑮𝑳𝝈 𝒂𝒏𝒅 𝑮𝑹(𝝈)

To generate the correctable codeword rate 𝐺𝑋𝜎  for either the left or right histogram start by generating a
sequence of error probabilities for each symbol of the equalized waveform assuming an Additive White
Gaussian Noise, with rms, 𝜎, is added to the waveform.

The probability of error for the nth symbol is calculated by first taking the sample point closest to the center
of the target histogram while being within the limits of the histogram. The amplitude of that sample is 𝑦𝑛.

The probability that the nth symbol is in error, can be calculated as:

                                                          𝑃𝑡ℎ1 −𝑦𝑛
                                           𝑒𝑟𝑓𝑐                 𝑙𝑛= 0
                                             2𝜎
                            𝑒𝑟𝑓𝑐yn −𝑃𝑡ℎ1 + 𝑒𝑟𝑓𝑐𝑃𝑡ℎ2 −𝑦𝑛   𝑙𝑛= 1
                            1         2𝜎             2𝜎
                  𝑃𝑒𝑟𝑟,𝑛𝜎=
                            2       yn −𝑃𝑡ℎ2           𝑃𝑡ℎ3 −𝑦𝑛
                                   𝑒𝑟𝑓𝑐       + 𝑒𝑟𝑓𝑐          𝑙𝑛= 2
                                      2𝜎             2𝜎
                                                  yn −𝑃𝑡ℎ3
                                           𝑒𝑟𝑓𝑐                 𝑙𝑛= 3
                                             2𝜎


                                                                                                                                                       15
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 16

Generating 𝑮𝑳𝝈 𝒂𝒏𝒅 𝑮𝑹(𝝈) – Continued

Where 𝑒𝑟𝑓𝑐∙  is the complimentary error function and 𝑙𝑛 is the symbol value of the nth symbol.

Let 𝑚 be the number of PAM4 symbols per FEC codeword symbol. The probability that an FEC codeword
symbol has an error is:

                                         𝑚−1
                         𝑃𝐹𝐸𝐶,𝑛𝜎= 1 −ෑ 1 −𝑃𝑒𝑟𝑟,𝑛+𝑖(𝜎)
                                                       𝑖=0

Group FEC symbol error probabilities into codeword groups. Let 𝑑 be the number of FEC symbols per
codeword and 𝑟 the stride of the symbol interleaving. Then the array of symbol errors probabilities
associated with the nth codeword is

           𝐶𝑛𝜎= 𝑃𝐹𝐸𝐶,𝑛𝜎, 𝑃𝐹𝐸𝐶,𝑛+𝑟𝜎, 𝑃𝐹𝐸𝐶,𝑛+2𝑟𝜎, … , 𝑃𝐹𝐸𝐶,𝑛+ 𝑑−1 𝑟𝜎.





                                                                                                                                                       16
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 17

Generating 𝑮𝑳𝝈 𝒂𝒏𝒅 𝑮𝑹(𝝈) – Continued

The PMF for the number of symbol errors in the nth symbol is

                                       1 −𝑃𝐹𝐸𝐶,𝑛𝜎  𝑒= 0
                              𝑝𝑛𝑒, 𝜎= ൞  𝑃𝐹𝐸𝐶,𝑛𝜎   𝑒= 1
                                            0         𝑒𝑙𝑠𝑒


where 𝑒 is the number of errors.

The PMF of number of errors in the kth codeword is calculated by convolving the symbol error PMFs.

                 𝐶𝑛𝑒, 𝜎= 𝑝𝑛𝑒, 𝜎∗ 𝑝𝑛+𝑟𝑒, 𝜎∗𝑝𝑛+2𝑟𝑒, 𝜎∗ … ∗ 𝑝𝑛+ 𝑑−1 𝑟𝑒, 𝜎





                                                                                                                                                       17
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 18

Generating 𝑮𝑳𝝈 𝒂𝒏𝒅 𝑮𝑹(𝝈) – Continued

Assuming that a codeword can only be corrected if it has at most 𝑘 errors, the probability that the nth
codeword can be decoded correctly is

                                                     𝑘
                      𝐺𝑛𝜎= ෍ 𝐶𝑛(𝑖, 𝜎) .
                                                        𝑖=0

and the overall correctable codeword rate is

                                               𝑁−1
                                         1
                  𝐺𝜎= 𝑁෍ 𝐺𝑛(𝜎)
                                                 𝑛=0

where N is the pattern length. Note, this method generates overlapping codewords. Because this is
estimating codeword error rate on an unencoded test pattern and there is no start symbol, this improves
the consistency of the measurement.





                                                                                                                                                       18
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 19

Calculating 𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡 from 𝑆𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡

Let 𝑚 be the number of PAM4 symbols per FEC symbol, 𝑑 the number of FEC symbols per codeword, and
𝑘 the maximum number of FEC symbol errors that can be corrected in a codeword. The target codeword
error rate is calculated from the target PAM4 symbol error rate as:

                                   𝑚
                          𝑝= 𝑆𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡

                                                     𝑘
                                           𝑑
                             𝐶𝐸𝑅𝑡𝑎𝑟𝑔𝑒𝑡= 1 −෍   𝑝𝑖1 −𝑝𝑘−𝑖                                                                               𝑖
                                                        𝑖=0





                                                                                                                                                       19
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 20

Summary
• The current definition of TDECQ is calculated at a theoretical pre-FEC target SER that assumes errors are
  uncorrelated and randomly distributed and was never intended to correlate to BER or BER floor.

• chayeb_3dj_01c_2507 proposed three different methods to calculate a CER TDECQ that correlates to link
  performance and leverages the existing test infrastructure.

• This presentation proposes adding CER TDECQ as an additional transmitter interoperability metric and using the
  rectangular (hyper-cubical) method for calculating the penalty.

• The proposed CER TDECQ is relatively fast to calculate and will provide an additional tool that captures correlated
  errors synchronous to the pattern which are not captured by the current definition of TDECQ.

• CER TDECQ is measured using an SSPRQ pattern and is calculated using the equalized waveform and all
  optimized parameters from the TDECQ measurement (including the reference receiver and reference equalizer).

• This presentation provides a suggested remedy for implementing CER TDECQ in IEEE 802.3dj which would be
  applicable to clauses 180, 181, 182 and 183.





                                                                                                                                                      20
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 21

Thank you





                                                    IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

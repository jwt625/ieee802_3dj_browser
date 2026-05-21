# Refining the Definition of TDECQ_CER

## Page 1

Refining the Definition of TDECQCER





Ahmad El-Chayeb – Keysight Technologies
David Leyba – Keysight Technologies


Addressing comments #112, #113, #114, #115, #117 and #118 against IEEE P802.3dj D2.2

                                                                                                                                                         1

## Page 2

Supporters

• Ali Ghiasi, Marvell/Ghiasi Quantum
• Fred Tang, Broadcom
• Hai-Feng Liu, Independent
• Joerg Pfeifle, Keysight Technologies
• John Calvin, Keysight Technologies
• Mark Kimber, Semtech
• Mike Dudek, Marvell
• Vasu Parthasarathy, Broadcom





                                                                                                                                                       2                                                       IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER

## Page 3

AGENDA


1. Introduction

2. Addressing TDECQCER Measurement Repeatability Concerns

3. Experimental Data on TDECQCER Measurement Repeatability

4. Defining TDECQCER Parameters for KP4 FEC PMDs (Clauses 180, 181)

5. Defining TDECQCER Parameters for iFEC PMDs (Clauses 182, 183)

6. Defining Minimum Required Samples/UI to Calculate TDECQCER

7. Calculating the Probability of Error for Each Symbol in TDECQCER

8. Summary



                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                            3

## Page 4

Introduction



• IEEE 802.3dj adopted TDECQCER (clause 180.9.7) as an additional transmitter power-penalty metric for optical
  transmitters in clauses 180, 181, 182 and 183 as proposed in chayeb_3dj_01b_2509.

• This presentation proposes several changes that aim to refine the definition of TDECQCER and address a few TBD
  parameters left in the current draft (IEEE 802.3dj D2.2).

• This presentation also provides additional test data that supplements the experimental data presented in
  chayeb_3dj_01c_2507 and addresses measurement repeatability concerns brought up during the last IEEE 802.3
 WG meeting.

• The presentation also proposes a wording change to clarify the equations used to calculate the probability of error
  for each symbol, Ln.

• This presentation addresses comments #112, #113, #114, #115, #117 and #118 against IEEE 802.3dj D2.2.




                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                            4

## Page 5

Addressing TDECQCER Measurement Repeatability Concerns
Initial evaluation of TDECQCER raised concerns around measurement repeatability


• IEEE 802.3dj draft 2.2 adopted TDECQCER as an additional transmitter
  power-penalty metric for optical transmitters in clauses 180, 181, 182
  and 183 as proposed in chayeb_3dj_01b_2509.

• A FlexDCA beta with an early implementation of TDECQCER was
  circulated among IEEE 802.3dj WG members to gather data and
  validate the new metric.

• Rodes_3dj_02a_2509 gave an initial evaluation of TDECQCER and
  concluded that the measurement serves a valuable purpose but needed
  further refinement ti improve measurement repeatability.

• The FlexDCA beta used to collect the data used a default value of 8
  samples/UI to acquire the waveforms which was not sufficient to
  guarantee at least one sample/symbol/histogram.



                                                                                                                           Rodes_3dj_02a_2509

                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                            5

## Page 6

Experimental Data on TDECQCER Measurement Repeatability
New FlexDCA P08.30.73 beta implementation of TDECQCER shows improvement in measurement repeatability

Test Setup:

• Waveforms were acquired with
  25.99, 31.99 and 63.99 samples/UI

• TDECQ and TDECQCER were
  measured for 1, 2, 3, 4 and 5
  accumulated waveforms.

• Measurement was repeated 10
  times for each waveform
  acquisition

• Results show less than 0.5dB
   variability with 63.99 samples/UI

• Further improvement is expected
  as the measurement matures



                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                            6

## Page 7

Additional Experimental Data

• Re-measured the waveforms collected from 8 different modules and presented in chayeb_3dj_01b_2509.

• All modules were running at 212.5 Gbps with KP4 FEC encoding.

• Results are consistent with previous measurements and considered within the measurement accuracy margin.

• Power Penalty calculated using two reference equalizers:
     1.   15-tap FFE
     2.   15-tap FFE + 1T DFE

• Modules 1, 2, 5 and 6 have similar very TDECQ results despite the different FEC bin count.

• CER TDECQ seems to be penalizing modules 5 and 6.

              Data Rate                                                    TDECQ        CER TDECQ        TDECQ        CER TDEC
  Module                   Pattern   OMA (dBm)   ER (dB)     RLM     Ceq (dB)                                                                FEC Bin Count
               (Gbps)                                                                       (FFE) (dB)          (FFE) (dB)         (+DFE) (dB)        (+DFE) (dB)

     1          212.5     SSPRQ       1.804        4.368        0.987         0.74            2.19                 2.24                 1.78                 1.85                2

     2          212.5     SSPRQ       1.816        4.371        0.985         0.72            2.24                 2.21                  1.8                   1.8                2

     3          212.5     SSPRQ       1.781        5.034        0.995          0.73            3.68                  4.8                 3.64                 4.86                7

     4          212.5     SSPRQ       1.769        5.004        0.996         0.75            3.79                  5.14                 3.69                  5.28                7

     5          212.5     SSPRQ       1.237        3.528        0.956         0.23            2.22                 2.28                  1.9                   3.12                7

     6          212.5     SSPRQ        1.24        3.546        0.957         0.24            2.22                 2.21                 1.92                  3.14                7

     7          212.5     SSPRQ       0.389        2.831        0.988         0.71            3.14                 3.31                 2.61                  2.7                7

     8          212.5     SSPRQ       0.389        2.835        0.989         0.72            3.13                  3.2                 2.56                  2.6                7

                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                            7

## Page 8

Defining TDECQCER Parameters for KP4 FEC PMDs (Clauses 180, 181)
Addressing the TBDs in the draft

• The current IEEE 802.3dj draft 2.2 has TBDs for SERtarget and
  CERtarget in table 180-17, clause 180.9.7

• All the experimental data shared previously were collected using an
  CERtarget consistent with the target SER for TDECQ defined in
  clause 180.9.6 (SERtarget = 4.56e-4)


• Suggested Remedy: Change the values for SERtarget and CERtarget
  to be consistent with the target SER in clause 180.9.6
                                                                                                            IEEE P802.3dj Draft 2.2 – Clause 180.9.7

   • SERtarget = 4.56e-4
   • CERtarget = 3.82e-13





                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                            8

## Page 9

Defining TDECQCER Parameters for iFEC PMDs (Clauses 182, 183)
Addressing editor’s note in clauses 182 and 183

• The current IEEE 802.3dj draft 2.2 has an editor’s note indicating
  the need for additional details to implement TDECQCER in clauses
  182 and 183.

• Suggested Remedy: Add a new TDECQCER parameters table,
  182-xx, in clause 182.9.7

                        Parameter name                         Value

                                                                                                           IEEE P802.3dj Draft 2.2 – Clause 182.9.7   Number of symbols per FEC codeword, d                         64

    Codeword interleaving depth, r                                8

   Number of correctable FEC symbols per FEC codeword, k             3

   Number of PAM4 symbols per FEC symbol, m                      1

    Target SER, SERtarget                                                9.60e-3

    Target CER, CERtarget                                                3.41e-3
• Add an exception for TDECQCER in clause 182.9.7:
  “- TDECQCER is calculated using the parameter values in table 182-xx.”

                                                                                                            IEEE P802.3dj Draft 2.2 – Clause 183.9.7
• Implement remedy in clause 183.9.7 with editorial license.


                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                            9

## Page 10

Defining Minimum Required Samples/UI to Calculate TDECQCER
Guaranteeing at least one sample falls within both left and right histograms for each symbol

• The current definition for TDECQCER calculation method does not
  specify a minimum number of samples/UI for waveform
  acquisition on a sampling scope.

• TDECQCER calculation requires at least one sample to fall within
  both left and right histogram per symbol.

• On a sampling oscilloscope, the waveform should be acquired with
  greater than 25 samples/UI, for the histogram width of 0.04UI, to
  guarantee at least one sample/histogram/symbol.                                          IEEE P802.3dj Draft 2.2 – Clause 181.9.7.1

• Suggested Remedy: Add the text below at the end of the first
  sentence in sub-clause 180.9.7.1

  “The waveform should be acquired with greater than 25 samples/UI.
  This provides at least one sample falling within both the left and the
  right 0.04 UI width histograms for each symbol.”


                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                           10

## Page 11

Calculating the Probability of Error for Each Symbol in TDECQCER
Guaranteeing at least one sample falls within both left and right histograms for each symbol

• The definition for the probability of error for each symbol, Ln, in clause
  180.9.7.1 is not clear.

• Suggested Remedy: Change the text in figure to:


  “The probability of error for each symbol Ln is calculated by first taking all the samples points within
   the limits of the target histogram of the nth symbol. The amplitude of the M samples are 𝒚𝒏,𝒊.
  The probability that the nth symbol is in error, can be calculated as:

                                         𝑴−𝟏
                                    𝟏
                          𝑷𝒆𝒓𝒓,𝒏𝝈= 𝑴෍ 𝑷𝒏,𝒊𝝈
                                                       𝒊=𝟎
  where 𝑷𝒏,𝒊𝝈  is the probability of the ith sample of the nth symbol being in error, defined as:
                                 𝒆𝒓𝒇𝒄𝑷𝒕𝒉𝟏−𝒚𝒏,𝒊         𝑳𝒏= 𝟎
                                      𝟐𝝈
                         𝒆𝒓𝒇𝒄𝒚𝒏,𝒊−𝑷𝒕𝒉𝟏 + 𝒆𝒓𝒇𝒄𝑷𝒕𝒉𝟐−𝒚𝒏,𝒊  𝑳𝒏= 𝟏
                     𝟏         𝟐𝝈             𝟐𝝈                                             IEEE P802.3dj Draft 2.2 – Clause 181.9.7.1
            𝑷𝒏,𝒊𝝈=
                     𝟐       𝒚𝒏,𝒊−𝑷𝒕𝒉𝟐         𝑷𝒕𝒉𝟑−𝒚𝒏,𝒊
                          𝒆𝒓𝒇𝒄        + 𝒆𝒓𝒇𝒄          𝑳𝒏= 𝟐
                               𝟐𝝈             𝟐𝝈
                                           𝒚𝒏,𝒊−𝑷𝒕𝒉𝟑
                                   𝒆𝒓𝒇𝒄                 𝑳𝒏= 𝟑
                                      𝟐𝝈

  where erfc() is the complementary error function.”

                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                           11

## Page 12

Summary
• Initial evaluation of TDECQCER shows that the new metric can capture errors synchronous to the pattern which are
  not captured by the TDECQ as demonstrated in chayeb_3dj_01b_2509 and rodes_3dj_02a_2509.

• TDECQ and TDECQCER will have a similar power penalty for a well-behaved transmitter, whereas TDECQCER will
  penalize transmitters with pattern dependent distortion which cannot be corrected by the FFE as shown in
  ghiasi_3dj_01_2511.

• Experimental data shows that TDECQCER is a power penalty metric that correlates to post FEC CER without adding
  additional burden since it leverages the existing test infrastructure as shown in chayeb_3dj_02_2511.

• This presentation proposes several refinements to the definition of TDECQCER that addresses TBDs in draft 2.2,
  clarifies the calculation method and improves the measurement repeatability.

• TDECQCER is still a new metric that can improve further with contributions from the broader community in IEEE
  802.3 working group.

• This presentation provides suggested remedies to address comments #112, #113, #114, #115, #117 and #118 against
 IEEE 802.3dj draft 2.2.


                                                   IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER                                           12

## Page 13

Thank you





                                                 IEEE P802.3dj D2.2 Comment Resolution - Refining the Definition of TDECQ_CER

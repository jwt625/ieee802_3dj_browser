# TDECQ Reference Equalizer Definition

## Page 1

TDECQ Reference Equalizer Definition



Ahmad El-Chayeb – Keysight Technologies
David Leyba – Keysight Technologies
Ryan Chodora – Keysight Technologies



Addressing comments #187, #171, #172, #173, #174, #175, #176, #177, #183, #184, #185 and #186 against IEEE P802.3dj D2.1                                                                                                                                                         1

## Page 2

Supporters

• Ali Ghiasi, Marvell/Ghiasi Quantum
• Chris Cole, Coherent
• Fred Tang, Broadcom
• Hai-Feng Liu, Independent
• Joerg Pfeifle, Keysight Technologies
• John Calvin, Keysight Technologies
• John Johnson, Broadcom
• Marco Mazzini, Cisco
• Mark Kimber, Semtech
• Roberto Rodes, Coherent
• Vasu Parthasarathy, Broadcom





                                                                                                                                                       2
                                                   IEEE P802.3dj D2.0 Comment Resolution - Codeword Error Rate and Hyper-Spherical TDECQ

## Page 3

AGENDA


1.  Introduction

2. Changes to TDECQ Ref EQ in IEEE 802.3dj Draft 2.1

3. TDECQ Reference Point

4. DFE Coefficient Reference

5.  Pre-Post FFE Equalizer Coefficient Difference Limit

6. Summary





                                                                                                                                                    3

## Page 4

Introduction

• The 802.3dj task force adopted significant changes to the TDECQ reference equalizer in draft 2.1 by adding a 1T
 DFE equalizer as well as a new differential tap limit for the FFE equalizer.

• The changes adopted in draft 2.1 aim to bring the reference equalizer closer to the real receiver implementation
  which has higher equalization capabilities.

• TDECQ uses a well-defined reference receiver and reference equalizer to make sure all transmitters are measured
  against the same minimum viable receiver to ensure interoperability.

• The new changes adopted in draft 2.1 lack the specificity required and open the door for interpretation jeopardizing
  measurement repeatability and interoperability.

• This presentation proposes changes to the draft that explicitly define the reference equalizer to guarantee
  measurement repeatability and interoperability.

• This presentation addresses comments #187, #171, #172, #173, #174, #175, #176, #177, #183, #184, #185 and
  #186 against IEEE P802.3dj D2.1.



                                                                                                                                                       4
                                                       IEEE P802.3dj D2.1 Comment Resolution - TDECQ Reference Equalizer Definition

## Page 5

Changes to TDECQ Ref EQ in IEEE P802.3dj Draft 2.1




• The IEEE 802.3dj task force added a new pre-post
  equalizer coefficient difference limit for the FFE
  equalizer:

              |w(1) – w(-1)|, for w(1) > 0



• The IEEE 802.3dj task force also added a 1T DFE to
  the reference equalizer with a coefficient limits of

                 0 < b(1) < 0.3




                                                                                                        IEEE P802.3dj TM – Draft 2.1 – Clause 180.9.5




                                                                                                                                                       5
                                                   IEEE P802.3dj D2.1 Comment Resolution - TDECQ Reference Equalizer Definition

## Page 6

TDECQ Reference Point



• The TDECQ reference point defines where the measured
 OMA and added noise are referenced to.

• The DFE will change the OMA of the signal, so OMA
  should be measured before the DFE.                                                                           TM                                                                                                      IEEE P802.3dj   – Draft 2.1 – Clause 180.9.5

• The FFE equalizer is defined to have unity gain so OMA
  can be measured either at the input or output of the FFE.

Suggested Remedy: Explicitly specify the TDECQ
reference point at the input of the reference equalizer. Add
                                             TDECQ Reference Equalizerthe sentence below after the definition of the reference
equalizer.



   “The TDECQ reference point where OMA is referenced to and noise is added is at the input of the FFE equalizer.”



                                                                                                                                                       6
                                                   IEEE P802.3dj D2.1 Comment Resolution - TDECQ Reference Equalizer Definition

## Page 7

DFE Tap Weight Reference

• FFE taps get applied directly to waveform values, so the effect of
  their taps naturally scales with OMA. The tap limits are based on a
  clear reference (the main tap value).

• DFE taps get applied to symbol values [-1,-1/3,+1/3,+1], so their
  normalized tap values need an amplitude reference to convert to a
  correction amount in watts.

• Using OMA/2 measured at the input to the reference equalizer is
  equivalent to applying the DFE tap directly to [-OMA/2, -OMA/6,
 +OMA/6, +OMA/2].

                                                                                                        IEEE P802.3dj TM – Draft 2.1 – Clause 180.9.5
• The maximum correction range for a DFE tap of 1 would be
  [-OMA/2, +OMA/2]; total range = OMA.

• Suggested Remedy: Reference the DFE coefficient to OMA/2
  measured at the input of the FFE equalizer. Add a footnote to the
                                              TDECQ Reference Equalizer
  reference equalizer tap coefficients table.

       “The DFE coefficient b(1) is referenced to OMA/2 measured at the input of the FFE equalizer”

                                                                                                                                                       7
                                                   IEEE P802.3dj D2.1 Comment Resolution - TDECQ Reference Equalizer Definition

## Page 8

Pre-Post FFE Equalizer Coefficient Difference Limit

• The pre-post equalizer coefficient limit was added to penalize
  transmitters with poor group delay variation. Restricting the first pre-
  post tap difference will keep the phase close to linear.

• The spec does not currently specify what the optimization algorithm
  should do when the w(1) > 0 condition is satisfied which could
  potentially lead to different answers.

Suggested Remedy:
Remove the condition “for w(1) > 0” to limit asymmetry for all cases

                        |w(1) - w(-1)| < 0.25

To address the higher sensitivity when w(1) > 0 demonstrated in                      IEEE P802.3dj TM – Draft 2.1 – Clause 180.9.5
chayeb_3dj_01_2505, we can use different limits on both sides:

                      -0.3 ≤ w(1) – w(-1) ≤ 0.15

                                              TDECQ Reference Equalizer

          Remove the “w(1) > 0” condition from the pre-post equalizer coefficient difference limit
                                                                                                                                                       8
                                                   IEEE P802.3dj D2.1 Comment Resolution - TDECQ Reference Equalizer Definition

## Page 9

Pre-Post FFE Equalizer Coefficient Difference Limit


• The DFE equalizer can compensate for some of the post
  cursor effects, so it should be factored in the pre-post
  difference limit.

• In this experiment, we used the optimized FFE taps for 3
 DFE coefficients (0, 0.2, -0.2).

• The bottom right corner (w(1) – b(1) – w(-1)) is fairly
  stable when calculated based on FFE taps that were
  normalized to have a main tap of 1 (0.271, 0.278, 0.306).                                                            Suggested Remedy:
                                                       The pre-post equalizer coefficient difference limit• The equalizer is compensating in this case for a consistent
                                                                should use FFE taps normalized to the main tap  difference between the first pre/post cursors, regardless of
                                                           and account for the DFE (exact limits can be  whether FFE or DFE is used.
                                                                       refined based on more data)
• FFE taps normalized by the main tap should be used for the                                                                           -0.3 ≤ w(1)/w(0) – b(1) – w(-1)/w(0) ≤ 0.15
  pre-post difference limit


     Change the pre-post equalizer coefficient difference limit to “-0.3 ≤ w(1)/w(0) – b(1) – w(-1)/w(0) ≤ 0.15”

                                                                                                                                                       9
                                                   IEEE P802.3dj D2.1 Comment Resolution - TDECQ Reference Equalizer Definition

## Page 10

Summary



• The 802.3dj task force adopted significant changes to the TDECQ reference equalizer in draft 2.1 by adding a 1T
 DFE equalizer as well as a new differential tap limit for the FFE equalizer.

• TDECQ uses a well-defined reference receiver and reference equalizer to make sure all transmitters are measured
  against the same minimum viable receiver to ensure interoperability.

• This presentation proposes explicitly defining the TDECQ reference point where measured OMA and added noise
  are referenced to be at the input of the FFE equalizer and referencing the DFE coefficient to OMA/2 .

• This presentation also proposes adopting a pre-post equalizer coefficient difference limit that factors in the effect of
  the DFE equalizer and uses normalized FFE taps to penalize transmitter with poor GDV. The proposed pre-post
  difference limit is: “-0.3 ≤ w(1)/w(0) – b(1) – w(-1)/w(0) ≤ 0.15”

• The proposed changes to the draft would explicitly define the reference equalizer and guarantee measurement
  repeatability and interoperability.





                                                                                                                                                      10
                                                       IEEE P802.3dj D2.1 Comment Resolution - TDECQ Reference Equalizer Definition

## Page 11

Thank you

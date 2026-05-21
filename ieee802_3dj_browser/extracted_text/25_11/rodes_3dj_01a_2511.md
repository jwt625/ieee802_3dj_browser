# Update on TDECQCER evaluation

## Page 1

Update on TDECQ CER evaluation
Addressing comments #247, #248, #249 and #250 against IEEE 802.3dj D2.2


   Roberto Rodes, Coherent





                                                         P802.3dj Task Force November 2025 Plenary,
                                                                  rodes_3dj_01_2511

## Page 2

Introduction

▪In September Interim rodes_3dj_02_2509 show some initial evaluation of the proposed TDECQ CER
▪The results showed significant measurement variation, up to 1dB in some cases
▪Despite these findings, the Task Force decided to include this specification as normative in the standard
▪Since then, individuals associated with Keysight have acknowledged the consistency issues and released a new
  beta version of the test software


▪The specification still needs to demonstrate consistency, usefulness, and minimal harm (i.e., avoiding false
   positives)
▪Unfortunately, this presentation will show that some measurement issues remain in the current implementation.
▪This presentation does not address its usefulness
▪This presentation will show the potential harm with currently limits


▪Due to time constraints, the data presented here covers only TDECQ_CER for outer FEC.

## Page 3

Test setups

   Measuring TDECQ, TDECQ_CER and codeword error histograms on the same Transmitter DUTs


  Setup for TDECQ and TDECQ_CER             Setup for Functional Rx Testing

     EvalBoard                                                                                       Port1     Viavi ONT     Port2
                                                Sampling Scope
                                                                                                                    Rx
                                          8x1                    Tx DUT                                                                               Tx
                             SW         Optical                 1.6T-DR8                                        CDR                                                                             DUT                                                                                                                                                                                                                                                                                                                                                                                                          1.6T-DR8                                                                                                1.6T-DR8                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            Reference



                                                                                                              VOA                                                                      V
                                                        O
       ▪  SSPRQ pattern (~65k PAM4 symbols)                                                                      A       ▪  ~64 samples/UI                                                                                 ▪  VOA values: 0 dB and from 5 to 8dB on 0.25dB steps
       ▪  Acquire data for up to 5 calculations for each Tx                                                                                 ▪  10 sec test time for each power

## Page 4

TDECQ Results                   Codeword error rate Results

Tx1





Tx2

## Page 5

TDECQ Results                   Codeword error rate Results

Tx3





Tx4

## Page 6

Results Summary





The TDECQ_CER variation is approximately 10× higher than the TDECQ.

All transmitters show plenty of margin in the link. Even with a 5 dB loss (compared to the 3 dB maximum DR4 channel loss), all Txs
maintain large margins in both OMA and codeword error ratio, easily covering any potential Rx-to-Rx variation.
However, TDECQ_CER is generating false positives, disqualifying transmitters that perform without issue in the link.

Proposed actions:
▪  Remove the TDECQ_CER specification, or
▪  Increase the limit to 4.4 dB, or
▪  Make the specification informative rather than normative.

## Page 7

Conclusion

▪TDECQ_CER is not ready to be a normative spec in the standard


▪It has not shown enough merit yet:
   ▪50% chance that identifies a Tx with FEC bin count 7 in chayeb_3dj_01b_2509

It has shown in this presentation:
    ▪There are still measurement consistency issues
    ▪It produce high yield hit with false positives

▪Recommend to:
   ▪Remove the TDECQ_CER specification, or
    ▪Increase the limit to 4.4 dB

## Page 8

Appendix: TDECQ target SER vs histogram spacing


                                        10% UI         4% UI         0% UI

                             Histogram Spacing (UI%)
                   0      2      4      6      8     10
          4.56E-04   1.64    1.68    1.77    1.94    2.18    2.5
          2.00E-04   1.86    1.89    2     2.19    2.44    2.89      SER          1.00E-04   2.07    2.12    2.26    2.48    2.72    3.19
          5.00E-05   2.25    2.3    2.43    2.73    2.92     ?           Target          2.00E-05    2.4    2.46    2.7    2.97    3.08     ?
          1.00E-05   2.52    2.59    2.8     ?      ?      ?



There has been discussion about exploring a lower target SER, as achieving the target CER has been shown to require a lower allocated average BER.
To maintain comparable TDECQ performance under these conditions, reducing the histogram spacing becomes necessary.

Reducing the histogram spacing to 2% UI enables approximately a twofold reduction in the target SER while maintaining similar TDECQ results.

Proposal: Investigate lowering the target SER to 5e-5 and reducing the histogram spacing to 4% UI.

# Coefficient adjustments on Reference receiver with DFE

## Page 1

Coefficient Adjustments for a DFE-Based Reference
 Receiver (In support of comments #313 and #314)


 Roberto Rodes, Coherent





                                                     P802.3dj Task Force September 2025 Interim,
                                                              rodes_3dj_01_2509

## Page 2

Outline


▪Proposed Changes to Coefficient Limits (in support of Comments #313 and #314)

▪Rx Performance Evaluation with New Reference Equalizer

## Page 3

Background



▪Draft 2.1 introduced a 1-tap Decision Feedback Equalizer
   (DFE) in the reference receiver.

▪FFE coefficient limits in Table 180-15 were originally set based
  on an FFE-only receiver.

▪Adding DFE changes the FFE tap behavior, especially the first
   postcursor.

▪Therefore, coefficient limits for main tap and pre/post
   difference need revision.

## Page 4

Reference Equalizer Analysis Setup

  ▪TECQ taps evaluated with and without 1-tap DFE
  ▪Implemented using the latest Keysight FlexDCA release
  ▪Measurements covered multiple:
     ▪Laser technologies
    ▪DSPs
     ▪Data rates
  ▪Note: Only a subset of these variants is included in this presentation.





  Scope Configuration for FFE only reference receiver                  Scope Configuration for FFE+DFE reference receiver

## Page 5

Impact of 1-Tap DFE

With a 1-tap DFE present, the first postcursor coefficient tends to shift toward a more positive value.
   ▪The DFE cancels the intersymbol interference from the previous symbol.
   ▪As a result, the FFE no longer needs to apply strong peaking at the first postcursor.

This impacts two Table 180-15 constraints:
   ▪Minimum main tap value
    ▪Pre–post coefficient difference





                                                                    Current spec min= 0.9





                                                                                                         Current spec max= 0.25

## Page 6

Proposed Changes to Coefficient Limits


 (Supporting Comments #313 and #314)

 Current Spec:
    Main tap min = 0.9
     Pre–post difference max = 0.25

 Proposed Update:
                                                                                                                    0.8
    Main tap min → 0.8
     Pre–post difference max → 0.55





                                                                                                                           0.55

## Page 7

Rx Performance Evaluation with New Reference Equalizer



                      EVB

                                                                          1.6T-DR8                                          Tx                                  SW      VOA                         1.6T-DR8                                        Master Rx


                                                               PM



   ▪Adding a 1-tap DFE in the reference receiver allows transmitters that previously failed the 3.4 dB TDECQmax
      spec to now pass.
   ▪Evaluation performed with:
        ▪Transmitters that would previously fail spec, and lower-TECQ transmitters for comparison
     ▪16 Tx lanes from two 1.6T-DR8 module types
       ▪All Tx measurements taken on the same Rx lane, chosen from the worst available Rx
  ▪Rx sensitivity determined using preFEC waterfall data (non-standard method, applied here for study
       convenience).

## Page 8

Rx Waterfall Results




                                     Tx Type 1                                                                                   Tx Type 2





                           Rx sensitivity measured via:
                       ▪pre-FEC BER vs Rx OMA waterfall
                  ▪BER limit = 8e-5

## Page 9

TECQ results


▪DFE in reference Rx reduced TECQ value by an
   average of 0.55dB

## Page 10

Results Rx Senstivity vs TECQ



DFE in the reference receiver enable to pass Txs that
previously failed

However, these Txs show:
▪Good link performance
▪Rx sensitivity penalty consistent with TECQ
   expectations.

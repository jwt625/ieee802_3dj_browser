# Adjusting TDECQ Limit with Addition of 1T DFE

## Page 1

Adjusting TDECQ Limit with Addition of 1T DFE
         (Comments 159, 160, 161,162, 163, 164, and 165 )




                         Ali Ghiasi - Ghiasi Quantum/Marvell





                              IEEE 802.3dj Interim Meeting
                                   Minneapolis


                                   Sept 15, 2025

## Page 2

Overview


Background
TECQ correlation with receiver sensitivity
200G TDECQ with addition of 1T DFE
Overshoot penalty
Summary
    Note: Some of the TDECQ transmitters in this contribution are not representative of nominal
    transmitters. Specifically requested for transmitters with high TDECQ to help us guide on setting TDECQ
     limit with DFE receiver.




Special thanks and credit to Ahmad El-Chayeb of Keysight Technologies for TDECQ with DFE analysis support!




TDECQ/A. Ghiasi                                                        IEEE 802.3dJ Task Force                                                            2

## Page 3

Background


In Madrid 1T DFE was added to the TDECQ equalizer but due to limited time TDECQ limit and
   overshoot/undershoot limits were not addressed
   – With 1T DFE providing ~ 1dB of equalizer gain the TDECQ limits need to be reduced
           • By enabling 1T DFE in TDECQ significant margin has shifted from receive DSP to optical transmitter, unless
         TDECQ limit is lowered the receive DSP will be left with no margin
   – Another key reason 1T DFE was proposed and adopted was to reduce reliance on
      overshoot/undershoot where TDECQ doesn’t capture compression and clipping effects, where
       higher overshoot can result in pre/post FEC BER degradation
           •  It has been reported that transmitter with with higher overshoot but with lower TDECQ have worse BER
           than transmitter with lower overshoot and higher TDECQ
This contribution proposes to leave the TECQ/TDECQ limit unchanged at 3.4 dB for DR-500,
   FR-500 but reduce the TDECQ for DR and FR4 from 3.4 dB to 3.0 dB and LR4 from 3.9dB to
   3.5dB.




TDECQ/A. Ghiasi                                                        IEEE 802.3dJ Task Force                                                            3

## Page 4

Supplier 1 - 200G SiPho MZM TDECQ with Addition of DFE


TDECQ reduction with 1T DFE for TX with
   low TECQ, see ghiasi_3dj_04c_2507
   – TDECQ with 15T FFE is 2.84 dB
            •  FFE Taps -0.017081, 0.078124, -0.275357,
            1.490161, -0.321593, 0.124306, -
            0.092210, 0.044500, -0.074899,
            0.056275, -0.028502, 0.021386, -
            0.014024, 0.012652, -0.003738
   – TDECQ with 15T FFE + 1T DFE is 2.59 dB
            •  FFE Tap -0.008442, 0.045556, -0.166764,
            0.995970, 0.181786, -0.000968, -
            0.031856, 0.005959, -0.042369,
            0.019865, -0.005469, 0.007087, -
            0.004892, 0.005041, -0.000504
            • DFE Tap 0.283636.




      TDECQ/A. Ghiasi                                                        IEEE 802.3dJ Task Force                                                            4

## Page 5

Supplier 1-200G Sipho MZM TDECQ with Addition of DFE


TDECQ reduction with 1T DFE for TX with
   high TECQ, see ghiasi_3dj_04c_2507
   – TDECQ with 15T FFE is 5.76 dB
            •  FFE Taps -0.060232, 0.182759, -0.506969,
            1.818684, -0.532089, 0.157879, -
            0.044774, 0.005974, -0.044100,
            0.035797, -0.010159, 0.003285,
            0.018303, 0.004811, -0.029168
   – TDECQ with 15T FFE + 1T DFE is 4.13 dB
            •  FFE taps -0.017394, 0.073976, -0.226514,
            0.979468, 0.253183, -0.073706,
            0.026715, -0.012512, -0.023035,
            0.008908, 0.006088, -0.000323,
            0.013989, 0.010717, -0.019560
            • DFE Tap 0.343287



      TDECQ/A. Ghiasi                                                        IEEE 802.3dJ Task Force                                                            5

## Page 6

Supplier 2-200G Sipho MZM TDECQ with Addition of DFE


TDECQ reduction with 1T DFE for TX with
   high TECQ
   – TDECQ with 15T FFE is 3.95 dB
            •  FFE Taps -0.026009, 0.080618, -0.264278,
            1.465403, -0.317154, 0.067630, -0.007742,
            -0.067456, 0.120564, -0.041145, -
            0.009050, 0.025035, -0.017886, -0.004995,
            -0.003535
   – TDECQ with 15T FFE + 1T DFE is 3.03 dB
            •  FFE taps -0.008907, 0.049752, -0.147116,
            0.931613, 0.141911, -0.024886, 0.015423,
            -0.041761, 0.069482, 0.007109, -0.011049,
            0.019237, -0.000762, -0.003416, 0.003370
            • DFE Tap 0.243342





      TDECQ/A. Ghiasi                                                        IEEE 802.3dJ Task Force                                                            6

## Page 7

Supplier 3 EML TDECQ with Addition of DFE

Unfortunately, the data saved was after equalizer so can’t report on exact equalizer
   settings or tap weights, but TDECQ did decrease by ~0.5 dB for this EML with DFE.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            7

## Page 8

Benefit of Adding DFE to TDECQ

Adding 1T DFE to current 15T FFE TDECQ
   offer more gain than even a 25T FFE
Adding 1T DFE also improves TDECQ to
   Receiver sensitivity penalty
TECQ reduction with the addition of 1T DFE
   – Only ~ 0.25 dB low TECQ TX1 transmitter
   –  ~ 1.5 dB for high TECQ ISI impaired TX2
       transmitter
   –  ~ 1 dB low noise dominated TX3 transmitter
   – EML raw data was not available to include
DFE is providing gain across a range of
   transmitters!





    A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            8

## Page 9

Supplier 1 and 2 TDECQ Results with/without DFE


The 3.4 dB FFE TDECQ limit is equivalent to
   2.6 dB TDECQ limit with DFE
A 3.4 dB DFE TDECQ limit is equivalent to
  an FFE TDECQ of 4.7 dB which is your                                                       EML
   typical Functional Receiver
Propose to reduce TDECQ for inner FEC
  PMDs given relaxation from DFE and
   higher SER!





   A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                            9

## Page 10

Clause 182 TDECQ/TECQ Reduction (Comments 159, 164)

Also update Figure 182-3, 182-4, and 182-5 and SECQ in Table 182-7





                              3.0 dB

                                                                3.0 dB


                                                                3.0 dB


                                                                  2.2 dB

                                                                                                                                                              3.0 dB




A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           10

## Page 11

Clause 183 TDECQ/TECQ Reduction FR4 (Comments 160, 165)
Update Figure 183-3, 183-4, 183-5, and 183-6 and SECQ in Table 183-8





                    TBD dB

                           3.5 dB


                                   TBD dB          3.5 dB

                                   TBD dB          3.0 dB
                                                                                                                                              3.0 dB           3.5 dB
                                   TBD dB          2.2 dB



A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           11

## Page 12

Excessive Overshoot/Undershoot can Result in FEC Tail

Currently TDECQ doesn’t incorporate PAR (Peak to Average) penalty
   – Without PAR penalty overshoot can drive the TDECQ lower while link BER degrades
   – TDECQ not having PAR penalty the overshoot should be reduced <12% as receiver with DFE don’t
       require such large overshoot!





                                                                                             ghiasi_802.3db_01_092321       rodes_3cu_adhoc_030520_v2

    A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           12

## Page 13

Overshoot/Undershoot Comments


Comment 162
   – Reduce Clause 180.7.1 overshoot/undershoot from 22% to 12%
Comment 163
   – Reduce Clause 181.7.1 overshoot/undershoot from 22% to 12%
Comment 164
   – Reduce Clause 182.7.1 overshoot/undershoot from 22% to 12%
Comment 166
   – Reduce Clause 183.7.1 overshoot/undershoot from 22% to 12%.





A. Ghiasi                                                               IEEE 802.3dJ Task Force                                                           13

## Page 14

Summary

The TDECQ/EECQ with 1T DFE reduces high TDECQ (FFE only) by ~ 1 dB and given that we have more
   powerful equalizer the TDECQ limit may need to be reduced
   – A TDECQ of 3.4 dB with DFE is equivalent to ~4.7 dB FFE
   – Feedback received from optics suppliers is that we should not reduce 3.4 dB TDECQ given that at higher
      TDECQ the TX OMA is increased
   – The feedback from DSP suppliers is that 3.4 dB/~4.7 dB TDECQ (DFE/FFE only) is tolerable, but we should
       reduce LR4 limit of 3.9 dB which will be equivalent to 5.5 dB
            •  Given that inner-FEC PMDs clasue 182 and 183 benefit from both DFE and higher SER level another reason why all
            these PMDs upper TDECQ limit should be reduced
   – The feedback from T&M is that may need to hold off any adjustment to TDECQ limit given that DFE limit
      and DFE reference point not yet implemented
Given the feedback received and the fact DSP can operate at ~4.7 dB TDECQ (FFE only) may want to
   keep the current 3.4 dB limit for lower optics cost and only reduce LR4 TDECQ from 3.9 dB to 3.5 dB
With DFE receiver 22% overshoot/undershoot are no longer needed and given real risk of error floor
   and clipping the limit should be reduced
   –  Limit for Overshoot/undershoot for DR-500, FR4-500, DR, and FR4, and LR4 all should be reduced to 12%.



TDECQ/A. Ghiasi                                                        IEEE 802.3dJ Task Force                                                           14

## Page 15

Thank You!





                                                                      IEEE 802.3dJ Task ForceTDECQ/A. Ghiasi                                                                                                                             15

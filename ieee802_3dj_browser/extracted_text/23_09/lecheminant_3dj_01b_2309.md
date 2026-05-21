# Physical measurements for TDECQ versus SER

## Page 1

Physical measurements for TDECQ versus
SER



Greg D. Le Cheminant and David Leyba Keysight Technologies
IEEE September Interim Meeting





                                                                                                                                                     1

## Page 2

Acknowledgements




• We would like to thank the following for their extensive work to measure and record the data
 used in this presentation:


• Penny Xu, affiliated with Innolight

• Yingping Dong, affiliated with SONT (David Wei, manager)

• Bell Huang and Brain Tian affiliated with Tac-GenRay





                                                                                                                                                       2

## Page 3

Background: TDECQ range compresses at high SER


                                              TDECQ (dB) versus SER for a wide range of transmitter
                                                                              7                                   quality


                                                                               6
• Transmitters that had a wide range

                                                                               5  of TDECQ (1.3 to > 6dB) measured
  at the common SER of 4.8e-4
                                                                               4
  (802.3bs, cd, cu, db) have a much

                                                                               3  narrower range of TDECQ as the
  target SER is increased
                                                                               2
• 0.5 to 2.5 dB
                                                                               1
• Typical spec limit for TDECQ is 3.5
                                                                               0
                                                                                     1.00E-04                                        1.00E-03                                        1.00E-02 dB (how much of the link budget is
  allocated to transmitter eye closure
 and dispersion)




                                                                                                      Series1         Series2         Series3         Series4         Series5         Series6
                                                                                                      Series7         Series8         Series9         Series10        Series11        Series12
                                                                                                     Series13        Series14        Series15        Series16        Series17        Series18
                                                                                                     Series19        Series20        Series21        Series22        Series23        Series24                                                                                                                                                       3

## Page 4

Background: TDECQ range compresses at high SER


Leyba and Le Cheminant: TDECQ versus high SER Limits:

https://grouper.ieee.org/groups/802/3/dj/public/adhoc/optics/0623_OPTX/leyba_3dj_optx_01a_230629.pdf

As SER increases, TDECQ range compresses. Does this represent behavior in real systems? Would two
transmitters that have different TDECQ at low SER, but similar TDECQ at high SER yield similar receiver sensitivities
observed at the high SER?


Liu and Fan: Study on the dependence of TDECQ on SER

https://grouper.ieee.org/groups/802/3/dj/public/adhoc/optics/0823_OPTX/liu_3dj_optx_01a_230829.pdf


Answers ‘yes’ to the above questions. Shows “that the dependence of TDECQ on symbol error rate (SER) is different
for different optical transmitter types, and a “worse” transmitter at low SER can become a “better” transmitter at high
SER. Some physical explanations are also provided. Overall, TDECQ is expected to continue to be a viable
performance metric for PAM4 at high SER”.

This presentation furthers the work by examining the behavior of physical transmitters and receivers
operating at high SER values to document correlation between TDECQ and receiver sensitivity


                                                                                                                                                       4

## Page 5

Collect PAM4 transmitters with a wide range of TDECQ performance




• Assume the TDECQ compression phenomenon is independent of the data rate, so we
  consider transmitters operating at any rate, but 53 Gbaud and 100+ Gbaud transmitters are
  preferred. Single-mode preferred, but multimode are also considered

• To demonstrate clear results, it is useful to have a wide range of transmitters in terms of
 TDECQ values (when measured at the common SER limit of 4.8e-4 using the 802.3cd
  reference receiver preset)

• Example: 1.5 dB, 2.5 dB, 3.5 dB. The TDECQ values do not need to be specific values,
  (bad transmitters are difficult to find)





                                                                                                                                                       5

## Page 6

Determine receiver sensitivity using the transmitters




• Connect each transmitter to a typical receiver. (We do not know much about what is inside
  the receivers and what equalization capability exists)

• Transmitter observed through very short, mid or long span fibers all provide useful
  information.

• The receiver sensitivity plot over a wide range of power into the receiver is useful. However
 we need a high-resolution analysis for the input power levels that result in SERs in the 5e-4
  to 1e-2 range.

• Record the receiver input power for SER at 5e-4, 1e-3, 5e-3 (or whatever range is easily
  achieved, approaching the lowest power that yields a valid SER result)

• Record the waveform (discussed later)

• Repeat the process for each transmitter



                                                                                                                                                       6

## Page 7

Record the waveforms




• Save the waveform file at the time the receiver sensitivity
 measurements are made. This allows additional TDECQ
  analysis with adjustments to the target SER as well as
  different equalizer lengths without having to measure the
  transmitter additional times.  (Example:
  File/Save/Waveform and select the .wfmx file type)

• Be sure to select the waveform at the input to the TDECQ
  reference receiver (such as CH1 or M8) and not the output
  function of the TDECQ reference receiver (such as F1)





                                                                                                                                                       7

## Page 8

Determining TDECQ at different values of SER



• The TDECQ virtual receiver is easily adjusted to allow
  different target SER’s
  •  If we determine receiver sensitivity at 5e-4, 1e-4, 5e-3 we need
    to determine TDECQ at the same 3 values
  • Adjust the SER to observe the TDECQ value at each setting
     • All TDECQ values can be determined from one waveform (stop
      acquisition to get stable results)
     • There is no need to re-acquire the waveform to generate new
    TDECQ values. This can also be done on a saved waveform (loaded
     back into the test instrument)
     • Record the virtual equalizer settings used (e.g. 5 taps etc.)





                                                                                                                                                       8

## Page 9

Correlating TDECQ and receiver sensitivity




• For each transmitter, we will have receiver
  sensitivity values at several SER limits

• For each transmitter we will have TDECQ values
  at the same SER limits

• We then plot receiver sensitivity versus TDECQ
  for each transmitter. There will be one plot for
 each SER limit
  • Example if there are three transmitters, we have one
    plot of Receiver sensitivity versus the three TDECQ
   values for the SER limit at 5e-4, one plot for SER
     limit of 1e-3, one plot for SER limit 5e-3





                                                                                                                                                       9

## Page 10

Individuals affiliated with three transceiver companies volunteered to
contribute experimental results



• Three 100G EMLs, back to back, and through 2km and 10 km fiber

• Three 100G FR4 transmitters (fiber span not reported)

• Three 100G FR4 transmitters (10km span)

• Three 100G SR8 transmitters (back to back)

• All TDECQ measurements made with the common 5-tap FFE reference equalizer except
 where noted





                                                                                                                                                      10

## Page 11

Experiment 1: Three 100G EML’s (53 Gbaud) direct connection to the
    receiver (TECQ)



• Receiver sensitivity (dBm)
 versus TECQ (dB)

• SER at 9.6 e-4

• Red line indicates ideal 1
 dB : 1dB correlation

• At “original” SER of 4.8e-4
 TECQ values 1.4, 1.8, 2.2
 dB reduced to plotted
 values of 1.2, 1.5, 1.9 at
 SER 9.8e-4

• TECQ based on 802.3cd
  5-tap FFE


                                                                                                                                                              11

## Page 12

Receiver sensitivity vs TECQ at SER 2e-3





                                                                                                                                                      12

## Page 13

Receiver sensitivity versus TECQ at SER 4.8 e-3

Receiver goes unlocked ~ -11.3 dBm OMA, highest observable SER 4.8e-3





                                                        Arrow magnitude indicates impact
                                                                      of 0.1 dB change in either TDECQ
                                                                 or receiver sensitivity





                                                                                                                                                      13

## Page 14

Experiment 2: Three 100G EML’s (53 Gbaud) through 2 km (1 TX) and 10
  km (2 TX) to the receiver (TDECQ)



• Receiver sensitivity
 versus TDECQ

• SER at 9.6 e-4

• Red line indicates ideal
 1 dB : 1dB correlation

• (At “original” SER of
  4.8e-4 TECQ values
  1.5, 2.5, and 3.5 dB

• TDECQ based on
 802.3cd 5-tap FFE

•



                                                                                                                                                             14

## Page 15

Receiver sensitivity vs TDECQ at SER 2e-3





                                                                                                                                                      15

## Page 16

Receiver sensitivity versus TDECQ at SER 4.8 e-3




• TDECQ at 4.8e-4
  for the three
  transmitters
  • 1.5, 2.5, 3.5

• TDECQ at 4.8e-3
  for the same three
  transmitters
  • 1.0, 1.7, 2.3





                                                                                                                                                           16

## Page 17

Experiment 3: Three FR4 EML transmitters with TDECQ range 1.5, 2.5,
  3.5 (at SER 5e-4)

                                         Receiver sensitivity versus TDECQ at SER 5e-4
                                                                                                    SER 1e-3
                                                       -10.4
                                                                                                                                               -11
                                                       -10.6
                                                                                                                                                      -11.2
                                                       -10.8• 2.1e-3 highest                                                                                                                -11.4
                                                     -11
                                                                                                                                                      -11.6 observable SER            -11.2
                                                                                                                                                      -11.8
                                                       -11.4
                                                                                                                                               -12                                                       -11.6
                                                       -11.8                                                                                          -12.2

                                                     -12                                                                                          -12.4

                                                       -12.2                                                                                          -12.6

                                                       -12.4                                                                                          -12.8
                                                           1.5     1.7     1.9     2.1     2.3     2.5     2.7     2.9     3.1     3.3     3.5        1      1.2     1.4     1.6     1.8     2      2.2     2.4     2.6     2.8     3

                                                            SER 2.1e-3
                                                                           -11.2

                                                                           -11.4

                                                                           -11.6

                                                                           -11.8

                                                                         -12

                                                                           -12.2

                                                                           -12.4

                                                                           -12.6

                                                                           -12.8

                                                                         -13

                                                                           -13.2                                                                                                    17
                                                                                0.8        1         1.2         1.4         1.6         1.8        2         2.2

## Page 18

Experiment 4: 100G FR4 10km span

     High TDECQ

                                            Receiver sensitivity vs TDECQ at SER 4.8 e-4                                                                                                     SER 1e-3
                                                              -9.4                                                                                         -10

                                                              -9.6                                                                                            -10.2

                                                              -9.8                                                                                            -10.4• TDECQ as high as
  5.6 dB (at SER                  -10.2-10                                                                                            -10.6-10.8

                                                          -10.4                                                                                         -11  4.8e-4) achieves a
 working link                          -10.6-10.8                                                                                            -11.2-11.4
                                                        -11                                                                                            -11.6
                                                          -11.2                                                                                            -11.8• Very good

                                                                                                                                                    -12  correlation at SER           -11.4 2  2.2  2.4  2.6  2.8  3  3.2  3.4  3.6  3.8  4  4.2  4.4  4.6  4.8  5  5.2  5.4  5.6                                                                                                                                                              1.5    1.7    1.9    2.1    2.3    2.5    2.7    2.9    3.1    3.3    3.5    3.7    3.9
  1.5e-3 (highest
                                             RX sens at SER 1.5e-3 (highest SER observable)
 observable SER)                                                                               -10.2

                                                                               -10.4

                                                                               -10.6

                                                                               -10.8

                                                                            -11

                                                                               -11.2

                                                                               -11.4

                                                                               -11.6

                                                                               -11.8

                                                                            -12

                                                                               -12.2
                                                                               -12.4                                                                                                     18
                                                                                   1.4     1.6     1.8     2      2.2     2.4     2.6     2.8     3      3.2     3.4

## Page 19

Experiment 5: Four multimode TX (53 Gbaud) direct to the receiver
   (TECQ)
                                                                 Senstivity_4.8e-4

                                                                      -8.2

• Receiver sensitivity                 -8.4                                                                                                                            Senstivity_3.8E-3
 versus TECQ                                                                                                                                -9.5                                                                      -8.6
• SER at 4.8e-4, 1e-3,
  3.8e-3 (break lock                    -8.8
  threshold)                                         -9
                                                          1   1.2  1.4  1.6  1.8  2   2.2  2.4  2.6  2.8  3   3.2  3.4  3.6  3.8  4   4.2
• Red line indicates ideal
 1 dB : 1dB correlation                             Senstivity_1e-3
                                                                      -8.8
                                                                                                                                                                      -9.7
                                                                                                                                     0          0.2         0.4         0.6         0.8        1          1.2         1.4• TDECQ based on
 802.3db 9-tap FFE                    -9
• Receiver sensitivity only

                                                                      -9.2  loosely correlated to
 TDECQ for any SER


                                                                      -9.4
                                                                     0.8     1      1.2     1.4     1.6     1.8     2      2.2     2.4     2.6     2.8                                                  19

## Page 20

Eye diagrams imply a wide range of transmitter quality

After TDECQ 9-tap FFE



• At SER 3.8e-3 a
 change of 0.64 to
  1.32 dB in
 TDECQ
  corresponds to a
 change of only
  0.14 dB in
  receiver sensitivity

• Eye quality is
  visibly different
  with almost no
  impact on receiver





                                                                                                                                                      20

## Page 21

Close up view of view of
waveforms



• Supplier indicates the
 multimode receiver uses a
  different DSP than what is used
  in the single-mode receiver
  (experiment set #1)





                                                                                                                                                      21

## Page 22

Conclusions




• At high SER TDECQ is a good predictor a transmitters impact on link budget (often better
  correlation than at the common 4.8e-4 SER)

• What do we do for spec setting? This implies that a wide range of transmitter quality (as
 gauged by TDECQ) should result in operating links

• We have not proven experimentally what happens for SER above 5e-3

• Based on existing technology, the highest SER achievable was ~5e-3, often lower
  • As input power to the receiver was decreased any lower, the link failed (one example: CDR
   unlocked)

• Tests used simple FFE in TDECQ reference receiver. What’s inside the real receivers? Do
 we need to update TDECQ reference receiver to align with current technology?





                                                                                                                                                      22

## Page 23

Thank you

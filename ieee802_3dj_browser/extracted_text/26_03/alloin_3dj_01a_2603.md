# OMAouter measurement with SSPRQ

## Page 1

OMAouter measurement with SSPRQ


      Laurent Alloin, Eric Maniloff, Amitkumar Mahadevan
                           Ciena





IEEE 802.3dj                                                                                                                                                                                                   1

## Page 2

Supporter list


-  Guangcan Mi, Huawei
-  Mike Dudek, Marvell
-  Pavel Zivny, Multilane





  IEEE 802.3dj                                                                                                                                                                                                   2

## Page 3

Summary

      -  𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measurement per SC180.9.5 is specifically tailored to a PRBS13Q sequence.
      However, for TDECQ, computation of both 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 and 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄 is done with SSPRQ.
     The various possible interpretations of SC180.9.5 for an SSPRQ signal may lead to
       different results, unless specified unambiguously.

     -  This presentation specifically selects one possible way to compute 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 with SSPRQ.





  IEEE 802.3dj                                                                                                                                                                                                   3

## Page 4

Outline


-  IEEE definitions of 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 per SC180.9.5
-  Difference of PRBS13Q and SSPRQ sequences
-  𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measurement interpretation
-  Results for 3 modules reported in
   https://www.ieee802.org/3/dj/public/25_09/alloin_3dj_01b_2509.pdf
-  Impact of different averaging schemes on SSPRQ
-  Proposed editorial changes
-  Conclusion / recommendation





  IEEE 802.3dj                                                                                                                                                                                                   4

## Page 5

𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measurement




𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 is measured on a
PRBS13Q or SSPRQ per
Table 180–14

However, SC180.9.5 is
tailored around the
PRBS13Q signal structure !





        IEEE 802.3dj                                                                                                                                                                                                   5

## Page 6

PRBS13Q vs SSPRQ

 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 is measured on a PRBS13Q or SSPRQ per Table 180–14 , looking for runs of 6
 zeros and 7 ones

 • PRBS13Q is asymmetrical and has only 1 run of 6 zeros, and 1 run of 7 ones

 • SSPRQ is symmetrical and has the following run length distribution of both zeros and
   ones:

           run length     14       13       12       11       10       9        8        7        6
            # runs       1        3        1        3        4        3        8       16       20

 Averaging 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 on multiple runs of PRBS13Q, or using multiple points of the SSPRQ
 sequence that satisfies the minimum run length condition is desirable to average the
 impact of additive noise in the estimate.

 However, considering different runs of the SSPRQ or applying different averaging
 schemes may lead to slightly different OMA estimates.





  IEEE 802.3dj                                                                                                                                                                                                   6

## Page 7

𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measurement interpretation

Measuring 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 is to a first order equivalent to evaluating the step response of a module

Evaluating it systematically after 2 or 3 UI of a given pattern length (red arrow) will give us a different result than if we
average only the position 7 (purple arrow) of all patterns of length > 9, or at position 12 (green arrow) of the longest run
length of 14 of the SSPRQ sequence, or yet an average of these estimates. All positions are valid and can be understood
as compliant to SC 180.9.5. or not depending on its various possible interpretations!

                                                                                  -  Should we use only runs of 6 zeros, and
                                                     7 ones excluding all others?

                Step response                                                -  Should we use all runs > 6 for both zeros
                                                 and ones (SSPRQ is symmetrical) and all
                                                         the symbols in those runs excluding the
                                                                               first 2UI and last 2UI?

                                                                                  -  Should we use all runs > 6, but only
                                          𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟      averaging symbols of those runs at the
                                               at 12 UI                                                        3rd and 4thUI after the transition?                      𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟                                   𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟
                         at 2/3 UI                                       at 7 UI

               IEEE 802.3dj                                                                                                                                                                                                   7

## Page 8

𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measurement with PRBS13Q





      𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measured on a PRBS13Q benefits from some “alternating” patterns that break the
      impact of a long tail impulse response on the 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 estimate, especially when a
       reflection is constructive (systematic tail >0) or destructive (systematic tail <0)

      However, the PRBS13Q pattern is fixed; averaging across sequences will not further reduce
      the residual impact of the long tail in the 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 estimate.

  IEEE 802.3dj                                                                                                                                                                                                   8

## Page 9

𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measurement with SSPRQ
   With SSPRQ, patterns preceding runs of length 6/7 of threes and zeroes are not only
   alternating, but they vary across a full SSPRQ sequence length

  Number of runs of length 6 or more in SSPRQ: 59



Average is
close to zero
mean



    𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measured on a SSPRQ benefits from truly “alternating” patterns that break the impact of
   a long tail impulse response on the 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 estimate, especially when a reflection is constructive
     (tail >0) or destructive (tail <0)





             IEEE 802.3dj                                                                                                                                                                                                   9

## Page 10

𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 measurement interpretation

Convolving an impulse response with zero mean                                 Module impulse response
random preceding symbol patterns of SSPRQ equates
to zeroing out pre- and post-cursors of the impulse                                                                                     Flip it in time                                           One Maskresponse thereby eliminating the impact of the
                                                                                                          Reflection tail
reflections altogether!

Which is what leads to 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 and 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄
being eventually potentially different !
                                                               Zero out
                                                                  precursors > 3, if
                                                            any


                                                                              Step response


                                                                             𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟    𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄
                            Zero out
                              postcursors > 3


                                                       Integrate

            IEEE 802.3dj                                                                                                                                                                                                  10

## Page 11

𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 estimate with SSPRQ / PRBS13Q

For 3 modules reported in https://www.ieee802.org/3/dj/public/25_09/alloin_3dj_01b_2509.pdf

𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 estimate based on PRB13Q remains close to the SSPRQ estimate, despite its pattern being
non-random. The 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 estimate deviates significantly for module # 1 and #3 from the 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄


                       Module          #1      #2      #3

                        Txpower           4.10     4.10     4.10   dBm
                   𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓 (SSPRQ)      3.13     3.28     3.37   dBm
                   𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓(PRBS13Q)     3.18     3.30     3.37   dBm
                 𝑶𝑴𝑨𝑻𝑫𝑬𝑪𝑸 (SSPRQ)     2.49     3.25     3.93   dBm

                   𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓 (SSPRQ) -
                 𝑶𝑴𝑨𝑻𝑫𝑬𝑪𝑸 (SSPRQ)     0.64     0.02     -0.56   dBm
   Note: 𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄  is measured here after the FFE with DFE tap b = 0
   Note: OMA with SSPRQ is measured using all runs > 6, but only averaging symbols of those runs at the
   3rd and 4thUI (C1 option –next slides)

              IEEE 802.3dj                                                                                                                                                                                                  11

## Page 12

Impact of different averaging of runs of SSPRQ

Applying different averaging schemes on the SSPRQ sequence may yield slightly different estimates:
• Column 1 (C1): average of 3rd& 4th UI OMA estimate of all runs of 6+ consecutive symbols
•  C3 to C11: average of all runs of a given length, with all symbols within the run except the first & last 2 UIs
•  C12 (avg of runs): the average of the averages of all runs of C3 to C11
•  C13 (avg of all seq) : the average of the averages of all runs of C3 to C11 weighted by the number of run
  occurrences of each length in the SSPRQ pattern


     OMAouter [dBm]       run length     14       13       12       11       10       9        8        7        6       avg of runs      avg of all seq   OMAFFE
  avg runs6+(3rd,4thUI only)    # runs       1        3        1        3        4        3        8       16       20
            3.14           Mod#1      2.81      2.92      3.02      2.95      2.96      2.99      3.02      3.08      3.11         2.99             3.01              2.50
            3.25           Mod#2      3.14      3.21      3.27      3.16      3.20      3.22      3.18      3.24      3.25         3.21             3.21              3.11
            3.33           Mod#3      3.48      3.45      3.40      3.39      3.38      3.44      3.33      3.38      3.39         3.40             3.39              3.93

C1: strict interpretation of CL 180.9.5 looking at the 3rd and 4th UI only of each run, regardless of the run length of the
SSPRQ sequence = windowing channel impulse response to ~6UI
C12 (avg of runs) or alternatively C13 (avg of all seq) does not yield a too much different estimate, even though they do
 take into account, in the average, symbols that fall outside of this window.
𝑂𝑀𝐴𝑇𝐷𝐸𝐶𝑄 differs from all these results by a large amount and is closest to 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 estimate on the longest run (14),
 with the exception that it discards the first 12 UI or so in the average





               IEEE 802.3dj                                                                                                                                                                                                  12

## Page 13

Proposed editorial changes





  Proposed exception:

  “When measured with SSPRQ, 𝑂𝑀𝐴𝑜𝑢𝑡𝑒𝑟 is measured as the difference between the
  average optical launch power level P3, measured over the central 2 UI of the first 7 UI of
   all runs of 7 threes or more, and the average optical launch power level P0, measured
  over the central 2 UI of the first 6 UI of all runs of 6 zeroes or more.”





  IEEE 802.3dj                                                                                                                                                                                                  13

## Page 14

Conclusion / Recommendation

Even though different averaging schemes yield a similar result in this case, it probably is
worth clarifying what the expectation should be when applying SC 180.9.5 onto an SSPRQ
sequence, since it is left to the implementer's interpretation.

A proposal is formulated to consider looking at around the 3rd and 4th UI only of all runs of
length of 7 threes or more, and all runs of 6 zeros or more.

The strict interpretation of CL 180.9.5 looking at around the 3rd and 4th UI only of each run,
regardless of the run length of the SSPRQ sequence, precisely yields the desired outcome of
eliminating the reflections that may impact the OMA estimate of the ideal PAM4 signal
against which we need to derive the TECQ penalty.

It may not have been what was initially intended, but as baud rates increase and channel
impairments with long ISI tail become more determinant, it appears to be a practical way of
dealing with its impact.





  IEEE 802.3dj                                                                                                                                                                                                  14

## Page 15

Thank you





IEEE 802.3dj                                                                                                                                                                                                  15

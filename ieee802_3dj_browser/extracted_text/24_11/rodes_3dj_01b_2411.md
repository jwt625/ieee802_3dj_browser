# Transceiver Module Data in support of comments #396 and 397 against D1.2

## Page 1

TRANSCEIVER MODULE DATA
IN SUPPORT OF COMMENTS
#396 AND 397 AGAINST D1.2





Roberto Rodes, Coherent

## Page 2

INTRODUCTION



▪  This presentation is in support of comments #396 and 397 against Draft 1.2 on
  TECQ/TDECQmax TBD specs
▪  This presentation responds to the task force's request for real-world 200G/lane module data.
▪  Module data with >3.4dB TECQ was used to:
    •  Evaluate test equipment repeatability of TECQ
    •  Measure receiver post-innerFEC BER waterfall
    •  Measure Codeword error distribution at Rx Sensitivity
▪  Additional module data on same Tx and Rx with and w/o innerFEC to:
    •  Compare TECQ vs SER
    •  Compare Rx sensitivity
▪  Future discussion on TDECQ improvement: Histogram spacing





                                                                                                                                                                  2

## Page 3

HIGH TECQ MODULE TESTING WITH
INNER FEC





                                                                                                                                                                  3

## Page 4

HIGH TECQ MODULE AT 200G/LANE
                                                      CH      SER     TECQ      Ceq
                                                                      0       9.60E-03      4.95        1.41   ▪800G-FR4 module with inner FEC                                                                      0       6.00E-03           -          1.43
  ▪115GBd                                                       1       9.60E-03      3.72        1.31
  ▪SSPRQ                                                       1       6.00E-03      4.18        1.35
   ▪15-tap TECQ                                                  2       9.60E-03      4.39        1.34
                                                                      2       6.00E-03      4.47        1.36   ▪All lanes > 3.5 dB TECQ @ 9.6e-3 SER                                                                      3       9.60E-03      3.54        1.25
                                                                      3       6.00E-03      3.99         1.3
        Lane0                  Lane1                   Lane2                                                                              Lane3





                                                                                                                                                                  4

## Page 5

IS TECQ TEST REPEATABILITY AT HIGH SER AN ISSUE?


          TECQ testing in the DCA shows good repeatability with ~+/-0.15 dB variation


                        CH         Iteration       SER       TECQ        Ceq
                            0           1         9.60E-03       4.95         1.41
                            0           2         9.60E-03       5.16         1.39
                            0           3         9.60E-03       4.99         1.44
                            0           4         9.60E-03       4.96         1.43
                            0           5         9.60E-03       5.05         1.43
                            1           1         9.60E-03       3.72         1.31
                            1           2         9.60E-03       3.51         1.31
                            1           3         9.60E-03       3.55         1.35
                            1           4         9.60E-03       3.45         1.29
                            1           5         9.60E-03       3.53         1.29





                                                                                                                                                                  5

## Page 6

WATERFALL POST INNER FEC BER

    All receivers show < 1e-6 BER the SRS spec limit of -1.2* dBm





 *assumes proposed SECQ/TECQmax= 3.4dB                                                                                                      6

## Page 7

POST FEC PERFORMANCE               Codeword error ratios measured 2dB margin to SRS spec





                                           All lanes show good codeword error ratio with margin  7

## Page 8

TDECQ WITH AND WITHOUT INNER
FEC





                                                                                                                                                                  8

## Page 9

COMPARING TECQ FOR SAME TX WITH & W/O INNER FEC
                                                            800G-FR4 module lane#3

  Different module than previous section to meet TECQ with and
 w/o inner FEC

 Using same 4.8e-4 will make innerFEC spec significantly more
  challenging for the same Tx

 SER of 6e-3 shows a similar TECQ value when operating at
 innerFEC baudrate compared to no innerFEC at 4.8e-4



          Baudrate    SER     TECQ     Ceq
         107GBd     4.8e-4       3.11        1.14
         115GBd     4.8e-4       4.41        1.57
         115GBd      6e-3       2.81        1.57
         115GBd     9.6e-3        2.6         1.6





                                                                                                                                                                  9

## Page 10

RX PERFORMANCE WITH AND WITHOUT INNER FEC. RX SENSITIVITY


   Same 800G-FR4 module is tested with and without innerFEC in loopback configuration.
    Reducing Rx OMA until lane#3 hits same BER (1e-5) on both configurations.
    The same receiver, shows ~2dB better Rx sensitivity with the Transmitter when using innerFEC.
   TECQ , which correlates with Rx sensitivity, should reflect that improvement.



                               preKP4 BER                                      preKP4 BER
                               without Inner FEC                                      with Inner FEC





      Lane#3 Rx OMA= -3.2 dBm                                   Lane#3 Rx OMA= -5.1 dBm



                                                                                                                                                                 10

## Page 11

FUTURE TDECQ DISCUSSION: HIDDEN MARGIN OF TDECQ, HISTOGRAM SPACING
 TDECQ Reference receiver ONLY considers the outlier samples of the eye.
  Therefore, histogram spacing has a very large impact on TDECQ value.
  Future work: Consider using entire eye center, or reduce spacing of the windows

                                    10% UI
                                                                                           5% UI





                                                                                                                                                                 11

## Page 12

CONCLUSION



▪  Receivers do work with TECQ = 3.4dB when using innerFEC
▪ DCA testing shows good repeatability
▪ Same Transmitter shows 0.5dB TECQ improvement when using innerFEC and 9.6e-3 SER,
   while the receiver sensitivity performance improved by 1.9dB
▪ SER target of 9.6e-3 does not overly reduce the TECQ value





                                                                                                                                                                 12

# Test Symbol Error Extrapolation

## Page 1

Test Symbol Error Extrapolation


Addressing comments: 226 296 106


Eric Maniloff – Ciena
Mike Dudek – Marvell
Guangcan Mi - Huawei
Adee Ran – Cisco
Roberto Rodes – Coherent




802.3dj interim

May, 2026 Munich, Germany




                                                                                                                   IEEE 802.3dj

## Page 2

Overview



•  Clause 180.9.15 calls out extrapolation of the measured symbol errors in order to reduce test
   time.
       •  This is an informative note, not replacing the normative FLR requirement.


•  Since the symbol error bin probabilities are not likely to be linear, extrapolation beginning at
   the measured 1 symbol-error/block probability will reduce the accuracy of the extrapolation


•  Two related comments were submitted on Clause 180.9.15 on D3.0 with different solutions,
   the intent of this contribution is to facilitate comment resolution.


•  Additionally, a related comment on the electrical spec was submitted, pointing to the optical
   definition for guidance.


•  Current text:





                                                                                                                                                                                                          2
                                                                                                        IEEE P802.3dj

## Page 3

Receiver Error mask





                                                                                                                                                                                                          3
                                                                                                        IEEE P802.3dj

## Page 4

Related Electrical Comment



• A related comment on extrapolation in Annex 176C was contributed


•  This comment should be addressed along with the optical comments.





                                                                                                                                                                                                          4
                                                                                                        IEEE P802.3dj

## Page 5

More details

•  Data points with test blocks containing > 2 of a symbol error count are used to extrapolate
      •  Currently this is done from 1 to n where n is the largest bin with > 2 counts of a n symbol
        errors/test block
      •  This results in inaccurate extrapolation


• Comment 226 proposes using the 4 points with the highest number of symbol errors > 2 counts
      •  Extrapolation uses bins n-3 to n instead of 1 to n


• Comment 296 proposes using points with probability ≤ 1e-6
      •  This will result in varying numbers of points, typically 3


•  ran_3dj_elec_01_240822 analyzed Symbol Error histograms with added Tx jitter versus LPF BW
      •  https://www.ieee802.org/3/dj/public/adhoc/electrical/24_0822/ran_3dj_elec_01a_240822.pdf


• Key points from data
      •  With random errors the slope becomes steeper as bin count increases
      •  With added jitter the slope can become less steep as bin count increases

                                                                                                                                                                                                            5
                                                                                                          IEEE P802.3dj

## Page 6

Example of current definition


                                                                   •  The figure shows the Symbol error mask in
                           DUT / Interface Mask
    100                                                black


    10-2
                                                                   •  The blue line shows expected probabilities for a

    10-4                                    DUT BER of 2e-4 assuming random errors
H(k)                                                                        •  For a 1 min test ~4 instances of 12 symbol
    10-6
Probability                                                           errors are expected for a single lane 212G    10-8                                                          interface



   10-10
                                                                   •  The red line is a linear fit from 1 to 12 symbol
   10-12         Mask for p=1 Interface                                    errors              DUT (BER=2.0e-04)
                          Fit on DUT k=1-12                                                      •  This is the extrapolation defined in D3.0
            1    2    3    4    5    6    7    8    9   10   11   12   13   14   15  16+
                             Number of Symbol Errors (k)





                                                                                                                                                                                                           6
                                                                                                         IEEE P802.3dj

## Page 7

DUT / Interface Mask
                                                                                                                                                  100
Improved fitting
                                                                                                                                                                       10-2



                                                                                                                                                                       10-4
•  Only using the bins with the highest symbol                                                                    H(k)
                                                                                                                                                                       10-6
   errors for the extrapolation will improve the fit
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           Probability                                                                                                                                                                       10-8

•  For a BER of 2e-4 with random errors bin 12 has
                                                                                                                                                                        10-10
  an expected count of 4 events

                                                                                                                                                                                                                                                              for                                                                                                                                                                                  p=1                                                                                                                                                                                                                                             Interface
                                                                                                                                             DUT                                                                                                                                                                                               (BER=2.0e-04)      •  Top: Fit using k = 10-12, based on bin 12                                                10-12         Mask                                                                                                                                                                                                                                                                    Fit on                                                                                                                                                 DUT                                                                                                                                                                                                   k=10-12
       having > 2 occurrences                                                                                       1    2    3    4    5    6    7    8    9   10   11   12   13   14   15  16+
                                                                                                                                                     Number of Symbol Errors (k)
                                                                                                                                   DUT / Interface Mask
                                                                                                                                                  100

•  Bottom plot:                                                                                                                                                                       10-2
      •  Fit on k= 9-11, since bin 12 has ≈33%
        probability of ≤ 2 counts                                                                                          10-4
                                                                                                                                                                                                                                                                                            H(k)
                                                                                                                                                                       10-6
•  Both extrapolations are an improvement                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            Probability                                                                                                                                                                       10-8
      •  Using a criteria of 3 counts for the highest bin

                                                                                                                                                                        10-10       allows for more variability than is desirable

                                                                                                                                                                        10-12         MaskDUT (BER=2.0e-04)for p=1 Interface
                                                                                                                                                                                                                                                                    Fit on DUT k=9-11

                                                                                                                                                        1    2    3    4    5    6    7    8    9   10   11   12   13   14   15  16+         7
                                                                                                        IEEE P802.3dj                                             Number of Symbol Errors (k)

## Page 8

Highest Bin statistical variation





                                                                                                                                    DUT / Interface Mask
•  Because the points used in current definition are
                                                                                                                                                    100
  those with only 3 events, there will be variations in

                                                                                                                                                                          10-2   last point


                                                                                                                                                                          10-4
                                                                                                                                                                                                                                                                                                H(k)
• On the right curves for a 2E-4 BER are shown, with                                                                                                                                                                          10-6
   bin 12 being a 10% probability (mean = 4, ≥ 6                                                                                                                                                                                                Probability
  counts ~12% probability)                                                                                                10-8

                                                                                                                                                                           10-10



                                                                                                                                                                    Mask for p=1 Interface•  Using 3 counts in highest bin allows too much                                       10-12        DUT (BER=2.0e-04)
   variability                                                                                                                                                                                                                        Fit on DUT k=10-12
                                                                                                                                                          1    2    3    4    5    6    7    8    9   10   11   12   13   14   15  16+
                                                                                                                                                      Number of Symbol Errors (k)

• Recommend truncating the data for extrapolation
   to > 9 counts





                                                                                                                                                                                                          8
                                                                                                        IEEE P802.3dj

## Page 9

Impact of correlated errors



•  In ran_3dj_elec_01a_240822 the impact of correlated errors on the symbol error distribution is
  considered
      •  Tx jitter is used to generate correlated errors.
      •  https://www.ieee802.org/3/dj/public/adhoc/electrical/24_0822/ran_3dj_elec_01a_240822.pdf


•  The change in slope can be used to evaluate performance



                                              rodes_3dj_02a_2605 provides data showing the
                                                impact of slope on extrapolations:
                                                                  https://www.ieee802.org/3/dj/public/26_05/rodes_3dj_02a_2605.pdf

                                          Key message is that in addition to ensuring that the
                                           measured data extrapolates to meet the symbol
                                                        error requirements at bin 16,  it is also useful to
                                              check that increasing slope isn’t going to cause a
                                                               failure.




                                                                                                                                                                                                          9
                                                                                                        IEEE P802.3dj

## Page 10

Updated definition


•  Replace





•  With


•  Note – In order to predict whether a receiver meets the BLER requirement in a short test time,
   extrapolation of the measured histogram (see 174.A.9.3) to Hm(16) can be performed. One way of
   doing this is using a linear fit of log10(Hm(k)) for k = (n-2) to n, where these values of k are the three
   highest bins having a count of 10 or more. If the slope of the histogram over the measured bins is
   increasing, it can be an indication of not meeting the BLER requirement. To verify that the slope is not
   increasing, the values of (log10(Hm(k))-log10(Hm(4))/(k-4) should be less than (log10(Hm(4))-
   log10(Hm(2))/2 for k greater than 4.





                                                                                                                                                                                                     10
                                                                                                        IEEE P802.3dj

## Page 11

Summary



•  The current approach to extrapolation defined in 180.9.15 using all bins with > 2 symbol error
  counts does not provide accurate extrapolation


•  Language is proposed to modify the extrapolation:
      •  Only bins with ≥ 10 counts are included
      •  Only the 3 highest bins measured are used in the extrapolation
      •  An additional test to verify that the slope is decreasing is described



•  This update does not modify the normative requirement, but does improve the definition in the
   informative note





                                                                                                                                                                                                     11
                                                                                                        IEEE P802.3dj

## Page 12

Thanks!





                                                                                                                                                                                                   12
                                                                                                     IEEE P802.3dj

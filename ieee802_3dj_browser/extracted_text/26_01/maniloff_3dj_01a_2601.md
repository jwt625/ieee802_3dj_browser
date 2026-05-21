# Symbol Error Probabilities for Functional Interface Testing

## Page 1

Symbol Error Probabilities for Functional Interface Testing


Supporting Comment 2



 Eric Maniloff – Ciena
 Chris Cole - Coherent

 IEEE P802.3dj





 January, 2026  Austin, Texas





                                                                                                                   IEEE 802.3dj

## Page 2

Overview / Related comment



•  The transmitter Functional Symbol Error histogram was introduced in 802.3dj D2.1
      •  https://www.ieee802.org/3/dj/public/25_07/cole_3dj_01b_2507.pdf


•  The symbol error mask was updated in 802.3dj D2.2 based on concerns about test
   time/ unreasonably small probability values for higher Symbol Error bins
•   - Test time was undefined, but intent is to specify this as discussed in
  cole_3dj_01_2601



    The flat symbol error mask in the current
     spec would potentially allow multiple
     uncorrectable codewords – requiring
     zero counts for higher symbol errors than
     would be expected based on the test
     time resolves this issue





                                                                                                                                                                                                          2
                                                                                                        IEEE P802.3dj

## Page 3

Overview



•  The FEC Histogram test measures the number of corrected symbols per FEC codeword
      •  For example, 802.3 RS(544,514,10) codewords have 544 10-bit symbols and can correct up to 15
       errored symbols
      •  The FEC histogram test allows screening based on a maximum number of symbol errors expected
        within the measurement time


•  The Transmitter functional symbol error histogram defined in clause 180.9.9 provides symbol
   error probability mask intended to screen transmitters
      •  This is a lane-based test at 212.5 Gb/s
      •  With 1.5dB power margin the BER is specified at 2.4E-5
      •  In D2.3 the test time is undefined, and higher bins are defined based on a 10x higher BER


• FEC Histogram tests can be used to test individual interfaces to ensure they are meeting their
   allocated error contributions


•  Curves in this contribution show the behavior of these histograms assuming random errors



                                                                                                                                                                                                          3
                                                                                                        IEEE P802.3dj

## Page 4

Example of Probabilities



  •  The Functional test is defined with 1.5dB margin, at a 2.4e-5 BER

                                                           To deal with low probability values the
                     Symbol Error Probabilities for RS(544, 514, 10)                   Transmitter functional symbol error mask
                                                                    (Table 180-18) values for > 8 Symbol errors
                                                         were replaced with a value corresponding to
                                                        16 symbol errors/codeword for a 2.28e-4    10-5
                                             BER in D2.2.



   10-10
                                                                                                                      Probabilities for a 2.4E-5 BER                                     x   x   x   x   x   x   x   x

   10-15Probability



   10-20




   10-25                 BERin                      =                            2.40e-05
                 BERin                      =                            2.28e-04                                         Values ≥ 9 should
                                                       have zero counts
            2         4         6         8         10        12        14        16
                              Number of Symbol Errors





                                                                                                                                                                                                             4
                                                                                                           IEEE P802.3dj

## Page 5

Expected Time to Observe Codeword with j Errors for RS(544, 514)
    Expected time to one error:                             1020       BERin = 2.40e-05
                                                                                                      1 Second
                                                                                                      1 Minute
                                                                                                      1 Hour
                                                                                                  1015       1 Day
                                                                                     FEC Limit
•  The chart shows the expected time to observe one
                                                                                                  1010  codeword with 1 ≤ j ≤ 16 symbol errors at 212Gb/s                                            (seconds)
                                                                                                                                                                                  Time                                                                                                                                                           1 Day
•  For the Transmitter Functional Test, Symbol errors of        105                                                           1 Hour

                                                                                                                                                        1 Minute  ≥ 8 aren’t required for reasonable test times.                                                                                                                                                                                                                                                                                                                                                                     Expected
      • A 1 minute test time is being proposed for this test            100                                                         1 Second


•  For longer term tests, histograms can be considered          10-5                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            Uncorrectable
   for analysis of various interfaces                                                                                              0       2       4       6       8       10      12      14      16
                                                                                       Number of Symbol Errors in Codeword (j)

                                   Symbol Errors Expected Count
                                          1          2.7E+08
      Expected symbol error                                          2          1.7E+07                                Note: If an RS FEC decoder is used to measure
       count for a 60s test for a       3          7.6E+05                                 the symbol errors, 16 is likely not available
       pre FEC BER of 2.4e-5        4          2.5E+04
                                          5          6.4E+02
                                          6          1.4E+01
                                          7           2.5E-01
                                          8           4.1E-03
                                                                                                                                                                                                                       5
                                                                                                                     IEEE P802.3dj

## Page 6

Issues with current 802.3dj mask



•  Symbol error bins 1-8 are defined based                     Expected Time to Observe Codeword with j Errors for RS(544, 514)
                                                                                                                                                      1 Day
  on a 2.4e-5 BER                                                                  BERin = 2.28e-04                                                                                                 1 Second
                                                                                          104       1 Minute                                             1 Hour
                                                                                                 1 Hour
•  Symbol error bins 9-16 are assigned the                             1FECDayLimit                                           1 Minute                                                                                          102
  same probability as bin 16 for a BER of

                                                                                                                                                   1 Second   2.28e-4                                                                                                                                                                                                                                                                                                                       (seconds)                                                                                          100
      •  The bins that result in uncorrectable                                        Time
      codewords are defined in a way that                          10-2
       allows higher counts                                                                                                                                                                                                                                                                                                                                                    Expected
                                                                                                      10-4

•  In a one-day soak, ~four 16 symbol-error
   (ie uncorrectable) codewords would pass                   10-6                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            Uncorrectable
   the test.                                                                         0       2       4       6       8       10      12      14      16
                                                                                   Number of Symbol Errors in Codeword (j)

•  Codewords with > 16 symbol errors have
  no limit applied




                                                                                                                                                                                                          6
                                                                                                        IEEE P802.3dj

## Page 7

Long term histogram tests



 •  Symbol error histograms have been discussed for longer term testing
       •  This type of acceptance test can be used to pre-emptively identify situations with symbol errors
       beyond allocations


 •  This can be considered as an informative Annex
       •  This can be considered for inclusion in 802.3dj (≥3.0) if there is sufficient interest

                10-6                                  10-5                            2.92x10-4
       Expected Time to Observe Codeword with j Errors for RS(544, 514)                Expected Time to Observe Codeword with j Errors for RS(544, 514)                Expected Time to Observe Codeword with j Errors for RS(544, 1514)Day
   1040       BERin = 1.00e-06                                                           1025       BERin = 1.00e-05                                                                 BERin = 2.92e-04
             1 Second                                                                        1 Second                                                                104       1 Second                                            1 Hour
             1 Minute                                                                         1 Minute                                                                         1 Minute
             1 Hour                                                                           1 Hour                                                                           1 Hour
                                                                                         1020       1 Day                                                                           1 Day             1 Day
   1030      FEC Limit                                                            FEC Limit                                                                102      FEC Limit                                           1 Minute

                                                                                         1015
                                                                                                                                                                                                                               1 Second(seconds)                                                                                                                                                                                                                                                                                                                                                                   (seconds)                                                                                                                                                                                                                                                                                                                                                                    (seconds) 100

                                                                                         1010                                                                                                                                                                                                                                                                                                                                    TimeTime 1020                                                                                                                                                     Time
                                                                                                                                                                                                 10-2
                                                                                                                                                  1 Day
                                                                                      105                                                           1 HourExpected   1010                                                                                                                                                                                                                                                                                                           Expected                                                              1 Minute                                      Expected
                                                                                                                                                                                                 10-4                                                                  1 Day                                                                        1 Second
                                                                  1 Hour             100                                                                1 Minute
                                                               1 Second
   100                                                                                                                                                                                         10-6                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               Uncorrectable            10-5                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    Uncorrectable                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      Uncorrectable

      0       2       4       6       8       10      12      14      16              0       2       4       6       8       10      12      14      16              0       2       4       6       8       10      12      14      16
                Number of Symbol Errors in Codeword (j)                                 Number of Symbol Errors in Codeword (j)                                 Number of Symbol Errors in Codeword (j)

                                                                                                                                                                                                            7
                                                                                                          IEEE P802.3dj

## Page 8

Summary



•  Details of the concerns with the current probability mask in the Transmitter functional symbol
   error histogram test are shown


•  Expected time to symbol error count can be used to determine which values are reasonable to
   include in 802.3dj


•  Longer term tests using FEC symbol histograms are presented
      •  This is an area that may be worth including in 802.3 to standardize this test type
      •  Other standards organizations will look to 802.3 for guidance on these tests





                                                                                                                                                                                                          8
                                                                                                        IEEE P802.3dj

## Page 9

Thanks!





                                                                                                                                                                                                       9
                                                                                                     IEEE P802.3dj

# Noise Measurements: more details re. ad-hoc (RINxOMA, others)

## Page 1

Noise Measurements:
more details re. ad-hoc on RINxOMA, others

802.3dj meeting in Montreal



Pavel Zivny, Tektronix

2024/07/08   zivny_3dj_01a_2407

## Page 2

Agenda

• Noise measurements: measurement flat area selection
• [backup: Instrument noise compensation]





        2024/07  zivny_3dj_01_2407              Noise measurements: more details re. ad-hoc on RINxOMA, others                                         2

## Page 3

Motivation

• The measurement of noise on 100+ GBd waveform is needed in several places – SNDR,
 RINxOMA, etc.

• Using the RINxOMA example from ad-hoc’s presentation
  "Noise measurement for RIN, re johnson_3dj_03a_2405" as an example, we show a practical
  noise measurement extraction

• This and other additional info are some of the information on what the instrumentation can do
  and what we can call "acceptable compensation" needs clarifying which this presentation will
  provide, see zivny_3dj_01a_2405 .





           2024/07  zivny_3dj_01_2407              Noise measurements: more details re. ad-hoc on RINxOMA, others                                         3

## Page 4

Noise measurement

• In the original example there is no
  significant slope in the ‘flat area’ – the
  noise measurement across 2UI with
 one histogram is not impacted by a
  zero slope
                                                                                Figure 180—11—Example power levels Po and P3 from PRBS13Q test pattern





        2024/07  zivny_3dj_01_2407              Noise measurements: more details re. ad-hoc on RINxOMA, others                                         4

## Page 5

Noise measurement
 in presence of slope





                                                                                                Figure 180-11 Example power levels P0 and P 3, from PRBS13Q test pattern
                                                                                                                                                                      N’3• Compare the original (top right) to the                                                                                                      0.18"
  picture on the right, where the signal
  exhibits slope over the flat areas:
  the sensitivity of the noise
                                                                                                                 N’0 measurement to the slope of the ‘flat                                0.21"
  area’ is clearly visible; the measured
  ‘noise’ incorrectly appears higher                Figure 180—11—Example power levels Po and P3 from PRBS13Q test pattern



        2024/07  zivny_3dj_01_2407              Noise measurements: more details re. ad-hoc on RINxOMA, others                                         5

## Page 6

Example of the noise measurement corrected
for the slope of the ‘flat area’


• Example of the corrected
 measurement:
  the distributions are collected in a
  sample-interval wide histograms;

                                                                                                                                      N3• Then aligned by mean…                                                                                                                                                       0.16"

                                                                                            N0• … then measured (or measured                                                     0.16"
  separately, then combined; etc.)





        2024/07  zivny_3dj_01_2407              Noise measurements: more details re. ad-hoc on RINxOMA, others                                         6

## Page 7

Acquisition method comment



• The ‘aligned means’ of narrow
  distribution can be additionally
  beneficial to sampling oscilloscopes,
 which might acquire
  the distribution                                                                                                                                      N3                                                                                                                                                                                                                                                0.16"  area separately

                                                                                            N0                                                                                                                                                                       0.16"• Although sampling oscilloscopes can
  acquire 0 width columns, in order to
  avoid local distribution minima it’s
                                                                                 Figure 180—11—Example power levels Po and P3 from PRBS13Q test pattern  desirable to acquire in several places
  or across a wider area


        2024/07  zivny_3dj_01_2407              Noise measurements: more details re. ad-hoc on RINxOMA, others                                         7

## Page 8

Conclusion

• Example is given of a simple method for removing the impact of slope from the
 measurement of noise with histogram/histograms.
• Methods might differ between oscilloscope types slightly



• Thank you
-end.





        2024/07  zivny_3dj_01_2407              Noise measurements: more details re. ad-hoc on RINxOMA, others                                         8

## Page 9

Oscilloscope random noise de-embedding

• The oscilloscope noise is included in the result
• If both noises are gaussian then the oscilloscope noise could be removed (from
  the sum-of-the-squares)
• Typically this is difficult as
 ◦The oscilloscope noise is somewhat position dependent, and
 ◦The noise on the signal is rarely gaussian
• This is for further study





        2024/07  zivny_3dj_01_2407              Noise measurements: more details re. ad-hoc on RINxOMA, others                                         9

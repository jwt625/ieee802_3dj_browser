# Update

## Page 1

802.3dj D1.3
        Comment Resolution
              Optical Track

                     Tom Issenhuth (Huawei)
               Matt Brown (Alphawave Semi), 802.3dj Chief Editor





January 2025                                                     IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the various optical track comments.





January 2025                                                     IEEE P802.3dj Task Force                                                                2

## Page 3

Use of reference receiver
 Comment #333





 The comment draws attention to the fact that in 180.9.11 RINxxOMA the reference equalizer is explicitly mentioned
 and is excluded from the measurement while in 180.9.10 the reference equalizer is not explicitly stated and unclear if
  it should be included or excluded from the measurement.
 The commenter is requesting that the draft be consistent among the relevant subclauses when the reference
 equalizer is to be included or excluded from measurement.





January 2025                                                     IEEE P802.3dj Task Force                                                                3

## Page 4

Use of reference receiver
 Comment #333





January 2025                                                     IEEE P802.3dj Task Force                                                                4

## Page 5

Use of reference receiver
 Comment #333


  When the editorial team was developing a response it was noticed that the reference receiver is not clearly defined in 121.8.5.





   •  While the wording is a bit awkward, it’s clear that the
      reference receiver is distinct from the reference equalizer,
    and does not contain it.
   •   This is reinforced in 121.8.5.1, Figure 121-4, which shows
      the reference equalizer separate from the O/E and
      calibrated oscilloscope that form the reference receiver.
  •     It’s unfortunate that the text in 121.8.5.1 doesn’t repeat the
      term, reference receiver, which is a source of some of the
      current confusion.
  •   Another source of confusion comes from the fact that the
      reference equalizer is typically implemented in the
      oscilloscope but is not defined as part of the reference
      receiver.

January       2025                                                     IEEE P802.3dj Task Force                                                                5 •

## Page 6

Use of reference receiver
 Comment #333


  To respond to the comment and enhance the clarity of the draft, changes are proposed to 180.9.x.

  180.9.5.





  •180.9.5 points back to 121.8.5.1 and 181.8.5.3 as the basis for the TDECQ conformance test setup, with
  exceptions listed for the higher symbol rate in P802.3dj.
  •121.9.5 provides a clear definition of the term reference equalizer, but not for the term reference receiver.
  •This text can be improved by adding the term reference receiver to the third bullet item.
  •It’s suggested to swap the order of the second and third bullets to put the reference receiver before the reference
  equalizer in the list of exceptions.


January 2025                                                     IEEE P802.3dj Task Force                                                                6

## Page 7

Use of reference receiver
 Comment #333


  Proposed updates to 180.9.5.

  180.9.5 Transmitter and dispersion eye closure for PAM4 (TDECQ)

  The TDECQ of each lane shall be within the limits given in Table 180–7 if measured using the
  methods specified in 121.8.5.1, 121.8.5.3, and 180.9.5.1, with the following exceptions:
 — The signaling rate of the test pattern generator is as given in Table 180–7 and uses the test
   pattern specified for TDECQ in Table 180–17.
 — The reference receiver, comprised of the combination of the O/E converter and the
   oscilloscope, has a 3 dB bandwidth of approximately 53.125 GHz with a fourth-order
  Bessel-Thomson response to at least 1.3 × 106.25 GHz, and at frequencies above 1.3 × 106.25
  GHz, the response should not exceed –20 dB. Compensation may be made for any deviation from
  an ideal fourth-order Bessel-Thomson response.
 — The reference equalizer is a 15-tap, T-spaced, feed-forward equalizer (FFE), where T is the
  symbol period, with equalizer coefficient constraints as shown in Table 180–18. The reference
   equalizer may be implemented in the oscilloscope, but it is not considered part of the reference
   receiver.



January 2025                                                     IEEE P802.3dj Task Force                                                                7

## Page 8

Use of reference receiver
 Comment #333


  180.9.4 - There is no mention of how the OMAouter waveform is measured.
  There is a definition of how OMAouter is measured for TDECQ calculation in 121.8.5.3, but there is no indication if
  the same is to be used in 121.8.4 for OMAouter in general.





  Proposed updates to 180.9.4, assuming it’s the same as used for TDECQ calculation (for CRG discussion).

  The OMAouter of each lane shall be within the limit given in Table 180–7. The
  OMAouter is measured using a test pattern specified for OMAouter in Table
  180–17 as the difference between the average optical launch power level P3,
  measured over the central 2 UI of a run of 7 threes, and the average optical
   launch power level P0, measured over the central 2 UI of a run of 6 zeros, as
  shown in Figure 180–11. OMAouter is measured using waveforms captured at
   the output of the reference receiver defined in 180.9.5, before the reference
   equalizer.


January 2025                                                     IEEE P802.3dj Task Force                                                                8

## Page 9

Use of reference receiver
 Comment #333


  180.9.7                                        Proposed updates to 180.9.7

                                                        Overshoot and undershoot are measured using the waveforms
                                                             captured for the TDECQ test (see 180.9.5) and the waveform
                                                             captured for the TECQ test (see 180.9.6), at the output of the
                                                               reference receiver defined in 180.9.5, before the reference
                                                                    equalizer.

  180.9.8                                        Proposed updates to 180.9.8


                                                              Transmitter power excursion is measured using the
                                                     waveforms captured for the TECQ test (see 180.9.6), at the
                                                             output of the reference receiver defined in 180.9.5, before
                                                                the reference equalizer.





January 2025                                                     IEEE P802.3dj Task Force                                                                9

## Page 10

Use of reference receiver
 Comment #333


  180.9.9                                        Proposed updates to 180.9.9 (same as 180.9.4)

                                                            The extinction ratio of a PAM4 optical signal is defined as the ratio of the
                                                                      average optical launch power level P3, measured over the central 2 UI of
                                                                      a run of 7 threes, and the average optical launch power level P0, measured
                                                                      over the central 2 UI of a run of 6 zeros, as shown in Figure 180–11.
                                                                          Extinction ratio is measured using waveforms captured at the output of
                                                                            the reference receiver defined in 180.9.5, before the reference
                                                                   equalizer.

  180.9.10                                       Proposed updates to 180.9.10


                                                                    Transmitter transition time is defined as the slower of the time
                                                                           interval of the transition from 20% of OMAouter to 80% of
                                                              OMAouter, or from 80% of OMAouter to 20% of OMAouter, for the
                                                                           rising and falling edges respectively. Transmitter transition time is
                                                            measured using waveforms captured at the output of the reference
                                                                       receiver defined in 180.9.5, before the reference equalizer.





January 2025                                                     IEEE P802.3dj Task Force                                                               10

## Page 11

Use of reference receiver
 Comment #333


  180.9.11                                       Proposed updates to 180.9.11

                                             RINxxOMA of each lane, with “xx” referring to the value for
                                                                          optical return loss tolerance in Table 180–7, shall be within the
                                                                            limit given in Table 180–7 when measured using the test pattern
                                                           and sampling range specified for OMAouter measurement in
                                                                      180.9.4, but with applied xx dB optical return loss and the
                                                                     reference receiver specified for TDECQ measurement in 180.9.5.
                                                       The noise is measured at the output of the reference receiver
                                                                    defined in 180.9.5, before the reference equalizer.


  Implement the same changes in 181.9.x, 182.9.x and 183.9.x with editorial license.





January 2025                                                     IEEE P802.3dj Task Force                                                                    11

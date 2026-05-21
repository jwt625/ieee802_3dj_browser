# A Deep Dive into the Outer OMA Measurement

## Page 1

Outer OMA Deep Dive



Ahmad El-Chayeb, David Leyba, Ryan Chodora
Keysight Technologies



Addressing comment(s) #I-69, #I-218, #I-219
                                                       IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                  1

## Page 2

Introduction




• The CRG adopted a change to use OMAouter as defined in clause 180.9.5 for the power penalty calculation
 (TDECQ) to reconcile the difference between OMAouter and TDECQ.

• This presentation provides historical background on the history of OMAouter in IEEE 802.3 and experimental
  data showing the impact of the adopted change on OMAouter and TDECQ.

• The presentation examines different methods of measuring OMAouter of equivalent waveforms at the input and
  output of the reference equalizer to study the impact of the adopted change on OMAouter and TDECQ.





                                                                                                                                                       2
                                             IEEE P802.3dj D3.0 Working Session Resolution - Impact of Using OMAouter to Calculate TDECQ

## Page 3

Historical OMA Definitions 802.3

See addendum 1 for details and references



• Originally defined on a square wave with repetitions between 4 and 11

• The measurement bandwidth was required to be at least 3/T, where T was the length of a
  level repetition (this allowed runs of length 4 when using 0.75*Baud Bandwidths)

• With measurement bandwidth at Baud/2, this would indicate a repetition of at least 6

• Allows for a repetition up to 16 at this bandwidth, if the ratios are maintained

• During the 802.3bs discussions on OOMA, measuring the center 10UI of a run of 16UI on
  the linearity pattern was discussed.





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                  3

## Page 4

Test Setup 1

See addendum 2 for more detail

• Equipment:
   • Keysight M8042A BERT
   • Keysight N7718C Reference Transmitter
   • Keysight N1093B Sampling Scope

• Using an SSPRQ and Bert TX FFE to simulate transmitter tuning or “near” reflections

• Sweep various TX FFE configurations where up to two taps are shifted

• Take 10 measurements on each setup.

• Waveform for channel @ 53.125GHz and output of Reference Equalizer (15 tap FFE + 1 DFE)

• Pattern is determined using equalized signal

• Runs of at least length 6 are extracted and saved

• FlexDCA OOMA measurement is not used (it is currently not pattern aware)





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                  4

## Page 5

TX FFE

OOMA vs Minimum run Length for the three methods



                                                                    • Generates three different amplitudes
                                               depending on the sum of signed tap
                                                   values (0.6, 0.8, 1.0)

                                                                    • ~60 possible sets of taps used

                                                                    • Measuring on the input waveform
                                                          results in large variations in OOMA
                                              between different sets of taps

                                                                    • Function is relatively stable,
                                                     regardless of minimum run length.





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                  5

## Page 6

Test Setup 2




                                                             • Optimize Bert TX FFE to generate a “good”
                                                      starting signal.

                                                             • Detune first postcursor to force use of DFE.

                                                             • Add +/- 0.1 to each post-cursor (allowing
                                               instrument to recalculate main tap based on
                                                 normalization)

                                                             • Full Reference Equalizer is used, and Rx
                                         Tap limits are enforced.

                                                             • Measure: Include measurements for Noise
                                              margin, overshoot, undershoot, etc.





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                  6

## Page 7

Contrasting +/- 0.1 precursor at 1UI delay and 4 UI delay





     OOMA and TDECQ up to 4 UI Delay                  OOMA and TDECQ up to 4 UI Delay

         Using Input Signal 2UI @ Start                             Using Equalizer Output 2UI @ Start

                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                  7

## Page 8

Simulation Test

Extending the Post Cursor Delay Beyond 4 UI



                                                             • Using FlexDCA to simulate a band limited
                                                  signal with no noise modified by a linear
                                                 equalizer with taps [1.0, 0,0,… +/-0.1]

                                                             • Sweep the delay of the single postcursor
                                            from 1UI to 20UI.

                                                             • Measure using standard RX Equalizer





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                  8

## Page 9

Simulation Results Agree and Test 2 Data

Up to 4 UI of delay for the postcursor





  Simulated OOMA and TDECQ up to 4 UI Delay                      Test OOMA and TDECQ up to 4 UI Delay




                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                  9

## Page 10

Simulated Results out to 20 UI postcursor delay

Measured using 2UI @ Start with Minimum Run Length of 7UI





• Note: Results are now plotted versus Post Cursor Delay. RX Equalizer is fixed at 3 Precursors

• The OOMA-TDECQ is stable as long as the equalizer can correct for the TX postcursor (11 UI)

• Using the RX Equalizer Output, OOMA and TDECQ are stable for the same duration as OOMA-TDECQ
                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 10

## Page 11

Using a 5 Tap FFE up to 10 UI postcursor delay

Measured using 2UI @ Start with Minimum Run Length of 7UI





• Similar behavior when using a 5 Tap FFE with 1 precursor




                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 11

## Page 12

Closer look at 14 UI Run





• Dashed lines are equalizer output.

• Left plot shows +/-0.1 postcursor at 5UI delay – Right plot shows +/-0.1 at 15UI delay


                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 12

## Page 13

Summary


• This presentation brings additional test data to inform the task force’s discussion on OOMA measurement method
  and location.

• The presentation compares the OOMA measurement of four waveforms having opposite sign post-cursors in
  different locations to simulate the effect of near and far reflections with opposite signs and study the impact of these
  reflections on the measurement.

• The waveforms corresponding to the positive and negative postcursor cases are expected to have the same
  performance in a link and should be getting the same OOMA.

• The near post-cursors getting a different OOMA is an artifact of the measurement and the waveform with a positive
  post-cursor in tap 1 is not something we expect to see.

• Despite the possibility of peaking a transmitter to get a lower penalty, this presentation recommends measuring
 OOMA at 2UI/3UI from the start since it is not dependent on the signal bandwidth for any realistic range of
  frequencies.





                                                                                                                                                      13
                                                           IEEE P802.3dj D2.1 Comment Resolution - Codeword Error Rate TDECQ

## Page 14

Thank you





                                                       IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive

## Page 15

Historical OMA Definitions (IEEE 802.3)





                                                       IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 15

## Page 16

OMA Definitions (Clause 52.9.5)





 • First IEEE 802.3 definition of OMA.

 • Targets measurement on a square wave pattern with between 4 and 11 repetitions of 0’s
  and 1’s.





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 16

## Page 17

OMA Definitions (Clause 52.9.5 continued)

   • Continuing from Claus 52.9.5:





   • A minimum bandwidth is specified based on the length of repetition
   • Assumption that at lower bandwidths a more significant amount of ISI would be present in
    the measurement region.
   • Typically, bandwidth was ~0.75*Baud, or 7.5GHz. Allows for testing OMA measurement
   on the shortest square wave.



                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 17

## Page 18

OMA Definitions (Clause 52.9.5 continued)





 • The 1 and 0 levels are measured in the center 20% of the interval
 • Attempt to reduce impact of ISI as much as possible while
  allowing for a reasonably wide measurement region





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 18

## Page 19

OMA Definitions (Clause 86.8.4.3)





 • A later revision to OMA requires repetitions of 8 symbols

 • Maintains the previous definitions use of 20% measurement region





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 19

## Page 20

Outer OMA Definition
(P802.3bs_D1.3)


• OOMA was added to the standard before
  TDECQ or SSPRQ were introduced. Relying
   on a PRBS13Q to generate a run of 6/7 zeros
   and threes.

•  Only test pattern defined in this section that
   can be measured on an Equivalent Time
   Sampling Scope.

•   First time 2 different length runs are specified
    for lower and upper levels.





                                                      IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 20

## Page 21

Outer OMA adhoc
Discussions
802.3bs
 •  Excerpt from:
    https://www.ieee802.org/3/bs/public/a
    dhoc/smf/16_02_02/anslow_01a_021
    6_smf.pdf

 •  The adhoc presentation discussed the
   use of central 10 symbols of runs of
   16 symbols as a possibility

 •  A PRBS13Q was selected by the
   adhoc

 •  From the discussions, the intention is
    to measure the central symbols,
    equally padded on either side of the
   measurement region.





                                                       IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 21

## Page 22

OOMA Inconsistency For 4 TAP TX FFE





                                                       IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 22

## Page 23

Test Setup 1


• Equipment:
   • Keysight M8042A BERT
   • Keysight N7718C Reference Transmitter
   • Keysight N1093B Sampling Scope

• Using an SSPRQ and Bert TX FFE to simulate transmitter tuning or “near” reflections

• Sweep various TX FFE configurations where up to two taps are shifted

• Take 10 measurements on each setup.

• Waveform for channel @ 53.125GHz and output of Reference Equalizer (15 tap FFE + 1 DFE)

• Pattern is determined using equalized signal

• Runs of at least length 6 are extracted and saved

• FlexDCA OOMA measurement is not used (it is currently not pattern aware)





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 23

## Page 24

Baseline – No TX FFE

Eye Diagram



                                                             • Generated using Keysight BERT +
                                           Reference Transmitter into an N1093.


                                                             • No TX FFE





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 24

## Page 25

Baseline – No TX FFE

Runs of 7 zeros or threes only.



                                                             • Simplify by limiting to equal length runs for
                                             both zeros and threes.

                                                             • Using runs of 7 as the basis, the central 2
                                            UI are measured (from 2.5 UI to 4.5 UI).





     Showing all runs of 7 zeros or 7 threes
     across all ten trials with no TX FFE



                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 25

## Page 26

Baseline – No TX FFE                                    • We want to include data runs that
                                                     are longer than the minimum toRuns of 14 zeros or threes only.
                                                           calculate OOMA. Why? We already
                                                have the data, and it increases
                                                                      stability of the measurement.

                                                                        • For runs longer than the minimum
                                                        the options we considered are:
                                                                     1.  Measure the same region as offset
                                                             from the start of the run.
                                                                     2.  Remove the same amount from
                                                                  the region (front and back)
                                                                     3.  Measure the same number of UI
                                                             from the center of the run.



     Showing all runs of 14 zeros or 14 threes
     across all ten trials with no TX FFE



                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 26

## Page 27

Baseline – No TX FFE                                    • The experiment:
                                                                                  • Sweep minimum run lengths from 7
                                                                       to 14
                                                                                  • Measure OOMA using the three
                                                      methods with a target of at least 2 UI.
                                                                                  • All three methods are equivalent if
                                                       min run length == max run length.
                                                                                  • The methods are:
                                                                                               • (2UI @ Start)
                                                                                                              • The starting location is ½ *(Min Run Length
                                                                       – 2 UI). (2.5 for min run length of 7)
                                                                                                              • Measure 2 UI from there.
                                                                                               • (Max Width)
                                                                                                              • The margin from start/end of the run is also
                                                ½ *(Min Run Length – 2 UI).
                                                                                                              • Measure everything between the two
                                                                              margins
                                                                                               • (2UI @ Center)
     Slow increase in OOMA vs Minimum run                                                                                                              • The starting location is ½ *(Current Run
      length when no FFE (Tx or Rx) in use.                             Length – 2 UI).
                                                                                                              • Measure 2 UI Starting from there.

                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 27

## Page 28

Baseline – No TX FFE





    Can see from the top middle graph, the raw response of the BERT + Ref TX has a
      slowly approaches a final value. Causing OOMA to go up slightly as minimum run length
      increases.

                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 28

## Page 29

TX FFE



                                                               • BERT FFE has 7 taps with up to 4 post
                                                 cursors and forces σ 𝑤𝑖= 1
                                                               • Main tap is kept at 𝑤0 = 0.8, so other tap
                                            magnitudes sum to 0.2.

                                                               • Limited post cursor weights to be
                                                            0, ±0.1, ±0.2 and no pre-cursors

                                                               • Swept through all possible post cursor
                                                combinations. eg
                                                                                                             •  [0.8, 0.0, 0.0, 0.1, 0.1]

                                                                                                             •  [0.8, 0.1, 0.0, -0.1, 0.0]

                                                                                                             •  [0.8, 0.0, -0.2, 0.0, 0.0]





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 29

## Page 30

TX FFE

OOMA vs Minimum run Length for the three methods




                                                                         • Generates three different amplitudes
                                                   depending on the sum of signed tap
                                                       values (0.6, 0.8, 1.0)

                                                                         • Measuring on the input waveform
                                                              results in large variations in OOMA
                                                 between different sets of taps

                                                                         • Function is relatively stable,
                                                        regardless of minimum run length.





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 30

## Page 31

In Depth Look

TX FFE - [0.8, 0.0, 0.0, 0.0, 0.2] – Minimum run of 7 CID



                                                                                           • Very different values for
                                           OMA between the three
                                                                      algorithms when using
                                                                      the Input waveform

                                                                                           • Consistent results
                                                            between algorithms
                                                      when using the FFE
                                                                      output

                                                                                           • Which OMA is correct?
                                                                                                       • ~0.76 dBm difference
                                                                     between Input and FFE
                                                          OMA.





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 31

## Page 32

In Depth Look

TX FFE - [0.8, 0.0, 0.0, 0.0, 0.2] – Minimum run of 12 CID


                                                                                         • Consistent results
                                                                 across algorithms for
                                                                             either input waveform or
                                                   FFE output

                                                                                         • FFE output is still
                                                                                    slightly higher.

                                                                                         • Which OMA is correct?
                                                                                                      • <0.1dBm difference





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 32

## Page 33

In Depth Look

TX FFE - [0.8, 0.2, 0.0, 0.0, 0.0] – Minimum run of 7 CID


                                                                                           • Reflection is before the
                                                                     range, so consistent
                                                                             results

                                                                                           • FFE output is still
                                                                                     slightly higher.

                                                                                           • Which OMA is correct?
                                                                                                        • ~0.15dBm difference





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 33

## Page 34

In Depth Look

TX FFE - [0.8, 0.2, 0.0, 0.0, 0.0] – Minimum run of 12 CID


                                                                                           • Reflection is before the
                                                                     range, so consistent
                                                                              results

                                                                                           • FFE output is still
                                                                                     slightly higher.

                                                                                           • Which OMA is correct?
                                                                                                        • ~0.1dBm difference





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 34

## Page 35

PRBS13Q





• Measuring OOMA on PRBS13Q, with various TX FFE (grouped by sum of taps).

• Large variability when measuring at the raw channel.

• Consistent results at the output of RX FFE


                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 35

## Page 36

In Depth Look

TX FFE - [0.8, 0.0, 0.0, 0.0, 0.2] – PRBS13Q vs SSPRQ




                                                                       • PRBS13Q, all three methods are
                                                        equivalent

                                                                       • For simplicity, looking at runs of length 6

                                                                       • Left is PRBS13Q with runs of 6.

                                                                       • Right is SSPRQ, runs of 7.

                                                                       • Fairly large deviation of OOMA when
                                                      using the channel waveform but not
                                           when using the output of the FFE.





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 36

## Page 37

In Depth Look

TX FFE - [0.8, 0.2, 0.0, 0.0, 0.0] – PRBS13Q vs SSPRQ



                                                                             • PRBS13Q, all three methods
                                                         are equivalent

                                                                             • For simplicity, looking at runs of
                                                             length 6

                                                                             • Left is PRBS13Q with runs of 6.

                                                                             • Right is SSPRQ, runs of 7.

                                                                             • Both are consistent because
                                                           the reflection is before the
                                                          range.





                                                         IEEE P802.3dj D3.0 Comment Resolution - Outer OMA Deep Dive                                                 37

# Measuring Optical Tx Characteristics on an Oscilloscope

## Page 1

Measuring Optical Tx Characteristics
on an Oscilloscope





Ahmad El-Chayeb – Keysight Technologies



                                                                                                                                                          1
                                              IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope

## Page 2

TABLE OF CONTENTS



1. Introduction (Page 3)

2. Acquiring Waveforms (Page 5)

3. Setting-up “FFE + DFE” Reference Equalizer (Page 8)

4. Measuring TDECQ on Equalized Waveform (Page 14)

5. Measuring TDECQCER on Equalizer Waveform (Page 16)

6. Measuring JRMS and J4u03 (Page 18)





                                                                                                                                                     2

## Page 3

Introduction





                                             IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                     3

## Page 4

Introduction





• This contribution walks through the steps required to measure some of the optical Tx characteristics as defined in
 IEEE 802.3dj draft 2.2.

• The waveforms used in this presentation are simulated signals meant to be as an example on setting up the
  measurements on a DCA sampling oscilloscope.

• All measurements shown in this presentation were performed using a FlexDCA beta FW (P08.30.73) that
  implements TDECQCER, JRMS and J4u03 as defined in IEEE 802.3dj draft 2.2.

• The use of the FlexDCA beta P08.30.73 shall be restricted to further the development of measurement
  methodology within the IEEE 802.3 working group.





                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                     4

## Page 5

Acquiring Waveforms





                                             IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                     5

## Page 6

Acquiring Waveforms

FlexDCA beta P.08.30.73



➢Turn on the correct channel “1A”

➢Go to “Eye/Mask” mode

➢Click on “Run” to display waveform

➢Enable “Pattern Lock”

➢Verify the oscilloscope detects the correct

  baud rate and pattern length under “Frame

  Trigger”





                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                     6

## Page 7

Acquiring Waveforms

FlexDCA beta P.08.30.73



➢Change the number of samples/UI for

  acquisition

➢Go to “Setup > Acquisition Setup”

➢Select “Manual” samples / UI

➢Use the up arrow “▲” to change the value

  to 63.99000534


P.S. The minimum required samples/UI for
CER TDECQ is 32 to make sure we have at
least one sample / level / histogram.


                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                     7

## Page 8

Setting-up “FFE + DFE” Reference Equalizer





                                             IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                     8

## Page 9

Setting-up “FFE + DFE” Reference Equalizer

FlexDCA beta P.08.30.73



➢Click on “Math”

➢Go to “Signal Processing” mode

➢Drag and drop “Reference Rx” operator

➢Drag “1A” to the input of “Reference Rx”

➢Click on “Reference Rx” Operator to open

  dialog box





                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                     9

## Page 10

Setting-up “FFE + DFE” Reference Equalizer

FlexDCA beta P.08.30.73



➢Select “IEEE 802.3dj Draft 2.2” preset

➢Change the “Pattern Symbol Sequence” to

 “Known Pattern” and select “PAM4” & “SSPRQ”

➢Go to the “TDECQ Measurement” Tap

➢Select the correct “Preset” for your PMD

  ➢example “IEEE 802.3dj Draft 2.0 DR (500m)”

➢Select the correct “CER Codeword Definition”

  ➢example “IEEE 802.3dj Outer FEC”




                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    10

## Page 11

Setting-up “FFE + DFE” Reference Equalizer

FlexDCA beta P.08.30.73





➢Go to “Display Setup” tap

➢Turn on display for “F1”

➢Close the “Reference Receiver Setup” dialog box

➢Minimize the “Math” panel





                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    11

## Page 12

Setting-up “FFE + DFE” Reference Equalizer

FlexDCA beta P.08.30.73





➢Switch to “Stacked Mode” to split the

  waveforms into separate grids

➢The yellow waveform in this example is the

  raw waveform

➢The bleu waveform in this example is the

  equalized waveform





                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    12

## Page 13

Measuring TDECQ on Equalized Waveform





                                             IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    13

## Page 14

Measuring TDECQ on Equalized Waveform

FlexDCA beta P.08.30.73



➢In “Eye/Mask” Mode, go to “PAM”

  measurements



➢ Click on “TDECQ” and the select the

  equalized signal “F1: Ref Rx [1A]”



➢The measured TDECQ will be reported in

  the measurement pane.





                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    14

## Page 15

Measuring TDECQCER on Equalized Waveform





                                             IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    15

## Page 16

Measuring TDECQCER on Equalized Waveform
FlexDCA beta P.08.30.73



➢In “Eye/Mask” Mode, go to “PAM”

  measurements and click on “More”



➢ Click on “CER TDECQ” and the select

  the equalized signal “F1: Ref Rx [1A]”



➢The measured CER TDECQ will be

  reported in the measurement pane.





                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    16

## Page 17

Measuring JRMS and J4u03





                                             IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    17

## Page 18

Measuring JRMS and J4u03

FlexDCA beta P.08.30.73



➢Switch to “Jitter/Noise” Mode

➢Go to the “Meas” tap

➢Click on “POJ”

➢Right click on “JH4u” or “JHrms”

➢In the “Jitter Measurements” tap, change

  “Jitter units” to “Unit Interval”

➢In the “Advanced” tap, change the pattern

  symbol sequence to “Known Pattern” and

  select the correct pattern.

                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    18

## Page 19

Measuring JRMS and J4u03

FlexDCA beta P.08.30.73



➢Close “Jitte Mode Measurement Setup”

➢“Autoscale” the signal

➢“JH4u” and “JHrms” will be reported in

  the measurement pane.



POJ measurements is still work in progress and is
not fully implemented in this FlexDCA beta FW.


This beta FW does not implement EOJ, and
therefore,  the  reported JH4u and JHrms  are
considered optimistic.


                                           IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope                                    19

## Page 20

Thank you





                                         IEEE 802.3dj Draft 2.2 Comment Resolution - Measuring Optical Tx Characteristics on an Oscilloscope

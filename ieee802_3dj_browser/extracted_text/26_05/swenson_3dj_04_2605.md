# The DFE Eye Diagram

## Page 1

The DFE Eye Diagram

                Norman L. Swenson                     Roberto Rodes
                    Affiliations: Nokia and Point2                    Affiliation: Coherent
                                            Version 1.0
                                    IEEE 802.3dj May Meeting
                                     27 April 2026
   Comments Addressed: I-394




802.3dj May 2026 Meeting                                                                                                         1

## Page 2

Supporters

• Mike Dudek, Marvell
• Chris Cole, Coherent
• Adee Ran, Cisco





802.3dj May 2026 Meeting                                                                                                         2

## Page 3

Proposed Changes to Figure 180-11




                                                                                                          φ0-.05T     φ0+.05T





                                                                                                                                                                                                                                                           Pth3 = Pave + OMATDECQ/3

                                                                                                                                                                                                                                                           Pth2 = Pave
                                                                                                                                                                                                             (average optical power)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            OMATDECQ

                                                                                                                                                                                                                                                           Pth1 = Pave - OMATDECQ/3



                                                                                                 φ0-T/2               φ0                   φ0+T/2
• New figure shows the “batwings” associated with the DFE and the
  relation to the sampling phase 𝜙𝜙0 at which the taps are optimized.



802.3dj May 2026 Meeting                                                                                                         3

## Page 4

Thank You





802.3dj May 2026 Meeting                                                                                                         4

## Page 5

Backup (Presented Earlier)





802.3dj May 2026 Meeting                                                                                                         5

## Page 6

Explaining the Eye Diagram
Comment I-463 (Dawe), I-180 (Healy), I-393 (Swenson), I-224(Maniloff)
Suggested resolution: Propose a wording that is mutually acceptable to these commenters.
Comments I-394 (Swenson), I-396 (Swenson)
Suggested remedy: Delete the eye diagram. Or if we keep it, add the “bat-wings”.


802.3dj May 2026 Meeting                                                                                                         6

## Page 7

What is the origin of the eye diagram?


                                                                                                                                                                                                                                                                                                                                Continuous and Discrete-Time PAM4 Waveform
                                                                                                                                                                                                                                                                                                                                            3





                                                                                                                                                                                                                                                                                                                                                                                                          2.5





                                                                                                                                                                                                                                                                                                                                            2• A discrete-time equalizer


                                                                                                                                                                                                                                                                                                                                                                                                          1.5 has no eye diagram
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       units)         1
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 (arb.
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           Amplitude       0.5    • A discrete-time signal is not




                                                                                                                                                                                                                                                                                                                                            0     defined in between samples




                                                                                                                                                                                                                                                                                                                                                                                                                                      -0.5

                                                                                                                                                                                                                                                                                                                                                0                                5                               10                               15                               20

                                                                                                                                                                                                                                                                                                                                                                       Time (UI)• Or you could say it has a

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        2-UI Eye Diagram
 “boring” eye diagram if you                                                                                                                                                                                        30





                                                                                                                                                                                                                                                                                                                                                                                                                 25 maintain that the signal



                                                                                                                                                                                                                                                                                                                                                                                                                 20 stays constant between

                                                                                                                                                                                                                                                                                                                                                                                                                 15
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                Amplitude samples                                                                                                                                                                                                                                                                                                                                   10





                                                                                                                                                                                                                                                                                                                                                                                                                   5





                                                                                                                                                                                                                                                                                                                                                                                                                   0





                                                                                                                                                                                                                                                                                                                                                                                                                      0                                      0.5                                 1                                      1.5                                 2

                                                                                                                                                                                                                                                                                                                                                                                                                                        Time (UI)
802.3dj May 2026 Meeting                                                                                                         7

## Page 8

Two Options





                                                                                   Sampler





•  1) Continuous time equalizer                                    •  2) Discrete time equalizer
         •  Taps are adjusted based on 1UI - spaced samples                                   •  1UI –spaced Sampler is at the input
         •  Components shown are ideal (infinite bandwidth)                                   •  For a given tap setting, the phase of the sampler can be swept to
                                                                             produce the eye diagram





802.3dj May 2026 Meeting                                                                                                         8

## Page 9

The DFE Eye Diagram





                                                                                                    Eye diagram courtesy Mark Kimber, Semtech
  • However we define it, we need to include the “bat-wing” if we show the eye diagram
         •  This is a unique feature of the DFE eye diagram. The amount added to the waveform is constant over 1UI.
  • Timing: The value must change outside of the two histogram windows
         •  Nominally ½ UI from the center eye opening is a good choice
         • We need to say something about this in the text
                    •  Perhaps “1/2 UI from the nominal point at which the TDECQ is measured”
         •  This needs better description in the text and figure
802.3dj May 2026 Meeting                                                                                                         9

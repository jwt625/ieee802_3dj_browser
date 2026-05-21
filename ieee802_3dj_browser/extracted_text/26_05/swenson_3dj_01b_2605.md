# Equalizer Nomenclature, Description, and Eye Diagram Generation

## Page 1

Equalizer Nomenclature, Description,
       and Eye Diagram Generation

                Norman L. Swenson                     Roberto Rodes
                    Affiliations: Nokia and Point2                    Affiliation: Coherent
                     Adee Ran                          Mike Dudek
                            Affiliation: Cisco                            Affiliation: Marvell
                    Guangcan Mi
                           Affiliation: Huawei

                                           Version 1.1g
                                    IEEE 802.3dj May Meeting
                                     14 May 2026
     Comments addressed: 20, 21, 24, 91, 180, 224, 307, 391, 393, 394, 461, 462, 463, 464, 465

802.3dj May 2026 Meeting                                                                                                         1

## Page 2

Supporters

• Chris Cole, Coherent
• Ahmad El-Chayeb, Keysight
• Pavel Zivny, Lumilens
• Richard Mellitz, Samtec
• Ali Ghiasi, Ghiasi Quantum
• Eric Maniloff, Ciena
• Karl Muth, Broadcom





802.3dj May 2026 Meeting                                                                                                         2

## Page 3

Preview

• This presentation suggest changes to the draft specification that
 address
    • Equalizer Nomenclature
    • Generation of the eye diagram
    • Synchronization of the test pattern with the input to the equalizer
    • Location of the histograms
    • Noise description
• The goal was to remove ambiguity with minimal changes to the
  existing text





802.3dj May 2026 Meeting                                                                                                         3

## Page 4

Proposed Changes to p.479

    The reference equalizer is a T-spaced discrete-time
     equalizer with 15 feedforward taps and a single decision
    feedback tap, where T is the symbol period. Equalizer
     coefficient constraints are given in Table 180–16. The
     reference equalizer may be implemented in the
     oscilloscope. The decisions fed back in the equalizer are
    modeled as being correct, so the equalizer is modeled as
    shown in Figure 180-10, where 𝑥𝑥𝑛𝑛  is the 𝑛𝑛𝑡𝑡𝑡 symbol in the
     test pattern sequence, r(t) is the output of the reference
     receiver defined in 180.9.2, η(𝑡𝑡) is colored Gaussian noise,
       𝑧𝑧(𝑡𝑡) = 𝑟𝑟(𝑡𝑡) + η (𝑡𝑡), 𝑧𝑧𝑛𝑛= 𝑧𝑧𝑛𝑛𝑛𝑛+ 𝜙𝜙, where 0 ≤𝜙𝜙<  𝑇𝑇, and
     yn is the equalizer output corresponding to x(n). The Bessel-
    Thomson (BT) filter shown is identical to that in 180.9.2. The
     received signal r(t) is aligned with the test pattern such that
      r(nT) corresponds to x(n).
                                                                                        Equalizer Model                                                                                      yn                                                                                                                                                                              Analysis
Comment(s) addressed:
TDECQ-reference equalizer: 20, 180
224, 391, 463, 393, 461, 462, 465                                                                                                                                                     zn-a                                                                              zn-a-14
TDECQ-noise term: 21, 24, 307, 464                            r(t)    Inputz(t)                                                                                       Sampler                                                                                                                x(n)                                     +                                                                                                          x(n-1)
                                         AWGN
                                                                BT Filter   η(𝑡𝑡)

          802.3dj May 2026 Meeting                                                                    Figure 180-10                           4

## Page 5

Proposed Changes to Table 180-16




                                Number of feedforward taps





Comment(s) addressed:
TDECQ-reference equalizer: 391

                                  Number of feedback taps




       802.3dj May 2026 Meeting                                                                                                         5

## Page 6

Proposed changes to p.480




                                                                            as follows. For a given sampling phase 𝜙𝜙0 and set of equalizer
                                                                                           coefficients 𝒘𝒘= 𝑤𝑤𝑎𝑎 𝑤𝑤𝑎𝑎+ 1 … 𝑤𝑤𝑎𝑎+ 14  and b, sweep
                                                                                  the sampling phase 𝜙𝜙 from 𝜙𝜙0 − 𝑇𝑇 to 𝜙𝜙0 + 𝑇𝑇 and for each phase                                                                                                                            2          2,
                                                                                                                𝜙𝜙 plot the scatter plot of the yn values resulting from the test
                                                                                      pattern sequence. An example eye diagram is shown in Figure
                                                                                    180-11. The feedback symbol x(n) changes at phase 𝜙𝜙= 𝜙𝜙0 − 𝑇𝑇2.
                                                                                Note: the Gaussian noise η(t) added to r(t) in Figure 180-10 is not
                                                                                         reflected in the eye diagram; it is accounted for separately when
                                                                                     estimating the SER in the analysis block.
                                                        a


                                               Comment(s) addressed:
                                                TDECQ-noise term: 24, 307
                                                   TDECQ-reference equalizer: 224, 393, 463
                                              TDECQ-DFE: 394



802.3dj May 2026 Meeting                                                                                                         6

## Page 7

Proposed changes to p. 481




                                                                                                              φ0-.05T     φ0+.05T





                                                                                                                                                                                                                                                                 Pth3 = Pave + OMATDECQ/3

                                                                                                                                                                                                                                                                 Pth2 = Pave
                                                                                                                                                                                                                  (average optical power)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       OMATDECQ

                                                                                                                                                                                                                                                                 Pth1 = Pave - OMATDECQ/3



                                                                                                     φ0-T/2               φ0                   φ0+T/2



                                                                                     .05 UI before and after sampling phase 𝜙𝜙0

                                                      Comment(s) addressed:
                                                    TDECQ-DFE: 394

802.3dj May 2026 Meeting                                                                                                         7

## Page 8

Proposed changes to p. 482





                                                                              This accounts for the Gaussian noise η  𝑡𝑡 added at the input of the reference
                                                                              equalizer in Figure 180-10.





                                                 Comment(s) addressed:
                                                 TDECQ-noise term: 21, 24, 307





802.3dj May 2026 Meeting                                                                                                         8

## Page 9

Proposed changes to p. 483





                                                  feedforward section of the





                                                     Comment(s) addressed:
                                                   TDECQ-DFE: 91





802.3dj May 2026 Meeting                                                                                                         9

## Page 10

Thank You





802.3dj May 2026 Meeting                                                                                                        10

## Page 11

Backup (Presented Earlier)





802.3dj May 2026 Meeting                                                                                                        11

## Page 12

Background of Reference Equalizer for TP2 Compliance Testing
• The first reference equalizer for 802.3 compliance testing was TWDP (Transmitter
 Waveform and Dispersion Penalty) in Clause 68.6.6 for 10GBASE LRM
     • December 2004 contribution by Swenson, Voois, Lindsay, and Zeng
            •  https://grouper.ieee.org/groups/802/3/aq/public/tools/
            • N. Swenson, et al., “Explanation of IEEE 802.3, Clause 68 TWDP,” 2006, available as
          Clause_68_TWDP.pdf at
           https://standards.ieee.org/wp-content/uploads/2022/07/802.3-2022_downloads.zip
            • N. L. Swenson, et al., "Standards Compliance Testing of Optical Transmitters Using a Software-
          Based Equalizing Reference Receiver," in OFC and NFOEC, 2007, paper NWC3.
           https://opg.optica.org/abstract.cfm?URI=NFOEC-2007-NWC3
     • The final version of the TWDP reference equalizer was a T/2-spaced DFE with 14 feedforward
      taps and 5 feedback taps
• TDEC was subsequently introduced for binary NRZ waveforms using a T-spaced FFE
  reference equalizer
• TDECQ followed for PAM-4, also based on a feed forward equalizer

802.3dj May 2026 Meeting                                                                                                        12

## Page 13

Explaining the Eye Diagram
Comment I-463 (Dawe), I-180 (Healy), I-393 (Swenson), I-224(Maniloff)
Suggested resolution: Propose a wording that is mutually acceptable to these commenters.
Comments I-394 (Swenson), I-396 (Swenson)
Suggested remedy: Delete the eye diagram. Or if we keep it, add the “bat-wings”.


802.3dj May 2026 Meeting                                                                                                        13

## Page 14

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
802.3dj May 2026 Meeting                                                                                                        14

## Page 15

Two Options





                                                                                   Sampler





•  1) Continuous time equalizer                                    •  2) Discrete time equalizer
         •  Taps are adjusted based on 1UI - spaced samples                                   •  1UI –spaced Sampler is at the input
         •  Components shown are ideal (infinite bandwidth)                                   •  For a given tap setting, the phase of the sampler can be swept to
                                                                             produce the eye diagram





802.3dj May 2026 Meeting                                                                                                        15

## Page 16

The DFE Eye Diagram





                                                                                                    Eye diagram courtesy Mark Kimber, Semtech
  • However we define it, we need to include the “bat-wing” if we show the eye diagram
         •  This is a unique feature of the DFE eye diagram. The amount added to the waveform is constant over 1UI.
  • Timing: The value must change outside of the two histogram windows
         •  Nominally ½ UI from the center eye opening is a good choice
         • We need to say something about this in the text
                    •  Perhaps “1/2 UI from the nominal point at which the TDECQ is measured”
         •  This needs better description in the text and figure
802.3dj May 2026 Meeting                                                                                                        16

## Page 17

Nomenclature
Comments I-391 (Swenson), I-224 (Maniloff)
Suggested resolution: Some mutually acceptable combination of the two
suggested remedies.



802.3dj May 2026 Meeting                                                                                                        17

## Page 18

Nomenclature

• The D3.0 TDECQ reference equalizer is a T-spaced DFE with 15 feedforward taps and 1
  feedback tap
      •  It is not an FFE followed by a DFE
               •   It is a single equalizer with the taps jointly optimized. If it were two separate equalizers, the taps for each would be
             independently optimized.
               •  The feedforward (FF) section of the DFE serves a different role than that of a standalone FFE
                        •  FFE attempts to minimize ISI
                        •  FF section of DFE attempts to minimize pre-cursor ISI, leaving post-cursor ISI for the feedback section to handle
• The terminology proposed here is supported in:
      • Reference textbooks
      •  Peer-reviewed literature
      •  Industry
      • IEEE 802.3, Clause 68



802.3dj May 2026 Meeting                                                                                                        18

## Page 19

Textbook Definition


                                                                                                                                                Input from
                                                                                                                   matched filter    Feedforward                           Symbol-by-
      •  John G. Proakis and M. Salehi, Digital Communications, 5th ed.                                 transversal                           symbol                                                                                                                                                                                                      filter     +               detector       2008, p.661
             •  “The nonlinear equalizer consists of two filters, a feedforward
                  filter and a feedback filter, arranged as shown in Figure 9.5-1,
              called a decision-feedback equalizer (DFE).”                                                                                                                                                             Feedback
                                                                                                                                                                                              transversal
                                                                                                                                                                                                                                                             filter
                                                                       Based on Figure 9.5.1
                                                                                      Structure of decision-feedback equalizer      •  E. A. Lee and D. G. Messerschmitt, Digital communication, 2nd ed.,
       1994, p.541.

                                                                                        𝑧𝑧−1               𝑧𝑧−1   …        𝑧𝑧−1                          𝑧𝑧−1   …          𝑧𝑧−1

Based on Figure 11-10:                ×      ×               ×   ×         ×
The DFE for finite precursor and
postcursor equalizer transversal filters.
                                              Σ

                                                                                                                                      -
                                                                                                    Decision              Error                                                               +
                                                                                     +
     802.3dj Ad Hoc 4/21/2026                                                                                                        19

## Page 20

Literature Definition
                                                                                            Sampler          Forward Tapped Delay Line

                                                                                                                                                  aj             a1     a0

                                                                                                                                                       gj   …      g1     g0
M. E. Austin, “Decision-feedback equalization for digital
communication over dispersive channels,” MIT Lincoln Lab.,
p. 102, 1967, [Online]. Available:                                     Σ
http://dspace.mit.edu/handle/1721.1/4282                                                  +
                                                                                                                                                                    Decision                                                                            +
                                                                                                                                                                 -
M.E. Austin invented the DFE, described in this 1967 report.               Σ


                                                                                                                                                                             f-k  …       f-1

                                                                                                                                                ξ-k               ξ-1

                                                                                                         Feedback Tapped      Decision
                                                                                                                    Delay Line         Feedback

                                                      Based on Fig. 9.
                                                                  Structure of decision-feedback equalizer.

802.3dj Ad Hoc 4/21/2026                                                                                                        20

## Page 21

Industry Definition
MATLAB & Simulink, Communications Toolbox User Guide

• p. 14-7: “A DFE … contains a forward filter and a feedback filter.
 The forward filter is similar to a linear equalizer. The feedback filter
 contains a tapped delay line whose inputs are the decisions made
 on the equalized signal.”
• p. 15-12: Gives an example of a DFE equalizing a BPSK modulated
  signal “specifying a decision feedback LMS equalizer having eight
 forward taps [and] five feedback taps”





802.3dj May 2026 Meeting                                                                                                        21

## Page 22

IEEE 802.3 Definition

• Clause 68.6.1
     • “The reference equalizer is a decision feedback equalizer with defined tap number and
      spacing, as specified in 68.6.6.2.”
• Clause 68.6.2
     • “14 T/2-spaced feedforward equalizer taps; 5 T-spaced feedback equalizer taps”
• Please see these contributions to 802.3aq for 10GBASE-LRM, as pointed out by
  Chris Cole:
      • https://grouper.ieee.org/groups/802/3/10GMMFSG/public/jan04/bhoja_2_0104.pdf#page=8
      • https://grouper.ieee.org/groups/802/3/10GMMFSG/public/jan04/baek_1_0104.pdf#page=5
      • https://grouper.ieee.org/groups/802/3/10GMMFSG/public/mar04/swenson_1_0304.pdf#page=13
• Nowhere in 802.3 is a DFE consisting of a feedforward filter and a feedback filter referred to
  as “an FFE followed by a DFE”. In particular, clause 168 does not use that terminology.



802.3dj May 2026 Meeting                                                                                                        22

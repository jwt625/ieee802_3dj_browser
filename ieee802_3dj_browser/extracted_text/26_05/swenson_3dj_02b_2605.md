# Equalizer Optimization for TDECQ

## Page 1

Equalizer Optimization for
         TDECQ

                Norman L. Swenson                     Roberto Rodes
                    Affiliations: Nokia and Point2                    Affiliation: Coherent
                     Adee Ran                          Mike Dudek
                            Affiliation: Cisco                            Affiliation: Marvell
                    Guangcan Mi
                           Affiliation: Huawei

                                           Version 1.1g
                                    IEEE 802.3dj May Meeting
                                     14 May 2026

                    Comments Addressed: 92, 395, 396, 478
802.3dj May 2026 Meeting                                                                                                         1

## Page 2

Supporters

• Chris Cole, Coherent
• Richard Mellitz, Samtec
• Ali Ghiasi, Ghiasi Quantum
• Karl Muth, Broadcom





802.3dj May 2026 Meeting                                                                                                         2

## Page 3

Preview

• This presentation suggests changes to the draft specification that
 enable:
    • Well-defined equalizer convergence
    • Implementation with rapid execution times
• The goal was to remove ambiguity and facilitate repeatability while
 leaving room for alternative implementations
• This method optimizes mean squared error at a given sampling
 phase and finds the trial TDECQ at that sampling phase, then
 optimizes over the sampling phase to achieve the final TDECQ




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
                                                                                     Equalizer Model                                                                                      yn                                                                                                                                                                            Analysis
This slide was presented in
swenson_3dj_01_2605.pdf                                                                               zn-a                                                                              zn-a-14                                                                                      Input
                                                                                                                  r(t)         z(t)
                                                                                    Sampler                                                                                                                x(n)                                   +                                                                                                          x(n-1)
                                       AWGN
                                                             BT Filter   η(𝑡𝑡)

       802.3dj May 2026 Meeting                                                                    Figure 180-10                           4

## Page 5

Proposed changes to p.480




                                                                               as follows. For a given sampling phase 𝜙𝜙0 and assumed
                                                                                       variance σG2 for η (𝑡𝑡), calculate the equalizer coefficients
                                                                  𝒘𝒘= 𝑤𝑤𝑎𝑎𝑤𝑤𝑎𝑎+ 1 … 𝑤𝑤𝑎𝑎+ 14  and b that result in the
                                                                    minimum mean squared error (MMSE) between yn and x(n),
                                                                                       subject to the requirements of Table 180–16. With the
                                                                                               coefficients fixed, sweep the sampling phase from 𝜙𝜙0 − 𝑇𝑇                                                                                                                                                        2
                                                                                            to 𝜙𝜙0 + 𝑇𝑇2, and for each phase plot the scatter plot of the yn
                                                                                      values resulting from the test pattern sequence. An
                                                                            example eye diagram is shown in Figure 180-11. The
                                                                                                                                                                                                                                                                                   𝑇𝑇
                                                           a     feedback symbol x(n) changes at phase 𝜙𝜙= 𝜙𝜙0 − 2. Note:
                                                                                      the Gaussian noise η(t) added to r(t) in Figure 180-10 is not
                                                                                             reflected in the eye diagram; it is accounted for separately
                                                                    when estimating the SER in the analysis block.


                                                               This slide is a modified version of slide 6 in
                                                         swenson_3dj_01_2605.pdf. New text is
                                                                  highlighted.
Comment(s) Addressed: 92, 395, 396

    802.3dj May 2026 Meeting                                                                                                         5

## Page 6

This slide proposes changes to p. 481 in
                                                                      addition to those proposed in slide 7 of  Proposed changes to p. 481    swenson_3dj_01_2605.pdf.


                                                                              .05 UI before and after sampling phase 𝜙𝜙0





After the paragraph above, insert the following paragraph:
    As described further below, σG quantifies the amount of noise that can be added at the receiver while still
    achieving the target symbol error rate. For a given value of σG , the symbol error rate for the left histogram,
    SER_L, and that for the right histogram, SER_R, are estimated as described below using the tap coefficients
    optimized to minimize mean squared error at φ0 for that given value of σG . The nominal thresholds used in
    the estimation of the SER are the average power level Pave and Pave±OMATDECQ/3, as shown in Figure 180-11.
   When the SER is estimated, the thresholds are adjusted within 1% of their nominal values to minimize
    max(SER_L, SER_R). If max(SER_L, SER_R) is not within 1% of the target PAM4 SER of 4.56 x 10-4, the process
      is iterated, changing the value of σG and reoptimizing the equalizer taps until max(SER_L, SER_R) is within
   1% of the target. Having found the value of σG that causes the SER to fall within the target range, TDECQ(φ0)
      is calculated as described below. TDECQ(φ0) is then minimized over φ0 , which finds the optimal location of
    the histograms. TDECQ is the minimum value thus found.
                                                     Comment(s) Addressed: 92, 395, 396, 478
      802.3dj May 2026 Meeting                                                                                                         6

## Page 7

Proposed changes to p. 482





                                                                              This accounts for the Gaussian noise η  𝑡𝑡 added at the input of the reference
                                                                              equalizer in Figure 180-10.





                                                            This slide was presented in
                                                     swenson_3dj_01_2605.pdf





802.3dj May 2026 Meeting                                                                                                         7

## Page 8

Proposed changes to p. 483





                                                  feedforward section of the





                                                                         This slide was presented in
                                                                 swenson_3dj_01_2605.pdf





802.3dj May 2026 Meeting                                                                                                         8

## Page 9

Proposed changes to p. 483 (cont’d)


                                                        The iteration of 𝜎𝜎𝐺𝐺 and the tap values to hit
                                                              the target SER are covered in the text on
                                                                      slide 6.





     At a given sampling phase φ0, TDECQ(φ0) is given by Equation (180-12)

TDECQ(φ0)


                                                          Comment(s) Addressed: 92, 395, 396, 478
    Finally, TDECQ is determined by minimizing over ϕ0:
    TDECQ = min TDECQ(𝜙𝜙0)
                        𝜙𝜙0                                                       Replace with: “Alternative optimization
                                                   methods that achieve similar TDECQ values
                                                             are valid.”     802.3dj May 2026 Meeting                                                                                                         9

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

The Search
Comments I-395, I-396 (Swenson), Comment I-92 (Adee)
Suggested Resolution: Specify that an MMSE solution is compliant whenever
TDECQ or TECQ is evaluated.



802.3dj May 2026 Meeting                                                                                                        13

## Page 14

Test Definition Must Be Well-Defined and
  Implementable for Repeatability
   • It is impractical to do a brute force search to find a global
   optimum with 16+ degrees of freedom*
   • MMSE optimization is well established for DFE optimization – why
    aren’t we using it?
        • Algorithm is well-defined, implementable, and readily available





* There are (arguably) 23 degrees of freedom to search over:16 (taps) +1 (number of precursors) + 1 (phase) + 1 (noise level) + 3 (threshold levels) + 1 (histogram selection)



      802.3dj May 2026 Meeting                                                                                                        14

## Page 15

Brute Force Search vs MMSE for Decision Feedback Equalizer (DFE) optimization with
15 feedforward taps and 1 feedback tap (16 taps total)


                     Feature                 Brute Force Search              MMSE (Analytical Solution)
                                               Exhaustive search for the lowest           Direct solution of the Wiener-Hopf                    Mathematical Goal                                                Error/BER.                               equations.
                                                                                              Single point (intersection of 16 hyper-                     Search Space          16 −dimensional hyper-grid.                                                                                              planes).

                    Complexity Class             𝑂𝑂𝑆𝑆𝑁𝑁 where 𝑆𝑆 is steps and 𝑁𝑁= 16.           𝑂𝑂𝑁𝑁3  , where 𝑁𝑁= 16.

                     Estimated Operations   ≈1.2 × 1024(assuming 32 values/tap).   ≈4,096 floating-point operations.

                 Compute Time        ≈38,000 years (at 1 THz test rate).     ≈100 microseconds (on a standard PC).

                    Channel Knowledge     None required (blind testing).            Requires Pulse Response or Training Data.

                                                                               Guaranteed (instantly) for Mean Square                     Global Optimality       Guaranteed (eventually).                                                                                                       Error.
                                                                                  Accounts for noise via diagonal                    Noise Handling           Evaluates noise impact per iteration.                                                                                                 regularization.


802.3dj May 2026 Meeting                                                                                                        15

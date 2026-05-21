# Considerations for use of the MLSE model in COM

## Page 1

Considerations for use of
 the MLSE model in COM

           Adam Healey
            Broadcom Inc.
           May 2023 (r0)

## Page 2

Introduction

• A method to incorporate Maximum Likelihood Sequence Estimation
 (MLSE) into Channel Operating Margin (COM) has been proposed
   • shakiba_3dj_elec_01_230223 [1]
   • shakiba_3dj_elec_01a_230504 [2]

• This method has been incorporated into the COM calculation script
   • mellitz_3dj_elec_02_230223 [3]

• This presentation offers two considerations for the use of this method
  1. Reference point used to calculate COM improvement from MLSE
  2. Appropriate choices for equalizer parameters





IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                                2

## Page 3

Improvement in COM is a function of COM



                                                                                               Asymptotic gain = 10log10(1 + α2)
                                                                                                α = b1 = 1


                                                                                                α = 0.85

                                                                                                α = 0.75



                                                                                                α = 0.5





                                                                                                COM, dB
                                                         0                            3                         (DER0 = 1e−4)
NOTE – 1 + αD MLSE performance is based on a comparison of DFE DER to MSLE DER with additive white Gaussian noise.

IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                                3

## Page 4

But COM does not represent the receiver operating point

• Minimum COM limit allocates margin for receiver impairments not explicitly
  considered in the calculation (implementation “realities”)
• This COM limit must be exceeded for channel compliance
• A compliant receiver is one that produces an FEC symbol error ratio below
  the limit for a test setup that is calibrated to the COM limit
• DER0 used to calculate COM is related to the FEC symbol error ratio limit
• This suggests that the operating point for a minimally compliant receiver,
 connected to a minimally compliant transmitter with a minimally compliant
  channel, corresponds to COM near 0 dB





IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                                4

## Page 5

Receiver impairment allocation needs to be considered

• If the receiver were to implement an MLSE scheme that yielded the same
 performance as the proposed model, then ΔCOM would be lower because
  of its operating point
• This mismatch in ΔCOM becomes a reduction in the margin allocated for
  receiver implementation
• However, it could be argued that the margin allocated for implementation
  should be increased in consideration of the limitations of practical MLSE
  implementations





IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                                5

## Page 6

Example





                                                               To reach the channel limit (3 dB), COM must be
                                                                                at least 0.9 dB before the MLSE adjustment



                                        To reach the worst-case receiver operating point (0 dB), COM
               α = 0.85                must be at least −1.75 dB before the MLSE adjustment


                                                                        Actual receiver implementation margin
                                                                reduced to 2.65 dB from 3 dB





                                                                                                COM, dB
                                           −1.75              0         0.9                   3                         (DER0 = 1e−4)
NOTE – MLSE performance with additive white Gaussian noise.

IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                                6

## Page 7

Proposal #1

• Include receiver implementation margin in the calculation of ΔCOM
• This can be done by subtracting the minimum COM limit, COMmin, from
 SNRDFE in step 2 from shakiba_3dj_elec_01a_230504


                                                                 2
                                   1 𝐿+ 1  𝑚𝑎𝑖𝑛
              10log10 𝑆𝑁𝑅𝐷𝐹𝐸= 10log10                −𝐶𝑂𝑀𝑚𝑖𝑛
                                   3 𝐿−1   𝜎𝑛𝑜𝑖𝑠𝑒

                                                                     Subtraction of COMmin from SNRDFE                     𝑚𝑎𝑖𝑛          3
                   = 𝜎𝑛𝑜𝑖𝑠𝑒       𝑆𝑁𝑅𝐷𝐹𝐸         effectively reduces this term by the
               𝐿−1          𝐿2 −1                      −𝐶𝑂𝑀𝑚𝑖𝑛20Τ                                                                            factor 10

• If noise coloring is considered, it is also necessary to define correlation
  coefficients corresponding to the “implementation noise”
• It may also be acceptable to set COMmin to accommodate penalties due
  noise coloring

IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                                7

## Page 8

Selection of reference equalizer to use with MLSE

• Derivation of ΔCOM was based on a linear equalizer e.g., feed-forward
  equalizer (FFE), followed by MLSE
• 1-tap decision feedback equalizer included for the purpose deriving the
  partial response target, 1+αD, used by MLSE (α = b1)
• However, the “standard” COM reference receiver is based on a multi-tap
  decision feedback equalizer (DFE)
• While ΔCOM can be computed for a multi-tap DFE, does the result make
 sense?





IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                                8

## Page 9

Adding MLSE to a multi-tap DFE reference receiver

• Addition of ΔCOM for a multi-tap DFE reference receiver suggests the
  following reference architecture


                                             b2D2 + ... + bNDN

                                                DFE removes residual inter-symbol interference                                                                   Slicer
                                                                       leaving only the desired partial response

                                                   b1D

                        Linear                                             1 + b1D
                       equalizer                                    MLSE

• However, COM calculation only considers the probability of DFE error
  “events” and not the impact those events have on subsequent blocks


IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                                9

## Page 10

MLSE performance degraded by DFE errors


               b1 = α = 0.85                                    b1 = α = 0.85                                    b1 = α = 0.85
               b2 = 0, b3 = 0                                    b2 = 0.2, b3 = 0                                  b2 = 0.5, b3 = 0.3




          DFE
 MLSE w/ DFE





  Dashed curves are from shakiba_3dj_elec_01_230223 slides 34 (DFE) and 39 (MLSE).
  Markers are from Monte Carlo simulation of 10 million PAM-4 symbols with additive white Gaussian noise (results include error extension).




IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                               10

## Page 11

Consider a different interpretation

• ΔCOM is too optimistic when applied to a multi-tap DFE reference receiver
• Techniques to enable coexistence of DFE and MLSE tend to be expensive
 (and only partially effective)
• What if the multi-tap DFE reference receiver is not intended to represent
 an actual DFE, but instead is a convenient proxy for an FFE?





IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                               11

## Page 12

Can DFE be used as a proxy for FFE?


                                                         0.5D2+0.3D3
                                                                                        Noise enhancement penalty for FFE                                                                      2 taps

                                                                                                                          100                  CTLE                                          Slicer
                                                                                                                           8

                          AWGN                      0.85D     1                                                                                                                           7
           0.85

                    0.5                                                                                                          6                      DFE simply deletes unwanted inter-symbol                           0.3
                                  interference (ignoring errors, error extension)
     0     1     2     3         FFE requires more taps to do a similar job
Partial response at CTLE output        and it enhances noise
                                                                                                                           5

             CTLE               FFE                       Slicer

                                              n taps
                                                                                                                                             4-tap FFE
                     AWGN                            0.85D

      CTLE = continuous-time linear equalizer

         IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                               12

## Page 13

Smaller DFE corrections lead to smaller differences

                                                                                           Noise enhancement penalty                                                                0.2D2
                                                                                                                                                                             7, 8, 100
                                                                         1 tap                                                     6

                  CTLE                                          Slicer                                                                                                                            5


                          AWGN                      0.85D     1
           0.85
                                                                                                                                                      4-tap FFE

                    0.2
                     FFE requires fewer taps (but still more than DFE)
                       and noise enhancement penalty is reduced     0     1     2     3
Partial response at CTLE output


             CTLE               FFE                       Slicer

                                              n taps

                     AWGN                            0.85D



         IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                               13

## Page 14

Trade-offs between FFE and multi-tap DFE

• FFE requires more taps to approach DFE performance but cannot match
 DFE performance in the presence of input-referred noise
• While error extension is expected to be lower for FFE, error ratio targets
  are set assuming DFE-like error extension (no benefit given to FFE)
• FFE enables pre-cursor inter-symbol interference correction which can be
 expected to reduce the amount transmitter de-emphasis
• Lower transmitter de-emphasis suggests a high ratio of signal to noise at
  the receiver input which could improve FFE performance
• A multi-tap DFE reference receiver sweeps all of these trade-offs into the
 margin allocated for receiver implementation
• Since and MLSE-based receiver will most likely use FFE, FFE is the better
 performance reference for the application of ΔCOM




IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                               14

## Page 15

Proposal #2

• In order to take advantage of ΔCOM, stick close to the reference receiver
 used for the ΔCOM derivation
• This means the reference receiver should be FFE-based when MLSE is
  considered
• This requires formalization of an FFE-based (with 1-tap DFE) reference
  receiver
• Multi-tap DFE reference receiver could still be considered when ΔCOM is
 assumed to be 0 (no MLSE)
• However, pay attention to the number of taps assumed, and the limits on
  the coefficient magnitudes





IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                               15

## Page 16

References

[1] Shakiba, “A Path toward Incorporating Advanced Signal Processing in
    Electrical Channel Performance Assessment – Recap”, February 2023
[2] Shakiba, “Analysis of Noise Coloring Effect on MLSE COM Using Error
   Events”, April 2023
[3] Mellitz, “COM 4.0 Update”, February 2023





IEEE P802.3dj Task Force, May 2023 (r0)                                                                                                               16

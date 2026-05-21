# ERL and Impedance Terminology

## Page 1

ERL and Impedance Terminology

              Norman L. Swenson
                        Norman Swenson Consulting
                                     Affiliated with Nokia, Point2
                   14 July 2025



                    Associated with comments 653, 59-66, 514, 595-599, 611-614




IEEE 802.3dj 14 July 2025 Interim                       ERL and Impedance Terminology                                                 1

## Page 2

Overview

• Several comments against 802.3dj 2.0 suggest changes to the
 reference impedance 𝑍𝑍0 for scattering parameter calculation
 and/or measurement
• A precise definition of impedance terms can avoid changing the
 well-established differential reference impedance of 100 ohms
• Accurate calculation of return loss and insertion loss is still
 possible even if the characteristic impedance of the channel
 between network elements differs from the assumed reference
 impedance of 100 ohms




IEEE 802.3dj 14 July 2025 Interim                       ERL and Impedance Terminology                                                 2

## Page 3

Terminology


•  Restrict our attention to two-port network elements
• Characteristic impedance: a ratio of voltage wave to current wave for a given transmission line or
  waveguide
       •  This is a physical characteristic of the waveguide or transmission line and depends upon material and geometry
• Reference impedance: the impedance assumed at the terminals of a network element for calculating
  s-parameters, or the impedance load on network ports when measuring s-parameters
       •  In general this may be complex, but we will only deal with real reference impedances in this presentation.
• Source impedance: The internal impedance of, or in series with, a source generator attached to the
  input of a network element
• Termination impedance: The load impedance placed across the output terminal of a network element





IEEE 802.3dj 14 July 2025 Interim                       ERL and Impedance Terminology                                                 3

## Page 4

No Need to Change Reference Impedance from Well-Established 100 Ohms

                                                                                                                                                                                        𝑍𝑍𝑠𝑠                        Two-Port                                                                                     Two-Port
    𝑍𝑍𝑐𝑐        1    Network   2                  𝑍𝑍𝑐𝑐                                       1    Network   2     𝑍𝑍𝑇𝑇
                      Element                                                                                Element

•   If the characteristic impedance 𝑍𝑍𝑐𝑐 for the medium is the same on both sides of the element, it makes sense to set 𝑍𝑍0 = 𝑍𝑍𝑐𝑐
          •   What if the characteristic impedance is not the same on both sides?
          •  We are using normalized s-parameters where the reference impedance is the same for both ports. We could instead use generalized s-parameters and use power waves instead
             of voltage waves [1, Sec. 4.3],[2], where 𝑍𝑍0,𝑛𝑛 is specified for each port, but we do not need that complication
•  Consider the two-port network element in the upper right, terminated at port 2 with impedance 𝑍𝑍𝑇𝑇, and fed with a source of
  impedance 𝑍𝑍𝑠𝑠 on port 1.
• We can calculate s-parameters using any arbitrary 𝑍𝑍0
          •     If the source impedance and termination impedance match 𝑍𝑍0, then the reflection coefficients at each port are given directly by 𝑠𝑠1,1 and 𝑠𝑠2,2
          •     If not, the reflection coefficients can be computed by cascading the s-parameters with the s-parameters of the source and load impedances using the same 𝑍𝑍0
•  For example, consider the reflection coefficient γ (and hence return loss) at port 1 in the upper right
         •  γ depends only on 𝑍𝑍𝑠𝑠 and 𝑍𝑍in, the impedance looking into port 1 of the terminated two-port network element
         •    𝑍𝑍in is independent of the reference impedance 𝑍𝑍0 chosen to define 𝑆𝑆(𝑍𝑍0)
         •  The scattering matrix for the cascade of the two-port network element with the terminating load is computed as usual
•  The return loss (and, in particular, ERL) is independent of the reference impedance used to compute 𝑆𝑆
          •   However, it does depend on 𝑍𝑍𝑇𝑇 and 𝑍𝑍𝑠𝑠, and both should be specified (and not assumed to be 𝑍𝑍0, the reference impedance)

         [1] D. M. Pozar, Microwave Engineering, 4th ed., 2012
         [2] K. Kurokawa, Power Waves and the Scattering Matrix, IEEE Trans. On Microwave Theory and Techniques, March 1965, pp. 194-202

 IEEE 802.3dj 14 July 2025 Interim                       ERL and Impedance Terminology                                                 4

## Page 5

Recommendation


                                     = 100Ω• Keep the well-established differential reference impedance 𝑍𝑍0
• Compute (or measure) s-parameters for all network elements using the same
  reference impedance so they can be successfully cascaded
• Explicitly account for source impedance and termination impedance when
 computing ERL





IEEE 802.3dj 14 July 2025 Interim                       ERL and Impedance Terminology                                                 5

## Page 6

Appendix: Example Calculation for
Lossless Two-Wire Transmission Line





IEEE 802.3dj 14 July 2025 Interim                       ERL and Impedance Terminology                                                 6

## Page 7

Example: Two-Wire Lossless Transmission Line with
                                                                                                                                                          𝑙𝑙Characteristic Impedance 𝑍𝑍𝑐𝑐, Phase Constant 𝛽𝛽, and Length

• Let 𝑍𝑍0 denote the reference impedance. For an arbitrary 𝑍𝑍0, the scattering matrix, which is a function of
  the reference impedance, is given by





       •  This can be computed using ABCD matrices as given in [1, Sec. 4.4]. Or it can be calculated by assuming a 𝑍𝑍0 matching 𝑍𝑍𝑐𝑐
         (given below) and then doing a reference impedance transformation as in
         https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_III_-
        _Networks_(Steer)/02%3A_Chapter_2/2.4%3A_Generalized_Scattering_Parameters Sec. 2.4.5
• When 𝑍𝑍0 = 𝑍𝑍𝑐𝑐, matching the reference impedance to the (real) characteristic impedance, this
  simplifies as expected to





IEEE 802.3dj 14 July 2025 Interim                       ERL and Impedance Terminology                                                 7

## Page 8

Calculate the Reflection Coefficient 𝛾𝛾 for the Transmission Line
Terminated with Impedance 𝑍𝑍𝑇𝑇 Using Real Reference Impedance 𝑍𝑍0

                                                                                                        𝑍𝑍𝑇𝑇−𝑍𝑍0
•  The s-parameter for the one-port network element 𝑍𝑍𝑇𝑇 using reference impedance 𝑍𝑍0 is    𝑠𝑠𝑇𝑇(𝑍𝑍0) =                                                                                                      𝑍𝑍𝑇𝑇+ 𝑍𝑍0
•  Cascading this with 𝑆𝑆𝑍𝑍0  gives a new one port network element with s-parameter

                                                    𝑠𝑠𝑇𝑇(𝑍𝑍0)𝑆𝑆(𝑍𝑍0)1,2𝑆𝑆(𝑍𝑍0)2,1      sin(𝛽𝛽𝛽𝛽) (𝑍𝑍𝑐𝑐2 −𝑍𝑍0𝑍𝑍𝐿𝐿) + 𝑖𝑖𝑍𝑍𝑐𝑐(𝑍𝑍0 −𝑍𝑍𝐿𝐿) cos(𝛽𝛽𝛽𝛽)
                 𝑠𝑠11,cascade(𝑍𝑍0) = 𝑆𝑆(𝑍𝑍0)1,1 +              =
                                 1 −𝑠𝑠𝑇𝑇(𝑍𝑍0)𝑆𝑆(𝑍𝑍0)2,2        sin(𝛽𝛽𝛽𝛽) (𝑍𝑍0𝑍𝑍𝐿𝐿+ 𝑍𝑍𝑐𝑐2) −𝑖𝑖𝑍𝑍𝑐𝑐(𝑍𝑍0 + 𝑍𝑍𝐿𝐿) cos(𝛽𝛽𝛽𝛽)

•  For 𝑍𝑍0 = 𝑍𝑍𝑐𝑐, this simplifies to   𝑠𝑠11,cascade(𝑍𝑍𝑐𝑐) = 𝑒𝑒−2𝛽𝛽𝑙𝑙𝑍𝑍𝑇𝑇−𝑍𝑍𝑐𝑐
                                                        𝑍𝑍𝑇𝑇+ 𝑍𝑍𝑐𝑐

•  Given the reference impedance 𝑍𝑍0, the impedance looking into this one port network element can be computed as
                          1 + 𝑠𝑠11,cascade(𝑍𝑍0)    𝑍𝑍𝑐𝑐(𝑍𝑍𝑇𝑇cos(𝛽𝛽𝑙𝑙) + 𝑖𝑖𝑍𝑍𝑐𝑐sin(𝛽𝛽𝑙𝑙))
                           𝑍𝑍in(𝑍𝑍0) = 𝑍𝑍0          =
                          1 −𝑠𝑠11,cascade(𝑍𝑍0)       𝑍𝑍𝑐𝑐cos(𝛽𝛽𝑙𝑙) + 𝑖𝑖𝑍𝑍𝑇𝑇sin(𝛽𝛽𝑙𝑙)
                                                                                                𝑍𝑍in(𝑍𝑍0) = 𝑍𝑍in(𝑍𝑍𝑐𝑐) = 𝑍𝑍in•  Note that this input impedance is independent of the reference impedance 𝑍𝑍0 chosen.
                                                                                          𝑍𝑍in −𝑍𝑍𝑠𝑠
•  Therefore the reflection coefficient, given by 𝛾𝛾=                , is independent of 𝑍𝑍0
                                                                                          𝑍𝑍in + 𝑍𝑍𝑠𝑠
•  This result holds for an arbitrary two-port network.



IEEE 802.3dj 14 July 2025 Interim                       ERL and Impedance Terminology                                                 8

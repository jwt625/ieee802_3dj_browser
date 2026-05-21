# Considerations for CR Baseline: MDI and Test Fixtures

## Page 1

802.3dj - Considerations for
 CR Baseline: MDI and Test Fixtures





Chris DiMinico
PHY-SI LLC/SenTekse LLC
cdiminico@ieee.org



                                                                               1
                              802.3dj Task Force

## Page 2

Purpose

•  Considerations for CR Baseline: MDI naming and Test Fixtures





                                                                                    2
                                   802.3dj Task Force

## Page 3

Contributors - MDI naming

• Samuel Kocsis - Amphenol
• Nathan Tracy, Kyle Sammon - TE
•  Scott Sommers - Molex





                                                                                    3
                                   802.3dj Task Force

## Page 4

MDI specifications

  •   MDI connector naming - 802.3dj - CL179.13 -
           -    Annex 179C (normative) MDIs for 200GBASE-CR1, 400GBASE-CR2, 800GBASE-CR4,
           and 1.6TBASE-CR8
           -    Annex 179D (informative) Cable assemblies and hosts for 200GBASE-CR1, 400GBASE-
           CR2, 800GBASE-CR4, and 1.6TBASE-CR8

            179.13 MDI specifications

            The MDI couples the PMD (specified in Equation 179.8 and Equation 179.9) to the cable
           assembly (specified in Equation 179.12).

           Annex 179C specifies the MDIs for 200GBASE-CR1, 400GBASE-CR2, 800GBASE-CR4, and
           1.6GBASE-CR8.

      — 200GBASE-CR1 has five specified MDI connectors: SFP224, SFP-DD224, QSFP224,
           QSFP-DD1600, and OSFP1600.

      — 400GBASE-CR2 has four specified MDI connectors: SFP-DD224, QSFP224, QSFP-
           DD1600, and OSFP1600.

      — 800GBASE-CR4 has three specified MDI connectors: QSFP224, QSFP-DD1600, and
           OSFP1600.

      — 1.6GBASE-CR8 has two specified MDI connectors: QSFP-DD1600 and OSFP1600.


                                   802.3dj Task Force

## Page 5

Test Fixture Specifications

• Review methodology for accounting for the effects of the differences
  between the insertion loss of an actual test fixture and the reference
  802.3dj test fixture insertion losses.
     -  Consider IEEE 370 specification methods "for quantifying and
       validating test fixture accuracy"
     -  Procedures for TP2 (TX) and TP3 (RX) measurements with
       "accounting".





                                                                                    5
                                   802.3dj Task Force

## Page 6

Contributors - Test Fixture Content

• Jason Ellison, Curtis Donahue - Rohde & Schwarz
•  O.J. Danzy, Rick Rabinovich, Mike Resso - Keysight
• Sam Kocsis - Amphenol
•  Rich Mellitz - Samtec





                                                                                    6
                                   802.3dj Task Force

## Page 7

Background

 •    Baseline adoption
        -   TP1-TP4 and MCB IL adopted
        -   MTF and HCB TBD





                                                                                    7
                                   802.3dj Task Force

## Page 8

HCB IL

•   HFSS model results presented; feasibility - HCB 3.4 dB @53.125 GHz
•    Achieving 3.4 dB HCB TF meeting SI that's mechanically reliable (cycle life) challenging
•    Considerable interest in minimizing HCB IL for TP2/TP3 measurements





  Source: https://www.ieee802.org/3/df/public/adhoc/electrical/22_0502/diminico_3df_01_220502.pdf



                                                                                    8
                                   802.3dj Task Force

## Page 9

802.3ck - TP2/TP3 TF (HCB) and CATF (MCB) reference IL

•  The effects of differences between the insertion loss of an actual test fixture and the
   reference insertion loss are to be accounted for in the measurements without guidance.





                                                                                                                       9





                                                                                     9
                                    802.3dj Task Force

## Page 10

IEEE 370 specification test fixture accuracy

   •   802.3ck HCB measured to 67.5 GHz
         -    2xcal IL @ 53.125 - ~ 8.8 dB
         -  HCB IL @ 53.125 - ~ 4.4 dB





                                                                              •  One of the initial tests mentioned
                                                                          in IEEE 370 is the self de-embed,
                                                                 or residual test.
                                                                              •  This test will show how well a 2x
                                                                   thru fixture can be de-embedded
                                                          from itself.
                                                                              •  Measurements of a 2x thru cal
                                                                   structure of a 802.3ck host
                                                         compliance board (HCB) was
                                                     used in the self-de-embed test.





                                                                                                                           10


                                                                                    10
                                    802.3dj Task Force

## Page 11

IEEE 370 - self de-embed, or residual test





                                                                                 •    The ‘residual’ results would
                                                                             ideally be a perfect 0 dB
                                                                  transmission and 0 degrees
                                                         phase response.

                                                                                 •    Due to measurement and
                                                                        calculation uncertainties, there
                                                                                          will be some artifacts remaining
                                                              from the process. To bound the
                                                            response the recommended limits
                                                                           of +/- 0.1 dB for magnitude and
                                                                              +/- 1 degree for phase are
                                                                       applied.

                                                                                 •    802.3ck signaling rate 56.125
                                                       GHz. Nyquist 26.56 GHz





                                                                                                                      11


                                                                                            11
                                    802.3dj Task Force

## Page 12

IEEE 370 - FER1, FER2, and FER3

  •  HCB 2x-thru measurement is compared against FER1, FER2, and FER3.
  •   Limit lines are added to show the fixture meets these requirements to at least the Nyquist frequency of
    200G PAM4 serial data, 53.125 GHz. Examining the data at higher frequencies, the HCB exceeds FER
    3 near 62 GHz.


                                                                                                •   Validated test fixtures are deemed suitable to
                                                                be used to account for differences in
                                                                measurement to reference IL (de-embedding).





                                                                                                                  12



                                                                                      12

                                   802.3dj Task Force

## Page 13

Summary Test Fixtures

• Review methodology for accounting for the effects of the differences
  between the insertion loss of an actual test fixture and the reference
  802.3dj test fixture insertion losses.
     -  Consider IEEE 370 specification methods "for quantifying and
       validating test fixture accuracy"
     -  Procedures for TP2 (TX) and TP3 (RX) HCB measurements to
       adjust HCB IL to reference IL.





                                                                                   13
                                   802.3dj Task Force

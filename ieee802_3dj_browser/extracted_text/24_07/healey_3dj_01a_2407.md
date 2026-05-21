# Modification to the calculation of COM for an MLSD reference receiver

## Page 1

Modification to the calculation of
COM for an MLSD reference receiver


              Adam Healey, Raj Hegde
                    Broadcom Inc.
               IEEE P802.3dj Task Force
                          July 2024 (r1)

## Page 2

Problem statement

                                    • Let COMDFE be the channel operating margin
                                   for a reference receiver with decision feedback
                              equalization (DFE)
                                    • Let DCOM be the difference between COM for
                        a reference receiver with maximum likelihood
                         sequence detection (MLSD) and COMDFE
                                    • DCOM is related to COMDFE
                                    • However, the receiver impairment model used
                                to compute COMDFE is incomplete
                                    • As a result, DCOM may be larger than what an
           b1 < 0.6                   actual implementation would experience      0.6 < b1 < 0.7
      0.7 < b1 < 0.8
      0.8 < b1


                                       NOTE — The MLSD channel model is 1+b1D, where D is a 1 unit interval delay.

IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                                2

## Page 3

Relationship between channel and receiver requirements

  A compliant channel must provide a minimum COM = 20 log10(As / Ani) > COMmin at DER0


                                                                   P(y) (cumulative distribution function)

   Noise and interference for a
compliant receiver implementation

                                                      A compliant receiver implementation must
                                                    DER0  operate with a detector error ratio (DER) no
                                                                                greater than DER0 over a compliant channel


                               Noise and interference included
                                             in the calculation of COM                                                   DCOM is computed for a lower DER value
                                                         DERDFE   than what a receiver implementation might
                                                                             experience

                                                                        y (amplitude)
                  −As (signal)            −Ani


        IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                                3

## Page 4

Some possible modifications to the DCOM calculation

• Different ways to approximate the impact of receiver impairments are
  considered

         Label                                      Description
Add white Gaussian noise    • Add a constant to the receiver noise power spectral density Srn(q)
                                     • Increase the value of the constant until COMDFE is reduced by COMmin

Scale signal                     • Scale (reduce) As by the factor 10^(−COMmin / 20)
                                     • No change to the noise and interference amplitude distribution or power
                               spectral density
Scale receiver noise           • Scale (increase) Srn(q) by a constant factor
                                     • Increase the value of the constant until COMDFE is reduced by COMmin

• Different approaches result in different distributions and coloring of the
  total noise and residual inter-symbol interference
• Changes are applied after optimization of variable parameters


 IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                                4

## Page 5

Impact of the impairment allowance on DCOM


    Add white Gaussian noise                                  • COMmin = 3 dB     Scale signal
     Scale receiver noise                                  • For COM < COMmin, including the impairment
                          allowance generally reduces DCOM
                                  • Reduction in DCOM increases with decreasing
                     COMDFE
                                  • The change in DCOM is also influenced by the
                                distribution and coloring of the total noise and
                             residual inter-symbol interference
                                  • The “scale receiver noise” approach provides
                      more conservative results





IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                                5

## Page 6

Another approach

                                  • The nature of the impairments that consume
                            the allowance is implementation-specific and
                            unspecified
                                  • The amplitude distribution and power spectral
                            density of these impairments are not known
                                  • A simpler, conservative, bound could be used
                               to abstract these implementation details
                                  • The MLSD implementation allowance Q could
                       be made a function of COMDFE
                                  • E.g., Q(COMDFE) = 0.57 −0.1 COMDFE               y = 0.1 x – 0.57





IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                                6

## Page 7

Summary and conclusions

• Definition of DCOM for the MLSD reference receiver is optimistic relative to
 a receiver implementation
• This is because the calculation is based on a noise distribution and power
  spectral density that does not include all receiver impairments
• COMmin provides an allowance for these additional impairments
• Propose to include a proxy for the impairments allowed via COMmin in the
  calculation of DCOM
• Recommend that receiver noise be scaled (after variable parameters have
 been optimized) to represent the additional impairments or define a MLSD
  implementation allowance Q that is a function of COMDFE
• If “pre-screening” is done (compute DCOM only for DERDFE no greater than
 a given value), DERDFE should include the additional impairment allowance





IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                                7

## Page 8

Back-up





IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                                8

## Page 9

DCOM for each of the different calculation methods


   Baseline                                      Baseline                                      Baseline
  Add white Gaussian noise                     Scale signal                                 Scale receiver noise





IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                                9

## Page 10

Test case definition (133 x 3 = 399 test cases)

KR channel source files                    Number of cases       CR channel source files                    Number of cases

shanbhag_3dj_02_2305                        4                       shanbhag_3dj_01_2305                        6

weaver_3dj_02_2305                          36                        kocsis_3dj_02_2305                           5

weaver_3dj_elec_01_230622                    4                        lim_3dj_03_230629                            1

mellitz_3dj_02_elec_230504                     27                       lim_3dj_04_230629                            1

mellitz_3dj_03_elec_230504                     25                        lim_3dj_07_2309                              1

akinwale_3dj_01_2310                         7                         akinwale_3dj_02_2311                         4

Total                                       103                      weaver_3dj_02_2311                          12

                                                                                        Total                                       30


        Parameter                Model A1               Model A2                    Model B                Units   Information

package_tl_gamma0_a1_a2                    [5e−4, 8.9e−4, 2e−4]                           [5e−4, 6.5e−4, 2.93e−4]             var.

       package_tl_tau                            6.141e−3                                   6.141e−3             ns/mm

      package_Z_c                              [87.5, 87.5; 92.5, 92.5]                       [87.5, 87.5; 95, 95; 100, 100; 78, 78]   Ohm       [TX, RX]

         z_p (TX)                        [12; 1.8]                       [33; 1.8]                          [45; 2; 1.3; 1.5]         mm

       z_p (NEXT)                      [12; 1.8]                       [33; 1.8]                          [45; 2; 1.3; 1.5]         mm

       z_p (FEXT)                       [12; 1.8]                       [33; 1.8]                          [45; 2; 1.3; 1.5]         mm

        z_p (RX)                        [12; 1.8]                       [33; 1.8]                          [44; 2; 1.3; 1.5]         mm

         C_p                                                     [40e−6, 40e−6]                                   nF       [TX, RX]



 IEEE P802.3dj Task Force, July 2024 (r1)                                                                                                               10

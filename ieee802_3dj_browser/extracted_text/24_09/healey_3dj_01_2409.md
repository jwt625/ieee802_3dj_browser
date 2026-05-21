# Proposed changes to 178A.1.11

## Page 1

Proposed changes to 178A.1.11
                (comment #327)

               Adam Healey
                Broadcom Inc.
            IEEE P802.3dj Task Force
               September 2024 (r0)

## Page 2

Introduction

• Channel Operating Margin (COM) for a reference receiver based on maximum-likelihood
  sequence detection (MLSD) is computed using the following expression

        𝐶𝑂𝑀= 𝐶𝑂𝑀𝐷𝐹𝐸+ 20log10 −𝑃−1 𝐷𝐸𝑅𝑀𝐿𝑆𝐷 Τ𝐴𝑠= 𝐶𝑂𝑀𝐷𝐹𝐸+ ∆𝐶𝑂𝑀𝑀𝐿𝑆𝐷

• The first term, 𝐶𝑂𝑀𝐷𝐹𝐸, is the COM for a reference receiver based on decision feedback
  equalization (DFE)
• The second term is a “gain” for the MLSD-based reference receiver relative to the DFE-
  based reference receiver
•  It was observed in healey_3dj_01a_2407 that the MLSD gain may be over-estimated
• This contribution provides further explanation of the issue and a proposal for changes to
  the draft





IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                           2

## Page 3

Review of COM for a DFE-based reference receiver

                                                 • Within the COM framework, receiver performance
           Worst-case receiver                      is measured in terms of detector error ratio (DER)
               operating point
                                𝐷𝐸𝑅0 = 2e−4                                                 • COM is computed relative to a detector error ratio
                                                   limit 𝐷𝐸𝑅0
                                                 • When COM is 0 dB, the receiver DER is equal to
                               𝐷𝐸𝑅0
                      Calculated receiver           • A compliant channel is required have at least 3 dB
                         operating point           3e−7                 COM which suggests that DER is much better than
                               𝐷𝐸𝑅0
                                                 • A compliant receiver DER may be as high as 𝐷𝐸𝑅0
                                     over a compliant channel
                                                 • This suggests that the 3 dB limit is an allowance for
                                          additional impairments that were not included in the
                    Allowance for                calculation of COM
                   additional impairments

                                            NOTE – Examples shown are for additive white Gaussian noise and use the channel
                                                        model 1 + 0.85D.
IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                           3

## Page 4

Motivation for an MLSD-based reference receiver

           Worst-case receiver                    • Any value of COM greater than 0 corresponds to               operating point
                                        8e−4      a DER below the limit

                                𝐷𝐸𝑅0 = 2e−4                                                 • When COM is below 3 dB, the concern is that a
                                         receiver that uses the full impairment allowance
                   Calculated receiver                 will yield a DER above the limit
                     operating point
                                       4e−6       • In other words, the calculated margin is less than
                                       the assumed impairment allowance
                                                 • For these channels, the MLSD-based reference
                                         receiver can be used to improve the calculated
                                         receiver operating point and possibly achieve the
                                      desired 3 dB margin



               Allowance for
             additional impairments




IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                           4

## Page 5

MLSD gain is a function of the calculated operating point

           Worst-case receiver                         • The effective gain of the MLSD-based reference               operating point
                                            receiver is related to 𝐶𝑂𝑀𝐷𝐹𝐸
                                                      • In the region of interest, the MLSD gain tends to
                                          increase with increasing 𝐶𝑂𝑀𝐷𝐹𝐸
                                          2.13 dB             • This MLSD gain is currently computed using the
                                            calculated receiver operating point
                                                      • However, the calculated receiver operating point                     Calculated receiver
                        operating point                    is optimistic
                                                      •  It enforces margin to allow for impairments that
                                         are not included in the calculation
                                             1.8 dB
                                                      • The MLSD gain should be calculated based on
                                          the worst-case operating point which accounts
                                                   for the consumption of this margin





IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                           5

## Page 6

July 2024 straw polls (refer to motions_3dj_2407)

                                                       • General agreement that something should be
                                    done





                                                       • Some preference for “Option A” (scale the
                                              receiver noise)




                                                       • This contribution provides the set of changes
                                          corresponding to “Option A”

IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                           6

## Page 7

Overview of the proposed changes, 1 of 4

                                                 • Compute 𝐶𝑂𝑀𝐷𝐹𝐸from the cumulative distribution
                                         function of noise and interference amplitude 𝑃𝑦
                                          𝑃(𝑦)       as currently defined in the draft





          𝐷𝐸𝑅0





                    𝐶𝑂𝑀𝐷𝐹𝐸= 2 dB





IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                           7

## Page 8

Overview of the proposed changes, 2 of 4

                                                 • Define a new cumulative distribution function 𝑃𝑎𝑛𝑦
                                           that is 𝑃𝑦with additional noise

                                      𝑃𝑎𝑛(𝑦)  𝑃(𝑦)                                                 • The additional noise represents impairments allowed
                                  by the minimum COM limit but not explicitly included
                                              in the calculation of 𝑃𝑦
                                                 • This is not an “implementation penalty” for MLSD
          𝐷𝐸𝑅0
                                                 •  It is included so that the MLSD gain is calculated in
                                       the correct context

                   3 dB penalty

                                                 • Note that a corresponding adjustment must also be
                             made to the power spectral density of the noise and
                                         interference
                                                 • This is addressed in the list of detailed changes



IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                           8

## Page 9

Overview of the proposed changes, 3 of 4

                                                 • Compute 𝐷𝐸𝑅𝑀𝐿𝑆𝐷using 𝑃𝑎𝑛𝑦instead of 𝑃𝑦
                                                 • Compute the corresponding MLSD gain
                                      𝑃𝑎𝑛(𝑦)  𝑃(𝑦)
                                   ∆𝐶𝑂𝑀𝑀𝐿𝑆𝐷= 20log10 − 𝑃𝑎𝑛−1 𝐷𝐸𝑅𝑀𝐿𝑆𝐷 Τ𝐴𝑠

                                                 • Apply the gain to 𝐶𝑂𝑀𝐷𝐹𝐸to yield COM for the
          𝐷𝐸𝑅0                               MLSD-based receiver

          𝐷𝐸𝑅𝑀𝐿𝑆𝐷
                           𝐶𝑂𝑀= 𝐶𝑂𝑀𝐷𝐹𝐸+ ∆𝐶𝑂𝑀𝑀𝐿𝑆𝐷
                         1.8 dB  2 dB
                                                 • The resulting value of COM provides the same
                                    allowance for additional impairments as 𝐶𝑂𝑀𝐷𝐹𝐸
                                                 •  If needed, the COM limit could be increased to
                                        allow for additional MLSD-specific impairments
             𝐶𝑂𝑀= 3.8 dB





IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                           9

## Page 10

Overview of the proposed changes, 4 of 4



                                    𝑃(𝑦)                                                 • When 𝐷𝐸𝑅𝑀𝐿𝑆𝐷is computed using 𝑃𝑦, the MLSD
          𝐷𝐸𝑅0                                      gain is over-estimated by more than 0.3 dB
                                                 • The additional gain due to this over-estimation will
            𝐶𝑂𝑀= 4.13 dB                                     tend to “disappear” as the impairment allowance is
                               consumed
                                                 • This effectively reduces the impairment allowance
                                  by more than 0.3 dB

                       2.13 dB  2 dB





          𝐷𝐸𝑅𝑀𝐿𝑆𝐷





IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                         10

## Page 11

Proposed changes, 1 of 5

Change 178A.1.11 as follows.
178A.1.11 Maximum likelihood sequence detection
[ ... ] This modification is defined by Equation (178A–36).

  𝐶𝑂𝑀= 𝐶𝑂𝑀𝐷𝐹𝐸+ 20log10 −𝑃𝑎𝑛−1 𝐷𝐸𝑅𝑀𝐿𝑆𝐷 Τ𝐴𝑠−𝑄                            (178A–36)

where 𝑃𝑎𝑛(𝑦) is defined in 178A.1.11.1 and 𝐷𝐸𝑅𝑀𝐿𝑆𝐷is defined by Equation (178A–37) and 𝑄is a
specified MLSD implementation allowance.





NOTE—Subtracting 𝑄from COM is no different than specifying that the minimum COM limit is a larger number
(e.g., 3 dB + 𝑄). It is proposed that we remove 𝑄and specify a minimum COM limit that can accommodate all
remaining receiver impairments including MLSD implementation penalties. This change is unrelated to the rest of
the proposal and does not need to be included if an explicit accounting of 𝑄is desired.

IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                         11

## Page 12

Proposed changes, 2 of 5

Insert a new subclause before 178A.1.11.1 and renumber the subsequent subclauses accordingly.
178A.1.11.1 Additional receiver noise
The receiver noise is increased before COM for the MLSD reference receiver is computed. The
increased noise represents additional receiver impairments allowed by the minimum COM limit but not
explicitly included in the calculation of 𝐶𝑂𝑀𝐷𝐹𝐸. Let 𝑆𝑎𝑛𝜃  be the power spectral density of the
additional noise as defined by Equation (178A–X).

                                     2                                             (178A–X)   𝑆𝑎𝑛𝜃= 𝑔𝑎𝑛𝑆𝑟𝑛𝜃𝐻𝑟𝑥𝑓𝑓𝑒𝜃

where 𝑔𝑎𝑛is a scale factor for the added noise with a value greater than or equal to 0.
Let 𝑝𝑎𝑛𝑦be the probability distribution function of noise and interference amplitude that includes the
added noise. It is computed as defined in 178A.1.10.2, using the same parameter values that were
used to compute 𝐶𝑂𝑀𝐷𝐹𝐸, but replacing 𝜎𝐺with 𝜎𝑎𝑛where 𝜎𝑎𝑛is defined by Equation (178A–Y).
                   𝜋
       2      2     𝜎𝑎𝑛 = 𝜎𝐺 + 𝑓𝑏න 𝑆𝑎𝑛𝜃𝑑𝜃                                                 (178A–Y)
                 −𝜋
The corresponding  cumulative  distribution  function 𝑃𝑎𝑛𝑦    is  defined by Equation (178A–35)
substituting 𝑝𝑎𝑛𝑦for 𝑝𝑦.

IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                         12

## Page 13

Proposed changes, 3 of 5

178A.1.11.1 Additional receiver noise [continued]
The value of 𝑔𝑎𝑛that is used to calculate COM for the MLSD reference receiver is the value that
makes the quantity 20log10 𝑃𝑎𝑛−1 𝐷𝐸𝑅0                               Τ 𝑃−1 𝐷𝐸𝑅0  equal to the specified value of Δ𝐶𝑂𝑀𝑎𝑛.





NOTE—The intent is for ∆𝐶𝑂𝑀𝑎𝑛to equal the minimum COM limit (e.g., 3 dB) but it is also possible to specify a
smaller value.

IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                         13

## Page 14

Proposed changes, 4 of 5

Change the beginning of 178A.1.11.2 (formerly 178A.1.11.1) as follows.
178A.1.11.12 Sequence noise distribution function
The probability distribution function of the noise corresponding to a sequence of length 𝑗is denoted
𝑝𝑗𝑦.  The   value   ofGiven  𝑝𝑎𝑛𝑦   defined    in   178A.1.11.1,  𝑝𝑗𝑦    is    initialized   to
conv 𝑝𝑎𝑛𝑦, 𝑝𝑎𝑛 𝑦𝑏1𝑙𝑖𝑚1Τ       Τ 𝑏1𝑙𝑖𝑚1    , where conv[𝑢, 𝑣] denotes the convolution of 𝑢and 𝑣.
The value isIt is then iteratively updated by repeating the assignment defined by Equation (178A–39)
𝑗−1 times.
                         1             𝑦
   𝑝𝑗𝑦= conv 𝑝𝑗𝑦,             𝑝𝑎𝑛                                         (178A–39)
                     1 −𝑏1𝑙𝑖𝑚1      1 −𝑏1𝑙𝑖𝑚1





NOTE—The proposed changes include corrections to the notation used to represent the first feedback coefficient
(which is also used as the channel model by the MLSD reference receiver).

IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                         14

## Page 15

Proposed changes, 5 of 5

Change the beginning of 178A.1.11.3 (formerly 178A.1.11.2) as follows.
178A.1.11.23 Inter-symbol interference and noise autocorrelation function
The power spectral density of the noise and residual inter-symbol interference at the output of the
feed-forward filter is defined by Equation (178A–40).

                                2                                               2                                  DFT ℎ𝐼𝑆𝐼𝑛   2 Τ𝑓𝑏                       (178A–40)   𝑆𝑛𝑖𝜃= 𝑆𝑛𝜃𝐻𝑟𝑥𝑓𝑓𝑒𝜃  + 𝑆𝑎𝑛𝜃+ 𝜎𝑋

where 𝑆𝑎𝑛𝜃is defined in 178A.1.11.1.





IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                         15

## Page 16

Summary and conclusions

• The calculated gain for an MLSD-based reference receiver is over-estimated because
    it does not account for the margin allocated for additional impairments
• This optimism can be removed by the inclusion of an additional noise term before the
 MLSD gain is calculated
• Detailed changes to the draft that address this issue have been provided





IEEE P802.3dj Task Force, September 2024 (r0)                                                                                                         16

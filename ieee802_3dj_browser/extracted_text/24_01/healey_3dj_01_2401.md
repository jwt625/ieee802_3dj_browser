# Reference receiver framework for 200G/lane electrical interfaces and PHYs

## Page 1

Reference receiver framework for
200G/lane electrical interfaces and PHYs


                Adam Healey, Raj Hegde
                       Broadcom Inc.
                  IEEE P802.3dj Task Force
                        January 2024 (r4)

## Page 2

Background

• Recent calculations of Channel Operating Margin (COM) have included a
  feed-forward equalizer (FFE) and 1-tap decision feedback equalizer (DFE)
  in the reference receiver
• However, this structure has not been formally adopted
• The method used to optimize the reference receiver equalizer coefficients
 and sampling time has been a topic of discussion
• It would be beneficial to formally select the reference receiver structure
  including the method of optimization
• This would provide a solid platform for the evaluation of COM parameters
 and the selection of parameter values for a baseline proposal
• This presentation proposes a method of optimization that shows benefits
  over currently employed techniques





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                             2

## Page 3

Proposal

• Formalize that the reference receiver is a feed-forward equalizer with a
  1-tap decision feedback equalizer
• Optimize equalizer coefficients using the minimum mean-squared error
 (MMSE) criterion
• This is a well-documented and well-analyzed method of optimization
• See Appendix A for the derivation of equations used in this contribution
• MMSE optimization uses knowledge of the noise at the receiver input
• This requires calculation of the noise autocorrelation function but this is
  readily done using intermediate results of the existing COM calculation
• Compute a figure of merit (FOM) based on MMSE optimization results
• Choose the sampling time that maximizes this figure of merit (FOM)





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                             3

## Page 4

Noise autocorrelation function

• The sources of noise considered in the calculation of COM are...
   • Receiver input-referred noise
   • Crosstalk
   • Transmitter output noise
   • Noise resulting from transmitter jitter
• A power spectral density can be defined for each source of noise
• Derive the noise autocorrelation function from the inverse Fourier
  transform of the sum of the noise power spectral densities





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                             4

## Page 5

Receiver noise power spectral density
                                                                                                           Sampler
                𝜎𝑋2 10− 𝑆𝑁𝑅𝑇𝑋10Τ                                                                       𝜂0                                                                                                𝑡𝑠+ 𝜑𝑖+ 𝑖𝑇𝑏

±1/3, ±1                                    Rise       Package                        Package           Noise filter
       TXFFE           𝐴𝑣                               Channel    Σ                                   RXFFE                                    time filter     + device                       + device         + equalizer


        ±1/3, ±1                        Rise       Package                                    Package        Rise               ±1/3, ±1
           TXFFE     𝐴𝑓𝑒                          FEXT            NEXT                                 𝐴𝑛𝑒                                    time filter     + device                                  + device      time filter


  Given the transfer function of the receiver noise filter 𝐻𝑟𝑓, the transfer function of the continuous-time
   equalizer 𝐻𝑐𝑡𝑓𝑓, and one-sided power spectral density 𝜂0 (converted to units V2/Hz) ...

           𝜂0                2
  ሚ𝑆𝑟𝑛𝑓=   𝐻𝑟𝑓𝐻𝑐𝑡𝑓𝑓      is the receiver power spectral density at sampler input
          2

            𝜃+ 2𝜋𝑚
  𝑆𝑟𝑛𝜃= ෍ ሚ𝑆𝑟𝑛        −𝜋< 𝜃≤𝜋       is the folded power spectral density corresponding to the
                   2𝜋𝑇𝑏        𝑚                              sampled noise at the RXFFE input where 𝑇𝑏= 1 Τ𝑓𝑏is the
                                                        unit interval



          IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                             5

## Page 6

Crosstalk power spectral density
                                                                                                           Sampler
                𝜎𝑋2 10− 𝑆𝑁𝑅𝑇𝑋10Τ                                                                       𝜂0                                                                                                𝑡𝑠+ 𝜑𝑖+ 𝑖𝑇𝑏

±1/3, ±1                                    Rise       Package                        Package           Noise filter
       TXFFE           𝐴𝑣                               Channel    Σ                                   RXFFE                                    time filter     + device                       + device         + equalizer


        ±1/3, ±1                        Rise       Package                                    Package        Rise               ±1/3, ±1
           TXFFE     𝐴𝑓𝑒                          FEXT            NEXT                                 𝐴𝑛𝑒                                    time filter     + device                                  + device      time filter


                                  𝐿2 −1                              2                                    where 𝐿is the number of signal levels and ...  Given the signal power                  =                        𝜎𝑋                                           2                          3 𝐿−1

    ... given the pulse response for 𝑘th crosstalk aggressor ℎ(𝑘) 𝑡
                                                                    Note that 𝑚is chosen to maximize
     (𝑘)     𝑚+ 𝑖𝑀                                                                                          (𝑘)    2
   ℎ𝑥𝑛 𝑖= ℎ(𝑘)          where 𝑀is the number of samples per unit interval    ෍ ℎ𝑥𝑛  𝑖
               𝑀𝑓𝑏
                                                                                                                                                                  𝑖

                             2
     (𝑘)        2       (𝑘)              is the power spectral density of the 𝑘th crosstalk aggressor at the RXFFE   𝑆𝑥𝑛 𝜃= 𝜎𝑋 ℱℎ𝑥𝑛  𝑖   ൗ 𝑓𝑏
                                   input where ℱ𝑥is the Fourier Transform of 𝑥



          IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                             6

## Page 7

Transmitter noise power spectral density
                                                                                                           Sampler
                𝜎𝑋2 10− 𝑆𝑁𝑅𝑇𝑋10Τ                                                                       𝜂0                                                                                                𝑡𝑠+ 𝜑𝑖+ 𝑖𝑇𝑏

±1/3, ±1                                    Rise       Package                        Package           Noise filter
       TXFFE           𝐴𝑣                               Channel    Σ                                   RXFFE                                    time filter     + device                       + device         + equalizer


        ±1/3, ±1                        Rise       Package                                    Package        Rise               ±1/3, ±1
           TXFFE     𝐴𝑓𝑒                          FEXT            NEXT                                 𝐴𝑛𝑒                                    time filter     + device                                  + device      time filter


  Given the transmitter signal-to-noise ratio 𝑆𝑁𝑅𝑇𝑋, the transfer function of the rise time filter 𝐻𝑡𝑓, and
                                                                          (0)
   the voltage transfer function of the victim signal path 𝐻21 𝑓, ...

                         (0)
  𝐻𝑡𝑛𝑓= 𝐻𝑡𝑓𝐻21 𝑓𝐻𝑟𝑓𝐻𝑐𝑡𝑓𝑓                                                      is the pulse response of the victim signal path excluding the
                               TXFFE response  ෨ℎ𝑡𝑛𝑡= ℱ−1 𝐴𝑣𝑇𝑏sinc 𝑓𝑇𝑏𝐻𝑡𝑛𝑓

  ℎ𝑡𝑛𝑖= ෨ℎ𝑡𝑛𝑡𝑠+ 𝑖𝑇𝑏

                𝑆𝑁𝑅𝑇𝑋10Τ              2         is the power spectral density of the transmitter noise at the  𝑆𝑡𝑛𝜃= 𝜎𝑋210−      ℱℎ𝑡𝑛𝑖   Τ𝑓𝑏
                               RXFFE input

          IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                             7

## Page 8

Power spectral density of noise due to jitter
                                                                                                           Sampler
                𝜎𝑋2 10− 𝑆𝑁𝑅𝑇𝑋10Τ                                                                       𝜂0                                                                                                𝑡𝑠+ 𝜑𝑖+ 𝑖𝑇𝑏

±1/3, ±1                                    Rise       Package                        Package           Noise filter
       TXFFE           𝐴𝑣                               Channel    Σ                                   RXFFE                                    time filter     + device                       + device         + equalizer


        ±1/3, ±1                        Rise       Package                                    Package        Rise               ±1/3, ±1
           TXFFE     𝐴𝑓𝑒                          FEXT            NEXT                                 𝐴𝑛𝑒                                    time filter     + device                                  + device      time filter


  Given the peak Dual-Dirac jitter 𝐴𝐷𝐷, the RMS random jitter 𝜎𝑅𝐽, and ℎ𝐽(𝑖) which is the slope of victim signal
   path pulse response around the sampled values ...


                                     2              2   2      2  𝑆𝑗𝑛𝜃= 𝜎𝑋 𝐴𝐷𝐷 + 𝜎𝑋 ℱℎ𝐽𝑖   ൗ 𝑓𝑏     is the power spectral density of the noise due to jitter as observed
                                               at the RXFFE input





          IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                             8

## Page 9

Noise autocorrelation function definition
                                                                                                           Sampler
                𝜎𝑋2 10− 𝑆𝑁𝑅𝑇𝑋10Τ                                                                       𝜂0                                                                                                𝑡𝑠+ 𝜑𝑖+ 𝑖𝑇𝑏

±1/3, ±1                                    Rise       Package                        Package           Noise filter
       TXFFE           𝐴𝑣                               Channel    Σ                                   RXFFE                                    time filter     + device                       + device         + equalizer


        ±1/3, ±1                        Rise       Package                                    Package        Rise               ±1/3, ±1
           TXFFE     𝐴𝑓𝑒                          FEXT            NEXT                                 𝐴𝑛𝑒                                    time filter     + device                                  + device      time filter



                    𝐾−1
                                  (𝑘)
  𝑆𝑛𝜃= 𝑆𝑟𝑛𝜃+ ෍ 𝑆𝑥𝑛 𝜃+ 𝑆𝑡𝑛𝜃+ 𝑆𝑗𝑛𝜃    is the power spectral density of the total (sampled) noise
                     𝑘=1                             at the RXFFE input

   𝑅𝑛𝑖= ℱ−1 𝑆𝑛𝜃   𝑓𝑏   is the noise autocorrelation at the RXFFE input


    𝑹𝑛𝑛is the noise autocorrelation matrix which is a diagonal-constant (Toeplitz) matrix whose first row and
    column are 𝑅𝑛𝑖for 𝑖= 0 to 𝑁𝑤−1 where 𝑁𝑤is the number of feed-forward filter taps




          IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                             9

## Page 10

Proposed coefficient optimization procedure

• Given the pulse response for the victim signal path ℎ(0) 𝑡and the sampling time 𝑡𝑠, ...
• Define 𝒉to be the vector [ℎ−𝑑ℎ, ..., ℎ0, ..., ℎ𝑁−𝑑ℎ−1] where ℎ𝑚is ℎ(0) 𝑡𝑠+ 𝑚𝑇
• Define the delay 𝑑to be 𝑑ℎ+ 𝑑𝑤where 𝑑𝑤is the feed-forward filter delay (equal to the number
  of pre-cursor taps)
• Define 𝑯to be a constant-diagonal (Toeplitz) matrix whose first column is 𝒉followed by 𝑁𝑤−1
  zeros whose first row is ℎ−𝑑ℎfollowed by 𝑁𝑤−1 zeros
• Define 𝒉0 to be row 𝑑+ 1 from 𝑯
• Define 𝑯𝑏to be rows 𝑑+ 2 to 𝑑+ 𝑁𝑏+ 1 from 𝑯(𝑁𝑏is the feedback filter length)
• Define 𝑹to be 𝑯𝑇𝑯+ 𝑹𝑛𝑛𝜎𝑋Τ  2 where 𝑹𝑛𝑛is the previously defined noise autocorrelation matrix,
    2 is the signal power, and a 𝑇exponent denotes the matrix transpose  𝜎𝑋
• Solve the following matrix equation (ignoring the resulting value of 𝜆)

                             −1
    𝒘     𝑹  −𝑯𝑏𝑇−𝒉0𝑇      𝒉0𝑇

     𝒃  =               𝑇         𝑇          −𝑯𝑏  𝑰𝑏   𝒛𝑏       𝒛𝑏
                                      where 𝑰𝑏is the 𝑁𝑏x 𝑁𝑏identity matrix and 𝒛𝑏is a
      𝜆       𝒉0   𝒛𝑏   0       1       row vector of 𝑁𝑏zeros


IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            10

## Page 11

Proposed coefficient optimization procedure, continued

• Apply specified minimum and maximum limits to 𝒃to yield 𝒃𝑙𝑖𝑚
•  If 𝒃𝑙𝑖𝑚is not equal to 𝒃, then solve the following matrix equation to update 𝒘
                     𝑇  −1    𝒘    𝑹−𝒉0     𝒉0𝑇+ 𝑯𝑏𝑇𝒃𝑙𝑖𝑚
       =
      𝜆      𝒉0  0          1         (again ignoring 𝜆)
• Apply specified minimum and maximum limits to 𝒘to yield 𝒘𝑙𝑖𝑚
•  If 𝒘𝑙𝑖𝑚is not equal to 𝒘, then ...
    • Normalize 𝒘𝑙𝑖𝑚by 𝒉0𝒘𝑙𝑖𝑚so that the amplitude of the equalized pulse is 1
    • Update 𝒃= 𝑯𝑏𝒘𝑙𝑖𝑚
    • Apply specified minimum and maximum limits to 𝒃to yield 𝒃𝑙𝑖𝑚
• Compute the mean-squared error
      𝜎𝑒2 = 𝜎𝑋2 𝒘𝑙𝑖𝑚𝑇𝑹𝒘𝑙𝑖𝑚+                             𝑇                      1 + 𝒃𝑙𝑖𝑚𝑇𝒃𝑙𝑖𝑚−2𝒘𝑙𝑖𝑚𝑇𝒉0𝑇−2𝒘𝑙𝑖𝑚 𝑯𝑏𝑇𝒃𝑙𝑖𝑚
• Compute the figure of merit (FOM)
                 𝑅𝐿𝑀 Τ 𝐿−1    where 𝑅𝐿𝑀is the specified level separation mismatch ratio   FOM = 20log10
                          𝜎𝑒        (note that the amplitude of the equalized pulse is 1)

IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            11

## Page 12

Proposed floating tap optimization procedure

• Given 𝑁𝑓𝑖𝑥fixed-position taps, 𝑑𝑤pre-cursor taps, 𝑁𝑔banks of floating taps, 𝑁𝑓taps per bank, and
  highest allowed floating tap position 𝑁𝑚𝑎𝑥
• Define 𝑯(𝑎𝑙𝑙) to be a constant-diagonal matrix whose first column is 𝒉followed by 𝑑𝑤+ 𝑁𝑚𝑎𝑥zeros
  and whose first row is ℎ−𝑑ℎfollowed by 𝑑𝑤+ 𝑁𝑚𝑎𝑥zeros                                                                                                   (𝑎𝑙𝑙)
                                                                                                                   𝑑𝑤+ 𝑁𝑚𝑎𝑥+ 1   𝑯(𝑎𝑙𝑙)   𝑑𝑤+ 𝑁𝑚𝑎𝑥+ 1  𝑹𝑛𝑛
               (𝑎𝑙𝑙)
• Define 𝑹𝑛𝑛  to be a diagonal-constant matrix whose first column and row are                                                                                                                                                                                                                                                                                     𝑑𝑤+
  𝑅𝑛𝑖for 𝑖= 0 to 𝑑𝑤+ 𝑁max                                                                                                                              𝑁+                                                                                                                                                                                                                                                                                                                                                                                                                                                                              𝑁𝑚𝑎𝑥+                                                                                                                                                                                                                                                  𝑑𝑤+            1• Define 𝒊to a vector of 𝑁𝑤tap indices consisting of indices 1 to 𝑁𝑓𝑖𝑥for fixed-                                                                                                                                                                                                                                                                                                                                  𝑁𝑚𝑎𝑥
  position taps and 𝑁𝑓× 𝑁𝑔additional indices for floating taps
• Define 𝑯to be the columns 𝒊from 𝑯(𝑎𝑙𝑙) and 𝑹𝑛𝑛to be columns 𝒊and rows 𝒊     Shaded areas are the sub-matrices
            (𝑎𝑙𝑙)
                                                                                                                      defined by 𝒊(yielding 𝑯and 𝑹𝑛𝑛)  from 𝑹𝑛𝑛
• Solve for the equalizer coefficients and calculate the FOM using the previously defined algorithm
• Floating tap indices in 𝒊are chosen to maximize the FOM
• Floating tap indices within a bank must be contiguous and must not overlap with the indices of other
  floating tap banks or fixed-position taps
• Any search method that yields the correct answer (maximum FOM) should be allowed



IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            12

## Page 13

Proposed sampling time optimization procedure

• Find the value of 𝑡𝑠that maximizes the FOM
• Any search method that yields the correct answer (maximum FOM) should
 be allowed
• Constraints on the search range and allowances for 𝑡𝑠granularity can be
  considered





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            13

## Page 14

Additional considerations

• Given the FOM-optimized sampling phase and equalizer coefficients, it is
  straightforward apply the feed-forward equalizer transfer function to the
  time-domain responses and calculate the probability density functions for
  the noise and interference at the equalizer output
• If needed, these steps can be defined in detail in a future contribution





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            14

## Page 15

Residual inter-symbol interference (ISI)

• An example of the power spectral density for each
  impairment at the equalizer output is shown
• The power spectral density of residual ISI, 𝑆𝑖𝑠𝑖𝜃,
   is included
•  It may be computed using the following equations
•  It may be useful for the calculation of performance
  improvements from maximum likelihood sequence
  estimation

         𝒉𝑖𝒘−1         𝑖= 𝑑+ 1

ℎ𝑖𝑠𝑖(𝑖) =    𝒉𝑖𝒘−𝑏𝑖−𝑑−1   1 ≤𝑖−𝑑−1 ≤𝑁𝑏

          𝒉𝑖𝒘                otherwise

         where 𝒉𝑖is row 𝑖from 𝑯

            2            2 Τ𝑆𝑖𝑠𝑖𝜃= 𝜎𝑋 ℱℎ𝑖𝑠𝑖𝑖     𝑓𝑏



IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            15

## Page 16

Impact of the proposed optimization method

• Channel Operating Margin (COM) is computed using MMSE optimization
• Results are compared to COM computed using the algorithm described in
  mellitz_3dj_elec_01_230831 (hereafter referred to as the force algorithm)
• The same configuration is used to generate both sets of results for apples-
  to-apples comparisons





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            16

## Page 17

Test case definition                                                                   Package class A

KR channel source files                    Number of cases                     Parameter                       Setting               Units  Information
                                                                                     package_tl_gamma0_a1_a2                    [ 5e-4 8.9e-4 2e-4 ]
shanbhag_3dj_02_2305                        4
                                                                                                       package_tl_tau                     0.006141            ns/mm
weaver_3dj_02_2305                          36
                                                                                            package_Z_c                             [ 87.5 87.5 ; 92.5 92.5 ]      Ohm
weaver_3dj_elec_01_230622                    4                                                                                              z_p select                         1
mellitz_3dj_02_elec_230504                     27                                       z_p (TX)                                           [ 34 ; 1.8 ]         mm     [test cases]
mellitz_3dj_03_elec_230504                     25                                     z_p (NEXT)                                         [ 34 ; 1.8 ]         mm     [test cases]
                                                                                             z_p (FEXT)                                         [ 34 ; 1.8 ]         mm     [test cases]
akinwale_3dj_01_2310                         7
                                                                                              z_p (RX)                                           [ 32 ; 1.8 ]         mm     [test cases]
Total                                       103
                                                                                     C_p                           [0.4e-4 0.4e-4]            nF      [TX RX]

                                                                   Package class B
CR channel source files                    Number of cases
                                                                                        Parameter                       Setting               Units  Information
shanbhag_3dj_01_2305                        6
                                                                                     package_tl_gamma0_a1_a2                    [ 5e-4 6.5e-4 3e-4 ]
kocsis_3dj_02_2305                           5                                                                                                       package_tl_tau                     0.006141            ns/mm
lim_3dj_03_230629                            1                                     package_Z_c                   [ 92 92 ; 70 70 ; 80 80 ; 100 100 ]   Ohm
lim_3dj_04_230629                            1                                       z_p select                         1
                                                                                              z_p (TX)                                     [ 46 ; 1 ; 1 ; 0.05 ]       mm     [test cases]
lim_3dj_07_2309                              1
                                                                                             z_p (NEXT)                                   [ 46 ; 1 ; 1 ; 0.05 ]       mm     [test cases]
akinwale_3dj_02_2311                         4
                                                                                             z_p (FEXT)                                   [ 46 ; 1 ; 1 ; 0.05 ]       mm     [test cases]
weaver_3dj_02_2311                          12                                                                                              z_p (RX)                                     [ 44 ; 1 ; 1 ; 0.05 ]       mm     [test cases]
Total                                       30                                    C_p                           [0.4e-4 0.4e-4]            nF      [TX RX]

                       133 channels x 2 package classes = 266 test cases

      IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            17

## Page 18

COM configuration used for testing (not a baseline proposal)

  Parameter                        Setting                      Units    Information                Parameter                     Setting               Units        Information
      f_b                           106.25                 GBd                           DER_0                       2e-4
    f_min                            0.05                  GHz                                    T_r                        0.004                ns
    Delta_f                            0.01                  GHz                        FORCE_TR                    1                      logical
    C_d                [ 0.4e-4 0.9e-4 1.1e-4 ; 0.4e-4 0.9e-4 1.1e-4 ]     nF       [TX ; RX]                PMD_type                C2C
     L_s                          [ 0.13 0.15 0.14 ; 0.13 0.15 0.14 ]         nH      [TX ; RX]                TDR                       0                      logical
    C_b                                         [ 0.3e-4 0.3e-4 ]                 nF       [TX RX]                 ERL                       0                      logical
    R_0                          50                 Ohm                      EW                       0                      logical
    R_d                                               [ 50 50 ]               Ohm      [TX RX]                MLSE                      0 No MLSE    logical
    A_v                            0.413                   V                                    ts_anchor                     1                       1 for pulse peak
    A_fe                           0.413                   V                              sample_adjustment                           [ -16 16 ]
                                                                                         Sample time search
    A_ne                             0.45                   V                                   Local Search                   2
     L                            4                                                         sigma_RJ                      0.01                  UI
   M                           32                                                A_DD                        0.02                  UI
       f_r                              0.58                              *fb                                    eta_0                       6e-09             V^2/GHz
      c(0)                           1                                   min                 SNR_TX                     33               dB
      c(-1)                          0                                    [min:step:max]              R_LM                        0.95
      c(-2)                          0                                    [min:step:max]
          No TX FFE
      c(-3)                          0                                    [min:step:max]             Parameter                 Setting                    Information
      c(-4)                          0                                    [min:step:max]             ffe_pre_tap_len                5
      c(1)                           0                                    [min:step:max]             ffe_post_tap_len               10
    N_b                           1                                                          ffe_tap_step_size               0
              1-tap DFE                                                                                   16-tap FFE with constraints and  b_max(1)                           0.85                                                   ffe_main_cursor_min              1
                                                                                              0 or 1 banks of 4 floating tapsb_max(2..N_b)                      0                                                    ffe_pre_tap1_max               1
   b_min(1)                         0                                                    ffe_post_tap1_max               1
b_min(2..N_b)                       0                                                      ffe_tapn_max                 1
   g_DC                          0                     dB     [min:step:max]                N_g                     0 or 1            Number of floating tap groups
      f_z                         1e100                 GHz                                   N_f                       4               Taps per group
         Low-frequency
     f_p1                         1e100                 GHz                           N_max                     60             Maximum floating tap index
          equalizer only     f_p2                         1e100                 GHz
  g_DC_HP                                         [ -5:0.5:0 ]                  dB     [min:step:max]
  f_HP_PZ                       1.328125                GHz            MLSE = maximum likelihood sequence estimation
IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            18

## Page 19

Comparison of results without floating taps

                                                         • KR test cases are indicated by blue dots
                                                         • CR test cases are indicated by gold dots
                                                         • MMSE optimization consistently yields better
                                                 results than the force algorithm





      Note that for 8 cases, the force algorithm did not find a
       solution and for 2 cases the solution it found was invalid





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            19

## Page 20

Results using MMSE optimization without floating taps

                                                         • KR test cases are indicated by blue dots
                                                         • CR test cases are indicated by gold dots
                        Cases of interest        • Improved optimization yields encouraging
                                   for further study          results despite a lower reference receiver
                                            complexity (𝑁𝑤= 16)
                                                         • Results do not include MLSE





                                                         • Package models used in this study may
                                             not be consistent with host loss assumed
                                                     for certain CR channels





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            20

## Page 21

Impact of floating taps

                                                         • KR test cases are indicated by blue dots
                                                         • CR test cases are indicated by gold dots
                                                         • Floating taps can improve COM via the
                                                mitigation of reflections





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            21

## Page 22

Results using MMSE optimization with floating taps

                                                         • KR test cases are indicated by blue dots
                                                         • CR test cases are indicated by gold dots
                        Cases of interest        • Results do not include MLSE
                                   for further study
                                                         • Improvements for the cases in the shaded
                                         area may be identified via further analysis





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            22

## Page 23

Summary and conclusions

• MMSE optimization is a textbook approach to the determination of FFE
 and DFE coefficients
• It provides better COM for a given reference receiver than optimization
  techniques currently in use
• It offers opportunities to reduce the complexity of the reference receiver
 and / or increase allowances for impairments
• Noise autocorrelation function used for MMSE optimization can then be
  leveraged to calculate expected performance improvement from MLSE
• Floating feed-forward taps can be included if necessary
• The optimal choice of sampling phase is the one that maximizes FOM
• Adoption of a reference receiver framework is an important step toward
  baseline proposals




IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            23

## Page 24

Appendix A
Derivation of minimum mean-squared error equalizer coefficients





IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            24

## Page 25

System model
                                                                                               𝑥𝑘−𝑑                    𝑔𝑘
                                    DFE                       Delay                 Target

                    Noise, 𝑛𝑘                                                                          Noise, 𝑛𝑘

𝑥𝑘                        𝑦𝑘                𝑓𝑘                              ො𝑥𝑘             𝑥𝑘                          𝑦𝑘                𝑓𝑘        𝑒𝑘
     Channel            FFE                  Slicer                    Channel            FFE

   FFE = Feed-forward equalizer                                                                           𝑒𝑘      Equivalent model when slicer outputs are correct i.e., ො𝑥𝑘= 𝑥𝑘−𝑑
   DFE = Decision-feedback equalizer



                   Channel output                           FFE output                          Target signal
      𝑁−𝑑ℎ−1                                           𝑁𝑤−1                                      𝑁𝑏
 𝑦𝑘= ෍ ℎ𝑚𝑥𝑘−𝑚+ 𝑛𝑘                     𝑓𝑘= ෍ 𝑤𝑖𝑦𝑘−𝑖            𝑔𝑘= 𝑥𝑘−𝑑+ ෍ 𝑏𝑗𝑥𝑘−𝑑−𝑗
      𝑚=−𝑑ℎ                                                      𝑖=0                                         𝑗=1
 ℎ𝑚is a coefficient of the channel pulse response       𝑤𝑖is a coefficient of the feed-      𝑑is 𝑑ℎ+ 𝑑𝑤where 𝑑𝑤is the FFE
 (response has length 𝑁)                              forward equalizer (𝑁𝑤taps)        delay

 𝑥𝑘is the transmitted (PAM-4) symbol at time 𝑘                                             𝑏𝒋is a coefficient of the feedback
                                                                                            equalizer (𝑁𝑏taps)
 𝑛𝑘is the noise value at time 𝑘





         IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            25

## Page 26

System model, matrix form                                                                                 𝒙𝑘−𝑑                    𝑔𝑘
                                                                Delay                 Target

                                                                                           Noise, 𝒏𝑘

                                                                 𝒙𝑘                        𝒚𝑘                𝑓𝑘      𝑒𝑘= 𝑓𝑘−𝑔𝑘
                                                            Channel            FFE

Note: Vectors and matrices are denoted by bold face type

                   Channel output                           FFE output                          Target signal

 𝒚𝑘= 𝒙𝑘𝑯+ 𝒏𝑘                            𝑓𝑘= 𝒚𝑘𝒘                 𝑔𝑘= 𝒙𝑘−𝑑𝒑
 𝒙𝑘is a row vector of the 𝑁+ 𝑁𝑤−1 most recently     𝒚𝑘is a row vector of the 𝑁𝑤most   𝒙𝑘−𝑑is a row vector of delayed
 transmitted symbols 𝑥𝑘to 𝑥𝑘−𝑁−𝑁𝑤+2                   recent FFE inputs 𝑦𝑘to 𝑦𝑘−𝑁𝑤+1    symbols 𝑥𝑘−𝑑to 𝑥𝑘−𝑑−𝑁𝑏
 𝒉is the vector [ℎ−𝑑ℎ, ..., ℎ0, ..., ℎ𝑁−𝑑ℎ−1]             𝒘is a column vector of the FFE    𝒑𝑇is [1 𝒃𝑇] where a 𝑇exponent
 𝑯is a diagonal-constant (Toeplitz) matrix                                                             coefficients 𝑤0 to 𝑤𝑁𝑤−1           denotes the matrix transpose
 — first column is 𝒉followed by 𝑁𝑤−1 zeros                                        𝒃is a column vector of feedback
 — first row is ℎ−𝑑ℎfollowed by 𝑁𝑤−1 zeros                                                    coefficients 𝑏1 to 𝑏𝑁𝑏
 𝒏𝑘is a row vector of the 𝑁𝑤most recent noise values
 𝑛𝑘to 𝑛𝑘−𝑁𝑤+1

     𝑁𝑤        𝑁+ 𝑁𝑤−1      𝑁𝑤                𝑁𝑤                                   1         𝑁𝑤    1                                        1      𝑁𝑏+ 1   1
 1              1                      0            1                                       1        1                                                 1        1
                                              𝑁+                                                                    𝑁𝑤                                                                                  𝑁𝑏+     =            +                 =                     =        1
                                                                                𝑁𝑤−1
                                   0

         IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            26

## Page 27

Definition of mean-squared error

𝐸𝑒𝑘2 = 𝐸 𝑓𝑘−𝑔𝑘2 = 𝐸𝑓𝑘2 + 𝐸𝑔𝑘2 −2𝐸𝑓𝑘𝑔𝑘  where 𝐸[𝑥] is the expected value of random variable 𝑥

𝐸𝑒𝑘2 = 𝒘𝑇𝑹𝑦𝑦𝒘+ 𝒑𝑇𝑹𝑥𝑥𝒑−2𝒘𝑇𝑹𝑦𝑥𝒑

where 𝑅𝑦𝑦= 𝐸𝒚𝑘𝑇𝒚𝑘= 𝐸 𝑯𝑇𝒙𝑘𝑇+ 𝒏𝑘𝑇 𝒙𝑘𝑯+ 𝒏𝑘 = 𝜎𝑋2𝑯𝑇𝑯+ 𝑹𝑛𝑛  where 𝑹𝑛𝑛= 𝐸𝒏𝑘𝑇𝒏𝑘

      𝑅𝑥𝑥= 𝐸𝒙𝑘−𝑑𝑇  𝒙𝑘−𝑑= 𝜎𝑋2𝑰𝑝  where 𝑰𝑝is the 𝑁𝑝-by-𝑁𝑝identity matrix

      𝑅𝑦𝑥= 𝐸𝒚𝑘𝑇𝒙𝑘−𝑑= 𝐸 𝑯𝑇𝒙𝑘𝑇+ 𝒏𝑘𝑇𝒙𝑘−𝑑= 𝜎𝑋2𝑯𝑝𝑇  where 𝑯𝑝is rows 𝑑+ 1 to 𝑑+ 𝑁𝑏+ 1 from 𝑯

Let 𝑹= 𝑹𝑦𝑦𝜎𝑋Τ  2 = 𝑯𝑇𝑯+ 𝑹𝑛𝑛𝜎𝑋Τ  2

𝐸𝑒𝑘2 = 𝜎𝑋2 𝒘𝑇𝑹𝒘+ 𝒑𝑇𝒑−2𝒘𝑇𝑯𝑝𝑇𝒑


Recall that 𝒑𝑇= [1 𝒃𝑇]. Let where 𝒉0 be row 𝑑+ 1 from 𝑯and 𝑯𝑏be rows 𝑑+ 2 to 𝑑+ 𝑁𝑏+ 1 from 𝑯

𝐸𝑒𝑘2 = 𝜎𝑋2 𝒘𝑇𝑹𝒘+ 1 + 𝒃𝑇𝒃−2𝒘𝑇𝒉0𝑇−2𝒘𝑇𝑯𝑏𝑇𝒃




       IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            27

## Page 28

Minimum mean-squared error (MMSE) optimization

Find 𝒘and 𝒃that minimize mean-squared error subject to an equality constraint on 𝒘𝑇𝒉0𝑇(amplitude of the equalized pulse).

Use the method of Lagrange multipliers. Begin with the Lagrange function.

ℒ𝒘, 𝒃, 𝜆= 𝑢𝒘, 𝒃+ 𝜆𝑣𝒘  where 𝜆is the Lagrange multiplier.

where 𝑢𝒘, 𝒃= 𝐸𝑒𝑘2   Minimize the mean-squared error ...

   𝑣𝒘= −2𝜎𝑋2 𝒘𝑇𝒉0𝑇−1    ... subject to 𝑣𝒘= 0 (𝒘𝑇𝒉0𝑇= 1)

ℒ𝒘, 𝒃, 𝜆= 𝜎𝑋2 𝒘𝑇𝑹𝒘+ 1 + 𝒃𝑇𝒃−2𝒘𝑇𝒉0𝑇−2𝒘𝑇𝑯𝑏𝑇𝒃−2𝜆𝒘𝑇𝒉0𝑇+ 2𝜆

Take the partial derivatives of the Lagrange function with respect to 𝒘, 𝒃, and 𝜆and set them to 0.

ℒ𝒘, 𝒃, 𝜆                                               This is a system of 𝑁𝑤+ 𝑁𝑏+ 1 equations with 𝑁𝑤+ 𝑁𝑏+ 1 unknowns.                2      = 2𝜎𝑋 𝑹𝒘−𝒉0𝑇−𝑯𝑏𝑇𝒃−𝜆𝒉0𝑇= 0  𝑑𝒘
                                  𝑹  −𝑯𝑏𝑇−𝒉0𝑇  𝒘      𝒉0𝑇ℒ𝒘, 𝒃, 𝜆
      = 2𝜎𝑋2 𝒃−𝑯𝑏𝒘= 0                                                                  𝑇                𝑇   where 𝑰𝑏is the 𝑁𝑏x 𝑁𝑏identity matrix  𝑑𝒃                                   −𝑯𝑏   𝑰𝑏    𝒛𝑏    𝒃  =   𝒛𝑏                                                                       and 𝒛𝑏is a row vector of 𝑁𝑏zeros
ℒ𝒘, 𝒃, 𝜆                2                               𝒉0    𝒛𝑏    0     𝜆       1      = 2𝜎𝑋 −𝒉0𝒘+ 1 = 0
   𝑑𝜆


       IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            28

## Page 29

MMSE optimization, continued

Solve the system of equations. This is readily done by computer and the derivation is not continued beyond this point.

                           −1
 𝒘      𝑹  −𝑯𝑏𝑇−𝒉0𝑇      𝒉0𝑇

 𝒃  =  −𝑯𝑏   𝑰𝑏    𝒛𝑏𝑇       𝒛𝑏𝑇

  𝜆       𝒉0    𝒛𝑏    0       1

It can shown that the solution for the Lagrange multiplier 𝜆is the mean-squared error normalized to 𝜎𝑋2. However, this
result is not used since it may not be the correct value when limits are later imposed on 𝒃and 𝒘.





       IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            29

## Page 30

MMSE optimization with fixed feedback coefficients

Given 𝒃, find 𝒘that minimizes mean-squared error subject to the constraint 𝒘𝑇𝒉0𝑇= 1.

Recall that 𝒑𝑇= [1 𝒃𝑇]. Use the method of Lagrange multipliers as before.

ℒ𝒘, 𝒃, 𝜆= 𝑢𝒘, 𝒃+ 𝜆𝑣𝒘

where 𝑢𝒘, 𝒃= 𝐸𝑒𝑘2

   𝑣𝒘= −2𝜎𝑋2 𝒘𝑇𝒉0𝑇−1

ℒ𝒘, 𝒃, 𝜆= 𝜎𝑋2 𝒘𝑇𝑹𝒘+ 𝒑𝑇𝒑−2𝒘𝑇𝑯𝑝𝑇𝒑−2𝜆𝒘𝑇𝒉0𝑇+ 2𝜆

Take the partial derivatives of the Lagrange function with respect to 𝒘and 𝜆and set them to 0.

ℒ𝒘, 𝜆                                             Solve the system of 𝑁𝑤+ 1 equations with 𝑁𝑤+ 1 unknowns.             2     = 2𝜎𝑋 𝑹𝒘−𝑯𝑝𝑇𝒑−𝜆𝒉0𝑇= 0
 𝑑𝒘
                                                                                                   −1
                                 𝑹  −𝒉0𝑇   𝒘       𝑯𝑝𝑇𝒑      𝒘     𝑹  −𝒉0𝑇     𝑯𝑝𝑇𝒑
ℒ𝒘, 𝜆                                      =             =
     = 2𝜎𝑋2 −𝒉0𝒘+ 1 = 0  𝑑𝜆                                        𝒉0   0     𝜆       1           𝜆       𝒉0   0       1





       IEEE P802.3dj Task Force, January 2024 (r4)                                                                                                            30

# Difference SNDR

## Page 1

Difference SNDR
     (comment #206)

      Adam Healey
      Broadcom Inc.
 IEEE P802.3dj Task Force
    November 2024 (r0)

## Page 2

Signal-to-noise-and-distortion ratio (SNDR) requirements

• 179.9.4.6 includes the following requirement
  “The transmitter SNDR shall meet the requirement when the transmitter equalization is
  set to each of the initial conditions defined in Table 179–8.”
• This requirement included in other clauses and annexes by reference
• The reference transmitter used to compute Channel Operating Margin
 (COM) only meets the SNDR requirement for preset 1
• Transmitter implementations do not need to meet requirements that the
  reference transmitter does not meet
• The requirement could be restated to only apply to Preset 1
• Alternatively, the measured SNDR could be compared to the calculated
 SNDR of the reference transmitter for a given preset
• This contribution describes this alternative approach in more detail



IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           2

## Page 3

Calculation of SNDR for the reference transmitter
                        (𝑟𝑒𝑓)             Voltage transfer function includes the device and package model for
𝐻𝑛𝑜𝑓𝑓𝑒𝑓= 𝐻𝑡𝑓𝐻21  𝑓𝐻𝑏𝑡𝑓    the specified class with a test fixture model. A host model also needs
                                        to be included for Clause 179 and Annex 176D. Note that the notation
                               used here is fully defined in Annex 178A.

ℎ𝑛𝑜𝑓𝑓𝑒𝑡= IDFT 𝐴𝑣𝑇𝑏sinc 𝑓𝑇𝑏𝐻𝑛𝑜𝑓𝑓𝑒𝑓     Corresponding time-domain response (no TXFFE)


ℎ𝑡𝑥𝑓𝑓𝑒𝑡= ෍ 𝑐𝑛ℎ𝑛𝑜𝑓𝑓𝑒𝑡−𝑇𝑏    Include TXFFE
            𝑛



                                                                           (𝑟𝑒𝑓)
                     2    𝑆𝑁𝑅𝑇𝑋10Τ                              𝐻21   𝑓                𝜎𝑋 10−
                       𝐻𝑡𝑓                                 𝐻𝑏𝑡𝑓
 ±1/3, ±1                                    Rise       Package           Test fixture              4th order      SNDR       TXFFE           𝐴𝑣                                    time filter     + device          s-parameters          Bessel         calculation


      COM reference transmitter for specified class                                             Instrument model

  IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           3

## Page 4

Calculation of SNDR for the reference transmitter, continued

ℎ𝑡𝑥𝑓𝑓𝑒𝑡𝑚𝑎𝑥= max ℎ𝑡𝑥𝑓𝑓𝑒𝑡    Time at which the pulse peak (with TXFFE) occurs

                                   ℎ𝑡𝑛𝑛= ℎ𝑛𝑜𝑓𝑓𝑒𝑡𝑚𝑎𝑥+ 𝑛𝑇𝑏
      𝑁𝑝−𝐷𝑝−1
  2             2𝜎𝑡𝑠 = ෍   ℎ𝑡𝑥𝑓𝑓𝑒 𝑡𝑚𝑎𝑥+ 𝑛𝑇𝑏   Signal (pulse) power                                    𝑆𝑡𝑛𝜃= 𝜎𝑋210−𝑆𝑁𝑅𝑇𝑋10Τ  DFT ℎ𝑡𝑛𝑛   2 Τ𝑓𝑏
       𝑛=−𝐷𝑝
                                                                 𝜋
                                                              𝜎𝑡𝑛2 = 𝑓𝑏න 𝑆𝑡𝑛𝜃𝑑𝑓  Noise power
                                                              −𝜋

𝑆𝑁𝐷𝑅(𝑟𝑒𝑓) = 10log10 𝜎𝑡𝑠2 Τ𝜎𝑡𝑛2  SNDR for reference transmitter


                  𝜎𝑋2 10− 𝑆𝑁𝑅𝑇𝑋10Τ

   ±1/3, ±1                                      Rise       Package           Test fixture              4th order      SNDR         TXFFE           𝐴𝑣                                      time filter     + device          s-parameters          Bessel         calculation


       COM reference transmitter for specified class                                             Instrument model

    IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           4

## Page 5

Reference transmitter does not meet SNDR requirements



     Coefficient initial conditions (nominal values)                                Example calculation results
Preset    c(−3)     c(−2)     c(−1)      c(0)      c(1)                             Preset       SNDR(ref), dB   Min. limit, dB
  1       0                        1       0                              1              33.5
  2       0       0       0        0.5       0                              2              27.5
  3       0       0     −0.075    0.75      0                              3              30.7            33.5
  4       0       0.05     −0.2     0.75      0                              4              30.2
  5     −0.025    0.075    −0.25     0.65      0                              5              28.7


      preset1-5  (nominal values)                                                                                                          SNDR(ref)

                 𝜎𝑋2 10− 𝑆𝑁𝑅𝑇𝑋10Τ    SNRTX = 33.5 dB

 ±1/3, ±1                                     Rise       Package           Test fixture              4th order      SNDR        TXFFE           𝐴𝑣                                     time filter     + device          s-parameters          Bessel         calculation

                                                      Class A, 33 mm        5.2 dB at 53.1 GHz         60 GHz
                                                                            (C0 + 100 mm host trace)
      COM reference transmitter for specified class                                             Instrument model

  IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           5

## Page 6

“Difference SNDR” or dSNDR



                                                         TP0             TP0v
                                                                        SNDR                 Transmitter under test                            Test fixture       Instrument                                                                                         measurement



     preset1-5                                                                                                                  SNDR(meas)

       TXFFE                                           Measurement of                                                                                                 dSNDR
       configuration                                                      test fixture or replica


     preset1-5  (nominal values)                                                                                                          SNDR(ref)

                𝜎𝑋2 10− 𝑆𝑁𝑅𝑇𝑋10Τ

±1/3, ±1                                    Rise       Package           Test fixture              4th order      SNDR       TXFFE           𝐴𝑣                                    time filter     + device          s-parameters          Bessel         calculation


     COM reference transmitter for specified class                                             Instrument model

 IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           6

## Page 7

Difference SNDR test procedure

1. Measure the s-parameters of the test fixture [a]
For a given preset i...
2. Compute the reference SNDR using the procedure in slides 3 and 4
   and the nominal coefficients for preset i [b]
3. Configure the transmitter under test to use preset i
4. Measure the SNDR of the transmitter under test using the procedure
   179.9.4.6
5. Compute the difference between the measured and reference SNDR
    (call it dSNDR)
6. Repeat steps 2 through 6 for all presets


[a] For host or module testing, the test fixture is a mated pair of host and module compliance boards
[b] For host testing, the reference transmitter includes the host channel model for the corresponding host class

IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           7

## Page 8

Summary and proposal

• Align transmitter requirements to reference transmitter behavior by...
• ...changing SNDR requirements to apply only to preset 1 or...
• ...replacing SNDR requirements with “difference SNDR” requirements
• Latter option aligns with specification method for steady-state voltage,
  linear fit pulse peak ratio, and effective return loss
• Propose that the minimum limit for difference SNDR be 0 dB





IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           8

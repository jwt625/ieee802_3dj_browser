# Noise calibration for interference tolerance tests

## Page 1

Noise calibration for
interference tolerance tests

         (comments #207 and #209)


            Adam Healey
             Broadcom Inc.
         IEEE P802.3dj Task Force
           November 2024 (r0)

## Page 2

Problem statement

• Interference tolerance tests defined in 178.9.3.3 and 179.9.5.3.3 include
  noise calibration procedures based on Channel Operating Margin (COM)
• The noise calibration procedures were developed for Annex 93A COM
• Clauses 178 and 179 use the COM calculation defined in Annex 178A
• These noise calibration procedures need to be updated accordingly





IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           2

## Page 3

Clause 178 noise calibration




                                                           TP5
                                             TP5v
   Test                Inter-symbol                                                    Receiver under test
                                                         Test fixture
transmitter          interference channel

                            Noise    TPn
                            source





                                                COM reference receiver for specified class
                                                      TP5 replica
                                             TP5v
   Test                Inter-symbol                     Test fixture       Package        Receiver noise filter +
transmitter          interference channel                     replica         + device      continuous-time equalizer

                            Noise    TPn
                            source
                              Set the noise amplitude to achieve a target COM value



 IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           3

## Page 4

Clause 179 noise calibration



Test transmitter

 Pattern                Test                                                  Host receiver under test
                               Cable assembly
generator                fixture*


  Noise
 source





                                              COM reference receiver for specified host classTest transmitter
                                                     TP4
 Pattern                Test                             Test         Host       Package        Receiver noise filter +
                               Cable assembly
generator                fixture*                               fixture       channel      + device      continuous-time equalizer


  Noise
 source
         Set the noise amplitude to achieve a target COM value               * May include frequency-dependent attenuator



    IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           4

## Page 5

Treatment of noise in Annex 178A COM

• Noise power spectral density (and, equivalently, its autocorrelation function) is
  considered during equalizer optimization

                 𝐾−1
                               (𝑘)
 𝑆𝑛𝜃= 𝑆𝑟𝑛𝜃+ ෍ 𝑆𝑥𝑛 𝜃+ 𝑆𝑡𝑛𝜃+ 𝑆𝑗𝑛𝜃   Combined noise power spectral density
                   𝑘=1
                                                   Noise due to transmitter jitter
                                                   (based on jitter measured from test transmitter)
                                                         Transmitter output noise
                                                   (based on SNDR measured from test transmitter)
                                                        Crosstalk
                                                   (based on test channel)
                                                    Receiver input noise
                                                     (parameter of the reference receiver)

•  It is also included in the Gaussian noise term used for the calculation of COM
           𝜋
    2                        (𝑅𝐽)                                           2𝑑𝜃  𝜎𝐺 = 𝑓𝑏න 𝑆𝑡𝑛𝜃+ 𝑆𝑗𝑛 𝜃+ 𝑆𝑟𝑛𝜃  𝐻𝑟𝑥𝑓𝑓𝑒𝜃
          −𝜋

IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           5

## Page 6

Augment the noise power spectral density – Clause 178

                𝐾−1
                             (𝑘)
𝑆𝑛𝜃= 𝑆𝑟𝑛𝜃+ ෍ 𝑆𝑥𝑛 𝜃+ 𝑆𝑡𝑛𝜃+ 𝑆𝑗𝑛𝜃+ 𝑆𝑖𝑛𝜃      Add new term for “interference noise”
                 𝑘=1
                           𝑁𝑠𝑓is the 2-sided noise power spectral density at the output of
                                        2   the noise source                       (𝑛)
 𝑁𝑖𝑛𝑓= 𝑁𝑠𝑓  𝐻21 𝑓𝐻𝑟𝑓𝐻𝑐𝑡𝑓𝑓         (𝑛)
                                     𝐻21 𝑓is the voltage transfer function for the noise path which is
                                        derived from measured s-parameters from TPn to TP5 replica 𝑆(𝑛)
                                                in cascade with the reference package and device models

             𝜃+ 2𝜋𝑚
 𝑆𝑖𝑛𝜃= ෍   𝑁𝑖𝑛            Sample the noise at 𝑇𝑏-spaced intervals
                     2𝜋𝑇𝑏
          𝑚integer
                                                COM reference receiver for specified class
                                                      TP5 replica
                                             TP5v
   Test                Inter-symbol                     Test fixture       Package        Receiver noise filter +
transmitter          interference channel                     replica         + device      continuous-time equalizer
                                                                          𝑆𝑛𝜃
                                                          𝐻𝑟𝑓𝐻𝑐𝑡𝑓𝑓
                            Noise    TPn
                            source
                                                  𝑆(𝑛)                                                                                    (𝑛)
                                                           𝐻21 𝑓                 𝑁𝑠𝑓

 IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           6

## Page 7

Augment the noise power spectral density – Clause 179

                  𝐾−1
                                (𝑘)                                            𝑆𝑡𝑛𝜃is based on the measured SNDR of the  𝑆𝑛𝜃= 𝑆𝑟𝑛𝜃+ ෍ 𝑆𝑥𝑛 𝜃+ 𝑆𝑡𝑛𝜃+ 𝑆𝑗𝑛𝜃+ 𝑆𝑖𝑛𝜃                                                                    test transmitter with the noise source “off”
                   𝑘=1
                              𝑁𝑠𝑓is the 2-sided noise power spectral density measured at
                                          2     the output of the test transmitter                         (𝑛)
  𝑁𝑖𝑛𝑓= 𝑁𝑠𝑓  𝐻21 𝑓𝐻𝑟𝑓𝐻𝑐𝑡𝑓𝑓            (𝑛)
                                         𝐻21 𝑓is the voltage transfer function for the noise path which,
                                                     in this case, is the same as the victim signal path

              𝜃+ 2𝜋𝑚
  𝑆𝑖𝑛𝜃= ෍   𝑁𝑖𝑛            Sample the noise at 𝑇𝑏-spaced intervals
                       2𝜋𝑇𝑏
             𝑚integer


                                              COM reference receiver for specified host classTest transmitter
                                                     TP4
 Pattern                Test                             Test         Host       Package        Receiver noise filter +
                               Cable assembly
generator                 fixture                                fixture       channel      + device      continuous-time equalizer
                                                                               𝑆𝑛𝜃
                                                               𝐻𝑟𝑓𝐻𝑐𝑡𝑓𝑓
  Noise
 source
                                      𝑆(𝑛)                                                                                     (𝑛)
                                                            𝐻21 𝑓    𝑁𝑠𝑓

    IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           7

## Page 8

Noise source power spectral density

• The noise power spectral density at the output of the noise source (or test transmitter)
  must meet certain requirements
• This permits the use of an assumed noise source power spectral density 𝑁𝑠𝑓for the
  calculation of COM
           Assumptions about 𝑵𝒔𝒇that may be used in the calculation of COM
                Clause 178                                Clause 179
 Power spectral density is uniform over the        High-pass filter applied to a power spectral
 interval [− 𝑓𝑏2,Τ  𝑓𝑏2]Τ                               density that is uniform over [− 𝑓𝑏2,Τ  𝑓𝑏2]Τ
                                                                                 2
                                                              𝜎𝑛𝑠2    𝑓𝑓ℎ𝑝Τ
   𝑁𝑠𝑓= 𝜎𝑛𝑠2 Τ𝑓𝑏    −𝑓𝑏2Τ ≤𝑓≤ 𝑓𝑏2Τ     𝑁𝑠𝑓=                   2  −𝑓𝑏2Τ ≤𝑓≤ 𝑓𝑏2Τ                                                          𝛽𝑓𝑏                                                      1 + 𝑓𝑓ℎ𝑝Τ

                                                                               𝑓𝑏                            𝛽= 1 −2𝑓ℎ𝑝 tan−1
                                                                   𝑓𝑏        2𝑓ℎ𝑝

•  It is also possible for the power spectral density to be measured and used in the COM
  calculation (for higher calibration accuracy)


IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           8

## Page 9

Proposed noise calibration procedure

1. Measure the s-parameters 𝑆(𝑛) of the path from the output of the noise source (or test
   transmitter) to the specified reference point
2. Choose  2 and compute the corresponding noise power spectral density      as           𝜎𝑛𝑠                                                        𝑁𝑠(𝑓)
   defined on slide 8 [a]
3. Compute COM as specified in Annex 178A with additional noise term 𝑆𝑖𝑛𝜃defined
  on slide 6 for Clause 178 or on slide 7 for Clause 179 and with the adjustment to the
   equation for  2 shown below              𝜎𝐺

                𝜋
         2                        (𝑅𝐽)                                                       2𝑑𝜃       𝜎𝐺 = 𝑓𝑏න 𝑆𝑡𝑛𝜃+ 𝑆𝑗𝑛 𝜃+ 𝑆𝑟𝑛𝜃+ 𝑆𝑖𝑛𝜃  𝐻𝑟𝑥𝑓𝑓𝑒𝜃
              −𝜋
4. Repeat steps 2 and 3 until a value for  2  is found that produces the target COM                                         𝜎𝑛𝑠
5. Configure the noise source (or test transmitter) so that the noise power measured at
    its output is  2  [b]               𝜎𝑛𝑠

[a] A measured noise power spectral density 𝑁𝑠(𝑚𝑒𝑎𝑠) 𝑓may also be used but it must be converted to a 2-sided density via the
                             Τ2 and the corresponding value of 𝜎𝑛𝑠 is the integral of 𝑁𝑠𝑓   expression 𝑁𝑠𝑓= 𝑁𝑠(𝑚𝑒𝑎𝑠) 𝑓                                        2
[b]  If an assumed noise power spectral density is used, the limits of integration for the measurement of 𝜎𝑛𝑠2 should be 0 to 𝑓𝑏2Τ

IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                           9

## Page 10

Summary and proposal

• This contribution proposes a noise calibration procedure for interference
  tolerance testing
• It is aligned with the Annex 178A definition of COM
• It enables use of measured noise power spectral densities for improved
  calibration accuracy





IEEE P802.3dj Task Force, November 2024 (r0)                                                                                                          10

# Benefits of a Coherent Solution Tailored for 800G-LR1

## Page 1

Benefits of a Coherent Solution
 Tailored for 800G-LR1



Or Vidal, Tony Chan Carusone (Alphawave Semi)
IEEE Standards Interim Meeting
May 2023

## Page 2

Supporters

• Cedric Lam, Google
• Xiang Zhou, Google
• Lenin Patra, Marvell
• Arash Farhoodfar, Marvell
• Tao Gui, Huawei
• Xiang Liu, Huawei





                                                                                                                               2

## Page 3

Introduction
 • There is uncertainty on whether to adopt a FEC and wavelength for 800G-
  LR1 consistent with 80km reach applications, or select a FEC and
  wavelength specifically tailored to short reaches.
      • Williams et al made the case that "A coherent implementation based on oFEC can
       support LR, ER and ZR enabling cost optimization for the lower volume applications
       through technology reuse and simplified testing" (slide 20).
      • Maniloff et al made the case for a distinct coherent solution for the 802.3dj 10 & 40 km
    SMF objectives based on a concatenated RS544/BCH(126,110) FEC which can support
     O-Band implementations
• The RS544/BCH(126,110) should allow 800LR1 to address latency sensitive
  applications, with significant FEC power reduction
• Adopting O-band can reduce power and latency further :
     • Low dispersion can translate to lower DSP power and latency
     • Enables dedicated low power DSP architecture



                                                                                                                               3

## Page 4

Baud rate sampling coherent architecture
 • Baud-rate coherent DSP and its benefits were discussed in:
      • X. Zhou, R. Urata, H. Liu, “Beyond 1 Tb/s Intra-Data Center Interconnect Technology: IM-
    DD or Coherent,” IEEE JLT, Jan 2020.
 • Baud rate coherent is suitable for short reach applications, like LR, due to
   limited support for CD and DGD
      • The CD/DGD limitations of baud rate sampling need to be further explored
 • This presentation helps to quantify how synchronous baud-rate sampling:
     • Reduces DSP power consumption
     • Can provide a low BER floor, compatible with low-latency and low-power
    FEC
     • Reduced DSP latency





                                                                                                                               4

## Page 5

Short-Reach Coherent DSP Alternatives

                                                                                                   Analog /        Oversampled     Baud-Rate
                                                                                                         Mixed-Signal            Digital             Digital
1. C-Band Coherent DSP
•  Modest oversampling, M/N
•  FFT based CD filter
•  Rate conversion after the
  CD filter

2. O-Band Coherent DSP
•  Greatly reduced CD filter
•  Reduced DSP latency using
   time domain EQ

3. O-Band Coherent
Synchronous
Baud-Rate-Sampling DSP
•  Significant further power
   savings
•  Further reduction in DSP
   latency
                                                                                                                                 5

## Page 6

Power Savings of Synchronous Baud-Rate Sampling

  DSP                            Analog Front-End
                                                                        • ADC is one of the two main power consumers in • Eliminate the need for                                                      coherent DSP, and it benefits from baud-rate  resampling logic                                                     sampling
     • Eliminates the associated                   • An ADC operating at the baud-rate instead of
                                           M/N higher than the baud rate reduces power      aliasing
                                                  by a factor of N/M
 • Operate the equalization logic                                                                        • Baud-rate sampling synchronized to the symbol
                                                           timing improves the samples’ peak-to-average  with a lower (baud-rate) clock
  frequency                                 power ratio (next slide)
                                                                        • Allows for reduction in ADC effective resolution
                                                  by ½ bit ⇒at least 33% power savings • Time-domain equalizer tap
                                                                        •  Total power of the ADC can be reduced by  count (hence, power) is
  proportional to reach                      approximately 50% (assuming M/N = 1.2)
                                                                        • Clock generation (PLL) can also operate at a
                                                        lower frequency

                                                                                                                               6

## Page 7

Cartoon Illustration of ENOB Advantage

Oversampled Constellation                     Synchronous Baud-Rate-Sampled Constellation





                                                     Lower peak-to-average
                                                         power ratio                  7

## Page 8

Comparison of Coherent Rx DSP Architectures



     Block          Feature              Synchronous       M/N x Oversampling
                                      Baud-Rate Sampling
    ADC        ADC sampling rate                                                      𝑓𝑏𝑎𝑢𝑑              𝑓𝑏𝑎𝑢𝑑⋅𝑀
                                                     𝑁
               ADC ENOB                    5.5                     6
     Timing loop      Timing phase            Analog clock        Digital Polyphase Re-sampler
                        correction              phase shifter
                     Timing error            Detector @1sps         Detector @1 or 2 sps
                       detection
     Data path     CD compensation         @1sps             @M/N sps
                          Pol. MIMO              @1sps             @1 sps
                    Phase recovery           @1sps             @1 sps




                                                                                                                               8

## Page 9

Simulation to Illustrate Re-sampler Aliasing


                                                                                    Linear interp.                                                                                                Baud-Rate
                                                                            High sampling rate
                                 M/N rate                            sampling                                                                               Phase-locked
                                              sampling
                                                                                     Digital        MMSE
                               ↓        ↓
           Analog signal generation                                    LPF              FFE


                    Tx filter          Rx filter  Ideal
                     0.67 ⋅𝑓𝑏𝑎𝑢𝑑         0.47 ⋅𝑓𝑏𝑎𝑢𝑑 PAM4                        8th-order            3rd-order               Re-sampler aliasing is the
Signaling                    Butterworth        Butterworth             only artifact in this simulation


Assumptions:
                                                           MMSE
• No noise                                                                        FFE
                                                   Synchronous• Ideal samplers (no quantization)
                                                 Baud-Rate Sampling
• Unlimited tap count

                                                                                                                                9

## Page 10

Aliasing Penalty of Low Over-Sampling Rate DSP

                                                                Non-negligible penalty
                                                               due to aliasing of the
                                                                                signal for oversampling
                                                                                     ratios up to M/N = 1.2
                                     No penalty for
                                                                    synchronous baud-rate
                                                                      sampling
                                                        Performance
                                                                  improvement
                                                                            noticeable over short
                                                                     reaches
                          Penalty due to
                                                        Performance                         re-sampler                                                                  improvement is
                             aliasing                                increased with higher
                                                               Tx BW




                                                                                                                             10

## Page 11

Experimental Demonstration of Baud-Rate Processing

   Intradyne DP-QAM16 (200G/Lambda and 400G/lambda)




                     XI                                                                                          XI
 Arbitrary    XQ    Integrated               Variable         Integrated    XQ                    Baud-Rate                                                                           Real-Time
Waveform      YI    Coherent                Optical        Coherent      YI                  DSP                                                                            Oscilloscope                        B2B                                                                                            EmulationGenerator                   Transmitter             Attenuator       Receiver              YQ                                                                          YQ



                    Integrated                                Integrated
                   Tunable                               Tunable
                    Laser                                  Laser
                 Assembly                           Assembly





                                                                                                                                         11

## Page 12

Experimental Demonstration of Low-BER Floor

• Low-BER floor in B2B
  experiment illustrates that a
  baud rate architecture can
  allow significant improvement
   in implementation loss
•  Allows for potential lower
  power and lower latency
  modes in short-reach
   applications





                                                                                                                              12

## Page 13

What Would A Dedicated Short-Reach Coherent Solution Look Like?

•  Low-latency, low-power FEC and framing
       •  Concatenated (Type 2) RS(544,514)+BCH(126,110) + pilot frame
• O-Band
       •  Reduced CD affords DSP power savings
       •  Maximizes potential for low-cost lasers
• Low-cost laser scheme
       •  Optionally with DSP feedback for accurate frequency control
• Synchronous baud-rate sampling DSP
       •  Oversampling ratio of 𝑀𝑁=Τ    1.2 would otherwise be required to prevent aliasing from significantly degrading performance
                •  Consistent with analysis in [R. Nagarajan, I. Lyubomirsky and O. Agazzi, "Low Power DSP-Based Transceivers for Data Center
                Optical Fiber Communications," IEEE JLT, Aug. 2021]
     Baud-rate sampling affords 17.5% reduction in sampling rate for the same baud rate with attendant savings in DSP and analog
       power consumption
• Low latency FEC with baud-rate sampling, affords 13% reduction in sampling rate compared with 1.2x
  oversampling and a segmented oFEC




                                                                                                                             13

## Page 14

Summary
• Adopting concatenated FEC and O-band for 800G-LR1 will open
  the door to potential reductions in power, cost, and latency
• Synchronous baud-rate sampling and processing can be a
  significant aspect of these savings
 Reduced complexity of the digital signal processing
 Relaxed specifications on the analog front-end
• Low bit error rates are demonstrable using synchronous baud-
  rate sampling





                                                                                                                             14

## Page 15

ADC Power vs. SNDR                                                  Time-Interleaved SAR ADCs above 10 GHz
(Backup)                                                         at ISSCC & VLSI Symposium 2013-2023
                                                                  1.00E+00
• In noise-limited designs, for                  9.00E-01
                                                                       8.00E-01  fixed bandwidth,
                                                                       7.00E-01
    ADC Power ∝SNR
                                                                       6.00E-01
⇒Power increases 4x per 6dB              [W] 5.00E-01
                                                                                                                                    VLSI                                                                                                                                           Power
                                                                       4.00E-01                                                   ISSCC• In spite of many challenges
  specific to high-speed                            3.00E-01        4x for 1 ENOB
                                                                   increase  designs, a survey of best-in-                 2.00E-01
  class ADCs in the range of
  interest on the right reveals                   1.00E-01
  this trend                                               0.00E+0025.0       30.0       35.0       40.0       45.0       50.0
                                                                           SNDR [dB]

                                                        B. Murmann, "ADC Performance Survey 1997-2023," [Online].
                                                             Available: https://github.com/bmurmann/ADC-survey

                                                                                                                             15

# The Case for Concatenated Codes

## Page 1

The Case for Concatenated Codes

                            Arash Farhood, Marvel
                          Henry Wong, AlphaWave
                        Vasu Parthasarathy, Broadcom





                                                                                                                                     1

## Page 2

Introduction
•Simulations of FR4 systems
    • ‘KP4 only’ RS(544,514) @ 106.25GBaud/sec
    • With Hamming (128,120) at higher Baud rate
•Three independent teams simulating their own systems
 with independent estimates of both optical/electrical
 components
  TX specification
   Optical Modulator
   Fiber specification
   PIN responsivity
   TIA noise
   Limited bandwidths of components including components of TOSA and ROSA
   Receiver architecture and parameterization

                                                                                                                                             2

## Page 3

Simulation1 parameters





                                                                                                       3

## Page 4

Simulation 1: RX OMA Vs BER sensitivity curve


           Raw BER vs Rx OMA, DSP mode=MLSD





 Inner Code FEC
  Limit: 4.85e-3





                                               BER: 5e-4


KP Limit: 2.2e-4


                   1.5dBo
                                                   SUMMARY:
                                                                                       • RX BER: 5e-4 can be achieved with RX models
                                                                   with RX sensitivity target with 11ps/nm CD
                                                                                       •  Concatenated FEC like Hamming (128,120) can
                                                                   enable this solution with better than one decade
                                                                          of BER margin
                                                                                       •  Net coding gain including loss to higher Baud
                                                                            rate = 1.5dBo
                                                                                                                                 4

## Page 5

*





*OMA = -6.6dBm                                                                                                                        5

## Page 6

Simulation 2: Concatenated code performance gain

                                                                                           • Two Baud rates simulated, both at -6dBm
       From bliss_3df_01a_220517
                                                         ROP = -6.6dBm Rx OMA

                                                                   Baud Rate      106.25 G     113.33 G
                                                                               simulated
                                                                    BER raw         8.14e-4      1.70e-3
                                                                    Code          KP4         + Hamming
                                                                                                  RS(544,514)  (128,120)
                                                                         Margin to        -0.7 dBo      +0.7 dBo
                                                                           FLR 1e-15        FAILS      WORKS                                                  BER’=1e-15
                                                                                           • KP4 (no Hamming) FAILS with 0.7dBo
                                                 Full Conv. Interleaver limit           negative margin @106.25GBaud/sec
                                                                                           • With Hamming (128,120) @113.33
                                                                    GBaud/sec has +0.7dBo margin

FR4 @-6dBm ROP
@113.33GBd/sec

              Bypass Conv Interleaver w/ net 2 way interleaved limit

                                                                                                                                            6
                                                                                                                                              6

## Page 7

Simulation 3: Waveform Generation Topology





                                                                                                                  ADC + Rx
                                                                                                                             DSP





                                                                                                                                 7

## Page 8

Simulation 3: Parameters


Parameter                              Suggested value      Value               Comments

Baud-rate for Concatenated FEC           112.5Gbaud

Baud-rate for Segmented FEC             106.25Gbaud                            KP Only

TX DSP Bandwidth                    50GHz

TX DSP Filter type                      BT4

TX DSP RJ                                125fs

RX DSP Bandwidth                    50GHz

RX DSP RJ                                110fs

RX DSP DJ                                400fs P2P                           No TX DJ. All DJ modeled in RX

RX DSP ADC Physical bits                7 bits

TIA Bandwidth                       48GHz

TIA NEP                              16pA/rHz

PD responsivity                           0.45 A/W

Optical modulator Bandwidth           50GHz

Optical modulator filter type            RC                                   RC means Resistor/Capacitor

Reference DSP design                    FFE_21+ DFE_2

## Page 9

Simulation 3 Results: Pre-FEC BER vs OMA





                                                             Zoomed In
1.5 dBo
 3 dBe



                                                                              1.5 dBo
                                                                              3.0 dBe
                                                               Net Coding Gain
                                                                          Including Losses to
                                                                    Higher Baud Rate

## Page 10

Simulation conclusions

•  Three independent simulations with realistic optical and electrical component parameters were run
  both at 106.25GBaud/sec, and at higher baud rate for the Hamming (128,120) code

•  The Hamming code showed Net Coding Gains (after the loss to increased Baud rate) of 1.4 to 1.5 dBo
      •  This is a >40% increase over the stand alone KP4 RS(544,514) raw coding gain

      •   It’s early in the component cycle to conclude exactly how much extra coding gain will be needed for different
       systems

• We can argue all we want but remember "If it looks like a duck, swims like a duck, and quacks like a
   duck, then it probably is a duck."





                                                                                                                                                  1
                                                                                                                                                  0

## Page 11

Final thoughts on additional FEC margin

• Additional FEC margin relaxes challenging transmitter and receiver requirements
     • Optical/electrical parameters show KP4 struggles to close the link
     • Industry trends towards CMOS integrated drivers /TIA’s stresses already challenging bandwidth specs
• Numerous benefits of additional FEC Margin including risk mitigation
     • Faster time to market
            •  Adoption of a solution that provides extra margin facilitates use of early optics
     • Improved module yield
            •  Performance hits due to module component variations absorbed into the enhanced FEC margin
            •  Temperature, voltage variations absorbed into the additional FEC margin
            • Improved tolerance to SI issues
     • Lower module power and cost
            •  Relaxed optical and analog specs lead to simpler development
            • Margin can be used to manage specs on TIA, SiP/EML, Driver bandwidth and TIA RIN
     • Allows operation at lower OMA
            •  Provides extra margin to operate with higher mux/demux losses


         SUMMARY: PREVENTING A POTENTIAL PROBLEM IS BETTER THAN FINDING A CURE LATER
                                                                                                                                                       1
                                                                                                                                                        1

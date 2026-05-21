# A receiver-agnostic approach to ETCC

## Page 1

A receiver-agnostic approach to ETCC
 Supporting contribution for Draft 2.2 comment #251

 IEEE 802.3 November 2025 plenary

 Eduardo Temprana, Bernd Huebner, Jonas Geyer, Tom Williams – Cisco

 Acknowledgement to
     Lukas Jakober, Eric Maniloff, Jamal Riyaz – Ciena
     Joerg Pfeifle – Keysight





1

## Page 2

Outline

1. Review of current ETCC methodology
2. Simulation showing inconsistent results with different Rx/Tx DUTs
3. ETCC with receiver compensation
4. Simulation of new approach
5. Experimental demonstration of new approach
6. Proposal summary and suggested editorial changes





2

## Page 3

Current ETCC Methodology


𝐸𝐶𝑇𝑥                                𝐸𝐶𝑅𝑥
        Tx DUT              Ref. Rx                                               BER vs.𝑁𝑆𝑅𝑇𝑥                             𝑁𝑆𝑅𝑅𝑥                                                                                        Error counting
                                                          SNRVASE

                                              ENSR vs.      Estimation of ENSR
                             VASE                                                          NSRVASE      from BER
                                    Loading

                                                               ECTRx        Linear fit to ENSR vs.
                      Ref. Rx           Ref. Rx                    NSRTRx      NSRVASE curve
                DSP         DSP
                                                              ECTx      Deembed using known
                                                          NSRTx       ECRx, NSRRx                            Data
                            BER
                                                     ΔRSNRTx
                                                ETCC

                           ETCC

  3

## Page 4

Ref. Rx DSP                                                           4th-power FFT


                                                          Bessel Thomson w/ 0.55*BR BW


                                                              Root-raised cosine w/ 0.1 roll-off                                                                                                 s.p.s.
                2

                                                    Power clock tone per polarization              DSP

                                                             31-tap T-spaced 2x2 CMA/RDE/LMS


                                                           4th-power w/ inner & outer symbols
                                                                                                 s.p.s.
                1
                                                               5-tap T-spaced 2x2 real MIMO per pol.


                                                          Optimized thresholds



4

## Page 5

Validating ETCC methodology in simulation

1. DUT Tx       → Ideal Rx =           (𝐸𝐶𝑇𝑥, 𝑁𝑆𝑅𝑇𝑥)           Δ𝑅𝑆𝑁𝑅𝑇𝑥
2. Ideal Tx → DUT Rx            =                       (𝐸𝐶𝑅𝑥, 𝑁𝑆𝑅𝑅𝑥)  Δ𝑅𝑆𝑁𝑅𝑅𝑥
3. DUT Tx       → DUT Rx            =           (𝐸𝐶𝑇𝑥, 𝑁𝑆𝑅𝑇𝑥)            (𝐸𝐶𝑅𝑥, 𝑁𝑆𝑅𝑅𝑥)  Δ𝑅𝑆𝑁𝑅𝑇𝑅𝑥
4. Deembed DUT Rx from                   to find                          (𝐸𝐶𝑇𝑅𝑥, 𝑁𝑆𝑅𝑇𝑅𝑥)      Δ𝑅𝑆𝑁𝑅𝑇𝑥 (𝑅𝑥 𝑑𝑒𝑒𝑚𝑏𝑒𝑑)


Analytically             =           but what happens         Δ𝑅𝑆𝑁𝑅𝑇𝑥 (𝑅𝑥 𝑑𝑒𝑒𝑚𝑏𝑒𝑑)  Δ𝑅𝑆𝑁𝑅𝑇𝑥,
in practice?





  5

## Page 6

ETCC Simulation
           Tx

                     𝐸𝐶𝑇𝑥                             Tx
                   𝑁𝑆𝑅𝑇𝑥  Noise


                      Tx w/
                          +                   EC



                  𝜁Tx





                𝜂Tx





6

## Page 7

ETCC Simulation
           Tx    Rx
                     𝐸𝐶𝑇𝑥            𝐸𝐶𝑅𝑥                             Tx              Rx
                   𝑁𝑆𝑅𝑇𝑥  Noise    𝑁𝑆𝑅𝑅𝑥   Noise


                      Tx w/
                          +     HRx    +                   EC





                                                                 𝜂Rx





7

## Page 8

ETCC Simulation
           Tx    Rx
                     𝐸𝐶𝑇𝑥            𝐸𝐶𝑅𝑥                             Tx              Rx
                   𝑁𝑆𝑅𝑇𝑥  Noise    𝑁𝑆𝑅𝑅𝑥   Noise


                      Tx w/
                          +     HRx    +                   EC


                  𝜁Tx                                 𝜁Tx ∗HRx 2




                                                 𝜂Tx ∗HRx 2                𝜂Tx

                                                    𝜂Rx


8

## Page 9

ETCC Simulation
           Tx    Rx     ETCC
                     𝐸𝐶𝑇𝑥            𝐸𝐶𝑅𝑥                           𝐸𝐶𝑇𝑅𝑥                             Tx              Rx      VASE
                   𝑁𝑆𝑅𝑇𝑥  Noise    𝑁𝑆𝑅𝑅𝑥   Noise      Noise        𝑁𝑆𝑅𝑇𝑅𝑥


                      Tx w/                             DSP
                                                           ETCC                          +     HRx    +        +                   EC                             BER


                  𝜁Tx                                 𝜁Tx ∗HRx 2                             𝜁Tx ∗HRx 2




                                                 𝜂Tx ∗HRx 2                          𝜂Tx ∗HRx 2                𝜂Tx
                                                                                               𝜂Rx
                                                    𝜂Rx                                𝜂VASE


9

## Page 10

ETCC Simulation
           Tx    Rx     ETCC
                     𝐸𝐶𝑇𝑥            𝐸𝐶𝑅𝑥                           𝐸𝐶𝑇𝑅𝑥                             Tx              Rx      VASE
                   𝑁𝑆𝑅𝑇𝑥  Noise    𝑁𝑆𝑅𝑅𝑥   Noise      Noise        𝑁𝑆𝑅𝑇𝑅𝑥


                      Tx w/                             DSP
                                                           ETCC                          +     HRx    +        +                   EC                             BER




                                      TRx                                  Tx after deembed
                 EC [dB]     SNR [dB]    ΔRSNRTRx [dB]   EC [dB]     SNR [dB]    ΔRSNRTx [dB]
DUT Tx → Ideal Rx      0.5         23.03          0.98
 Ideal Tx → DUT Rx     0.31        24.48          0.63
 DUT Tx → DUT Rx     1.04        20.84          1.98         0.73         23.3            1.2




10

## Page 11

ETCC Simulation (Different Tx/Rx)

                                                       TRx                                  Tx after deembed
                                EC [dB]     SNR [dB]    ΔRSNRTRx [dB]   EC [dB]     SNR [dB]    ΔRSNRTx [dB]
           DUT Tx1 → Ideal Rx      0.5         23.03          0.98
 Tx1/Rx1                  Ideal Tx → DUT Rx1     0.31        24.48          0.63
           DUT Tx1 → DUT Rx1     1.04        20.84          1.98         0.73         23.3            1.2

                                                       TRx                                  Tx after deembed
                                EC [dB]     SNR [dB]    ΔRSNRTRx [dB]   EC [dB]     SNR [dB]    ΔRSNRTx [dB]
           DUT Tx1 → Ideal Rx      0.5         23.03          0.98
 Tx1/Rx2     Ideal Tx → DUT Rx2     0.51        23.79            0.9
           DUT Tx1 → DUT Rx2     1.48        20.84          2.54         0.98         23.9           1.41

                                                       TRx                                  Tx after deembed
                                EC [dB]     SNR [dB]    ΔRSNRTRx [dB]   EC [dB]     SNR [dB]    ΔRSNRTx [dB]
           DUT Tx2 → Ideal Rx     0.86        22.96          1.39
 Tx2/Rx1     Ideal Tx → DUT Rx1     0.31        24.48          0.63
           DUT Tx2 → DUT Rx1     1.24        20.88          2.61         1.24        23.37          1.77

                                                       TRx                                  Tx after deembed
                                EC [dB]     SNR [dB]    ΔRSNRTRx [dB]   EC [dB]     SNR [dB]    ΔRSNRTx [dB]
           DUT Tx2 → Ideal Rx     0.86        22.96          1.39
 Tx2/ Rx2    Ideal Tx → DUT Rx2     0.51        23.79            0.9
11          DUT Tx2 → DUT Rx2     2.08        20.92          3.29         1.57        24.06          2.05

## Page 12

Issues with current approach

             &                       parameters aren’t directly measurable • Issue #1: 𝑁𝑆𝑅𝑅𝑥                  𝐸𝐶𝑅𝑥
    • In practice there is no “Ideal Tx”
    • CW laser method (Keysight) does not capture Rx burden on equalizer
    (underestimates    &                  𝐸𝐶𝑅𝑥  𝑁𝑆𝑅𝑅𝑥)


                      &                                     from                                    &                                                    does not yield • Issue #2: Deembedding 𝑁𝑆𝑅𝑅𝑥                               𝐸𝐶𝑅𝑥                                      𝑁𝑆𝑅𝑇𝑅𝑥                                                 𝐸𝐶𝑇𝑅𝑥
  consistent           results          Δ𝑅𝑆𝑁𝑅𝑇𝑥
    • Tx DUT and Rx DUT share equalizer resources
                         𝐸𝐶𝑇𝑅𝑥> 𝐸𝐶𝑇𝑥∙𝐸𝐶𝑅𝑥

    • Equalizer enhances noise differently depending on its state
                     𝑁𝑆𝑅𝑇𝑅𝑥≠𝑁𝑆𝑅𝑇𝑥+ 𝑁𝑆𝑅𝑅𝑥



12

## Page 13

Proposed ETCC modification

Same
 • Measurement procedure (single capture using reference receiver)
 • Digital signal processing pipeline

                                    → ENSR • 𝐸𝐶 & 𝑁𝑆𝑅 estimation methodology (VASE Noise loading → BER vs. SNRVASE
  vs NSRVASE → linear fit)
                              Rx Comp.
 Proposed change: “Receiver Compensation”
                                                                                                     Rx Noise
 A) Receiver Response Equalization: Fixed equalizer to                                    Whitening
 compensate receiver frequency response (𝐻𝑅𝑥−1)
 B) Receiver Noise Whitening: Addition of spectrally-shaped             −1                                                        HRx     + noise to whiten receiver noise





13

## Page 14

A) Receiver Response Equalization        Rx analog front end
                                                    frequency response
                                               compensated with a             Rx  Rx Comp.
                                                              fixed equalizer
                                  Rx                 Rx Noise
                                       Noise                  Whitening


                                       −1
                     𝐻𝑅𝑥    +     HRx     +





14

## Page 15

A) Receiver Response Equalization        Rx analog front end
                                                    frequency response
                                               compensated with a       Tx     Rx  Rx Comp.
                                                              fixed equalizer
            𝐸𝐶𝑇𝑥    Tx              Rx                 Rx Noise
           𝑁𝑆𝑅𝑇𝑥  Noise             Noise                  Whitening


                                       −1
              Tx     +     𝐻𝑅𝑥    +     HRx     +



                  𝜁Tx                                 𝜁Tx ∗HRx 2                                 𝜁Tx



                                                  𝜂Tx ∗HRx 2                              𝜂Tx                𝜂Tx

                                                                                                          2
                                                    𝜂Rx                             𝜂Rx ∗HRx−1


15

## Page 16

B) Receiver Noise Whitening                   Spectrally-shaped
                                                        noise added to
                                                      “whiten” equalized             Rx  Rx Comp.
                                                             receiver noise
                                  Rx                 Rx Noise
                                       Noise                  Whitening


                                       −1
                     𝐻𝑅𝑥    +     HRx     +





                                                                  2                                                        −1                           𝜂Rx−𝑊ℎ𝑖𝑡𝑒𝑛𝑒𝑑
                                      𝜂𝑅𝑥∗𝐻𝑅𝑥
                𝜂Rx
                                                                                                         2   𝜂Wh𝑖𝑡𝑒𝑛𝑖𝑛𝑔                                                                                           −1
                                                                 𝜂𝑅𝑥∗𝐻𝑅𝑥

16

## Page 17

B) Receiver Noise Whitening                   Spectrally-shaped
                                                        noise added to
                                                      “whiten” equalized       Tx     Rx  Rx Comp.
                                                             receiver noise
            𝐸𝐶𝑇𝑥    Tx              Rx                 Rx Noise
           𝑁𝑆𝑅𝑇𝑥  Noise             Noise                  Whitening


                                       −1
              Tx     +     𝐻𝑅𝑥    +     HRx     +



                                                          𝜁Tx                                                                                           2                                                                              −1
                                                                       𝜂Rx ∗HRx                                                                                                    ൡ 𝜂Rx−𝑊ℎ𝑖𝑡𝑒𝑛𝑒𝑑~AWGN
                                              + 𝜂Wh𝑖𝑡𝑒𝑛𝑖𝑛𝑔

                                                   𝜂Rx−𝑊ℎ𝑖𝑡𝑒𝑛𝑒𝑑

                                                                  2  𝜂Wh𝑖𝑡𝑒𝑛𝑖𝑛𝑔                                                        −1
                                     𝜂𝑅𝑥∗𝐻𝑅𝑥



17

## Page 18

ETCC with Rx Compensation
       Tx     Rx  Rx Comp.  ETCC
                                                                             𝐸𝐶𝑇𝑥            𝐸𝐶𝑇𝑥    Tx              Rx                 Rx Noise    VASE
                                                                       𝑁𝑆𝑅𝑇𝑥           𝑁𝑆𝑅𝑇𝑥  Noise             Noise                  Whitening     Noise

                                       −1                DSP                                                                  ETCC              Tx     +     𝐻𝑅𝑥    +     HRx     +        +   BER


       NSR calculation                                          𝑵𝑽𝑨𝑺𝑬,𝒊+ 𝑵𝑹𝒙−𝑾𝒉𝒊𝒕𝒆𝒏𝒆𝒅
      accounts for whitened       𝑵𝑺𝑹𝑬𝑻𝑪𝑪,𝒊=
                                              𝑺       receiver noise power

         Receiver is inherently deembedded in
              ETCC calculation!

18

## Page 19

ETCC Simulation with Rx Compensation
       Tx     Rx  Rx Comp.  ETCC
                                                                             𝐸𝐶𝑇𝑥            𝐸𝐶𝑇𝑥    Tx              Rx                 Rx Noise    VASE
                                                                       𝑁𝑆𝑅𝑇𝑥           𝑁𝑆𝑅𝑇𝑥  Noise             Noise                  Whitening     Noise

                                       −1                DSP                                                                  ETCC              Tx     +     𝐻𝑅𝑥    +     HRx     +        +   BER


                                        Tx 1
                 EC [dB]     SNR [dB]    ΔRSNRTx [dB]

      DUT Tx → Ideal Rx                        0.5         23.03          0.98
      DUT Tx → DUT Rx                       0.52        23.01           1



19

## Page 20

ETCC Simulation with Rx Compensation (Different Tx/Rx)

                                                                     Tx 1
                                      EC [dB]     SNR [dB]    ΔRSNRTx [dB]
                    DUT Tx1 → Ideal Rx      0.5         23.03          0.98           Tx1/Rx1
                    DUT Tx1 → DUT Rx1    0.52        23.01           1

                                                                     Tx 1
                                      EC [dB]     SNR [dB]    ΔRSNRTx [dB]
                     DUT Tx1 → Ideal Rx     0.5         23.03          0.98
           Tx1/Rx2
                    DUT Tx1 → DUT Rx2    0.52        23.04           1

                                                                     Tx 2
                                      EC [dB]     SNR [dB]    ΔRSNRTx [dB]
                     DUT Tx2 → Ideal Rx    0.86        22.96          1.39           Tx2/Rx1
                     DUT Tx2 → DUT Rx1    0.88        22.96          1.41

                                                                     Tx 2
                                      EC [dB]     SNR [dB]    ΔRSNRTx [dB]
                     DUT Tx2 → Ideal Rx     0.86        22.96          1.39
           Tx2/Rx2
                    DUT Tx2 → DUT Rx2    0.88        22.95          1.41


20

## Page 21

Experimental Demonstration

Keysight Dataset October 2025
 • Anonymous vendor → Keysight N4391C OMA
 • 800 ZR sampled @ 256 GS/s

 • Three oscilloscope voltage range settings: 80, 120 & 160 [mV]
 • Signal power sweep: -10:2:0 (80 mV) | -10:2:2 (120/160 mV) [dBm]
                           Rx Comp.
 • N4391C OMA includes equalizer                                                                                              Rx Noise
                                                                                                               Whitening
 • Noise whitening applied per previous slides

                                                           −1
                                                   HRx     +
21

## Page 22

Signal and Rx Noise PSD before whitening


              80 mV range                 160 mV range
           0 dBm signal power             -6 dBm signal power


                            Signal

                                                                        Signal


                                                      Rx Noise
                    Rx Noise





22

## Page 23

Signal and Rx Noise PSD after whitening


              80 mV range                 160 mV range
           0 dBm signal power             -6 dBm signal power


                            Signal

                                                                        Signal               14 dB SNR
                                           14 dB SNR
                 ETCC Noise

                                               ETCC Noise





23

## Page 24

New ETCC Methodology

                                         (Includes |S21|       Tx DUT              Ref. Rx                          BER vs.                                             equalizer)                                      Error counting
                                                             SNRETCC

                                Rx Noise                ENSR vs.     Estimation of ENSR
                                       Whitening                   NSRETCC     from BER

                               VASE                 Blind DSP                                           ECTx        Linear fit to ENSR vs.
                                       Loading                                                             NSRTx      NSRETCC curve

                                      Data-Aided
                                                        ΔRSNRTx                           Training       DSP                                                   ETCC

                              BER
                        Data


                             ETCC

24

## Page 25

Note: SNR values shifted toExperimental Results                                         maintain vendor confidentiality


                    All signal powers
             and ranges overlaid

                                       160 mV
                                       120 mV
                                        80 mV



                                                                   <0.09 dB ETCC
                                               X+                                                                Estimate variation



             X+



25

## Page 26

ETCC change proposal summary

 • Include “Receiver Compensation”
    A) Receiver Response Equalization: Fixed equalizer to compensate receiver frequency response
       −Requires Rx S21 (PD/TIA/ADC)
    B) Receiver Noise Whitening: Addition of spectrally-shaped noise to whiten receiver noise
       −Requires Rx noise spectral shape
 • Receiver is inherently deembedded (equalizers are burdened by Tx only, noise
  loading accounts for Rx noise)
 • Estimated Δ𝑅𝑆𝑁𝑅 is attributed to the transmitter (ETCC)

 • Ancillary changes:
     • Remove ECRx, NSRRx, ECTRx, NSRTRx
     • Add compensated Rx requirements (frequency response maximum variation, noise power spectral density
     maximum variation, minimum signal-to-receiver-noise)




26

## Page 27

Editorial changes: Pg 943 - Calibrated front-end sampling

                 Current                                          Proposed





                                             Values defined
                                                     in Clause 185,
                                               187

27

## Page 28

Editorial changes: Pg 947 – Parameter definitions

                 Current                                        Proposed





28

## Page 29

Editorial changes: Pg 948 – ETCC derivation

                 Current                                        Proposed





29

## Page 30

Editorial changes: Pg 949 – ETCC calculation

                 Current                                        Proposed





30

## Page 31

Backup





31

## Page 32

Scope Range Setting = 80 mV
Signal Power = 0 dBm

       X-I/Q (Signal/Noise)                Y-I/Q (Signal/Noise)





32

## Page 33

Scope Range Setting = 120 mV
Signal Power = 0 dBm

       X-I/Q (Signal/Noise)                Y-I/Q (Signal/Noise)





33

## Page 34

Scope Range Setting = 160 mV
Signal Power = 0 dBm

       X-I/Q (Signal/Noise)                Y-I/Q (Signal/Noise)





34

## Page 35

Noise Whitening

                               −𝟏𝟐
                                  𝜼𝑹𝒙. 𝑯𝑹𝒙


                                                              𝜼𝑷𝒆𝒂𝒌
                      𝜼𝑻𝒂𝒓𝒈𝒆𝒕


                     𝜼𝑾𝒉𝒊𝒕𝒆𝒏𝒊𝒏𝒈



                                             𝑩(𝟏+ 𝜶)





35

# Reference transmitter data in support of receiver sensitivity specification proposal

## Page 1

Reference transmitter data in support of
receiver sensitivity specification proposal
(Comment #44)


Derek Kita, Oğulcan Örsel, and Christian Reimer
All authors are affiliated with and employed by HyperLight Corp.

## Page 2

Context


▪  The March ”RxS Specification Proposal” (https://www.ieee802.org/3/dj/public/26_03/cole_3dj_01_2603.pdf) defines starting
   point transmitter requirements for a conformance test signal used to measure the low-stressed receiver sensitivity
   (OMAouter).

▪  The proposal Author Team requested supporting data from participants.

▪  This is reference transmitter data in support of the proposed Conformance Test Signal specification and d3.0 Comment #44





                                                                                                                                       2

## Page 3

Reference Transmitter Details


               • OSFP form factor

               •  Utilizes standard 1.6T (200G / lane) DSP

               •  3 dBm typical AOP

               •  > 5 dB modulated ER





                                                                                                                                       3

## Page 4

Measurement setup                                          Additional measurement details:
                                                                                                              •  All testing at 1310nm wavelength, room temperature
                                                                                                              •  Each lane running at 212.5Gbps PAM-4
                                                                                                              •  802.3dj Draft 2.3 DR (500m) reference receiver (minus the DFE)
                                                                                                              • Measurements captured on both DCAs simultaneously

       Configuration 1: DCA triggered by 1/8 rate external clock             Configuration 2: DCA with integrated clock recovery unit


          Multilane MCB                                                                                  Multilane MCB



                                        Thorlabs RXM42AA
                                    42GHz PD

                                                         Inv                                PD in
                                              Non-Inv

  HyperLight                       1:8 clock pattern                                              HyperLight                3dB splitter                                                                            Precision
OSFP Reference                                                                   OSFP Reference             (datapath shared                                                     External clock       timebase input
  Transmitter                                                                                    Transmitter                with other DCA)


                                                                                               SSPRQ                          SSPRQ
                                        3dB splitter
                                              (datapath shared
                                            with other DCA)
                                                           Keysight DCA-X (N1000A) &                                                         Keysight N1093A DCA-M
                                                  N1032A 120GHz
                                                       Unamplified Optical Channel



                                                                                                                                             4

## Page 5

Configuration 1: Target best TECQ



                                   Reference transmitter optimized for lowest TECQ

      Eye metric        Value


       TECQ           0.98 dB

         Ceq            -0.15 dB

        Outer ER         5.359 dB

        Overshoot        14.94%

       Undershoot       13.77%

        Rise time         4.14 psec

           Fall time         4.40 psec                      Before ref. RX                 After 15-tap FIR (no DFE)

       RLM
                           0.974
       (802.3 CL_94)

      Average power      0.92 dBm

        Outer OMA       1.390 dBm





                                                                                                                                       5

## Page 6

Configuration 1: Target overshoot ~10%



                                   Reference transmitter optimized for lowest TECQ, with overshoot ~10%

      Eye metric        Value


       TECQ           1.35 dB

         Ceq            0.24 dB

        Outer ER         5.221 dB

        Overshoot         10.21 %

       Undershoot         9.24 %

        Rise time         4.58 psec

           Fall time         4.62 psec                      Before ref. RX                 After 15-tap FIR (no DFE)

       RLM
                           0.986
       (802.3 CL_94)

      Average power      1.02 dBm

        Outer OMA       1.263 dBm





                                                                                                                                       6

## Page 7

Configuration 1: Data for different Ref. TX EQ settings





                                 Note: Each point above corresponds to a measurement with a different reference transmitter TX EQ setting
                                                                                                                                       7

## Page 8

Configuration 2: Target best TECQ



                                   Reference transmitter optimized for lowest TECQ

      Eye metric        Value


       TECQ           1.26 dB

         Ceq            0.09 dB

        Outer ER         5.053 dB

        Overshoot         15.74 %

       Undershoot        12.76 %

        Rise time         4.54 psec

           Fall time         4.63 psec                      Before ref. RX                 After 15-tap FIR (no DFE)

       RLM
                           0.982
       (802.3 CL_94)

      Average power      0.32 dBm

        Outer OMA       0.546 dBm





                                                                                                                                       8

## Page 9

Configuration 2: Target overshoot ~10%



                                   Reference transmitter optimized for lowest TECQ, with overshoot ~10%

      Eye metric        Value


       TECQ           1.65 dB

         Ceq            0.49 dB

        Outer ER         4.937 dB

        Overshoot          9.70 %

       Undershoot         9.12 %

        Rise time         4.98 psec

           Fall time         5.20 psec                      Before ref. RX                 After 15-tap FIR (no DFE)

       RLM
                           0.983
       (802.3 CL_94)

      Average power      0.32 dBm

        Outer OMA       0.457 dBm





                                                                                                                                       9

## Page 10

Configuration 2: Data for different Ref. TX EQ settings





                                 Note: Each point above corresponds to a measurement with a different reference transmitter TX EQ setting
                                                                                                                                   10

## Page 11

Summary





                                                     Config. 1 (DCA + external CLK)        Config. 2 (DCA with integrated CRU)

                                                                            Ref. TX                                  Ref. TX
                                                       Ref. TX                                  Ref. TX
                          Eye metric                                 (target 10%                                (target 10%
                                                     (best TECQ)                             (best TECQ)                                                                      overshoot)                            overshoot)

                        TECQ              0.98 dB             1.35 dB             1.26 dB             1.65 dB

                            Ceq                -0.15 dB             0.24 dB             0.09 dB             0.49 dB

                                Outer ER            5.359 dB            5.221 dB            5.053 dB            4.937 dB

                               Overshoot            14.94 %            10.21 %            15.74 %             9.70 %

                              Undershoot           13.77 %             9.24 %             12.76 %             9.12 %

                                Rise time            4.14 psec           4.58 psec           4.54 psec           4.98 psec

                                         Fall time            4.40 psec           4.62 psec           4.63 psec           5.20 psec

                        RLM
                                                       0.974               0.986               0.982               0.983
                                (802.3 CL_94)

                            Average power         0.92 dBm            1.02 dBm            0.32 dBm            0.32 dBm

                               Outer OMA          1.390 dBm          1.263 dBm          0.546 dBm          0.457 dBm




                                                                                                                                   11

# Capturing Jitter Penalty During TDECQ and FRx Tests

## Page 1

Capturing Jitter Penalty During TDECQ and FRx Tests





                               Ali Ghiasi - Ghiasi Quantum/Marvell





                                    IEEE 802.3dj Plenary Meeting
                                       Vancouver


                                  March 9, 2026

## Page 2

Contributor/Supporters


❑Mike Dudek – Marvell





A. Ghiasi                                                                IEEE 802.3dJ Task Force                                                           2

## Page 3

Background


❑Prior to DJ project TDECQ was defined with local SSPRQ pattern from the module ignoring
    jitter through the module and without counter propagating crosstalk traffic
   – In D1.4 when xAUI-n is accessible the clock source for SSPRQ test pattern is derived from xAUI-n
       input
   – Also added in D1.4 was asynchronous crosstalk test pattern to optical receive input
❑Changes made in D1.4 were in the right direction
   – Unless the test include the worst case xAUI-n input jitter TDECQ and Functional Receiver FRx will not
       capture problematic transmitter with high jitter
   – An xAUI-n driven from a clean generator will not transfer any jitter from xAUI-n input to TP2!





TDECQ/A. Ghiasi                                                        IEEE 802.3dJ Task Force                                                           3

## Page 4

Current TDECQ/FRx Jitter Shortcoming


❑Current DJ draft short coming is that xAUI-n may be a benign generator, therefore
  TDECQ/TECQ/FRx measurement will not include any host contributed jitter transfer!
   – Both clause 120G and 176D xAUI-n have CDR corner frequency of 4 MHz.





                                                          Module Under Test
                              Generator                                            DUT Transmitter
                                               xAUI-n Input  PMA-PMA                                                                                    TDECQ/TECQ/FRx test                                PRBS31Q,                                              Optical TX
                                  Scrambled                         (CDR)
                                             Idle, or valid
                                  xBASE-R                                                              Generator                                               PMA-PMA                                                                                         Optical RX                                                                                                        PRBS31Q,
                                                                (CDR)                                                                                                                Scrambled
                                                                                                                                                     Idle, or valid
                                                                                                               xBASE-R





A. Ghiasi                                                                IEEE 802.3dJ Task Force                                                           4

## Page 5

Optical Receivers Must Tolerate Maximum Input Jitter

❑Optical receiver conformance test is part of SRS
   validation and defined in clause 121.8.9.4
   – 802.3dJ PMDs with non-inner FEC have 4 MHz corner
       frequency
   – 802.3dJ PMDs with inner FEC have 4.27 MHz corner
       frequency
❑A typical 200G DSP implementation using SAR ADC has
    significant delay in the CDR which results in CDR BW to
   have excess BW
   – A module that passes TDECQ test and TFT (Transmitter
       Functional Test) test that aren’t test with worst case
       system jitter when placed in the system may pass
       excessive jitter to the optical receiver and violate the
        receiver JTOL mask
   – Given that DSP receiver weakest point is the JTOL test a
       transmitter violating JTOL limit may result in receiver
       having BLER or even link flaps
            • The worst part is that both TDECQ and FRx tests can pass
            given current test up but fail in system!


     A. Ghiasi                                                                IEEE 802.3dJ Task Force                                                           5

## Page 6

Current TDECQ/FRx Jitter Shortcoming

❑Clause 176D 200G xAUI-n have identical jitter tolerance corner frequencies except clause 176D
   has additional jitter frequencies
   –  Jitter in table 176D-12 when applied to an x-AUI-n to 200G PMA can result following output jitters
           •  Integrated output jitter in case of 100G 2:1 PMA will double to 0.1 UI with 4 MHz CDR
           •  Integrated output jitter in case of 200G 1:1 PMA can be 0.05 UI with 4 MHz CDR
   – Considering a typical eye opening of just ~0.2 U at TP2 the addition of 0.05/0.1 UI can add significant
       penalty to reported TDECQ/TECQ/FRx!





      A. Ghiasi                                                                IEEE 802.3dJ Task Force                                                           6

## Page 7

PMA-PMA Jitter Transfer and Penalty

❑PMA-PMA implementations such as BW, peaking, and FIFO has significant impact on jitter transfer
   –  With benign signal applied to xAUI-n penalties to jitter from xAUI-n and jitter peaking are masked from TDECQ/FRx
    –  For detail of jitter transfer graphs below see ghiasi_3cd_01_0118 .


                                                         Red Line for case of 2:1 Mux Jitter Transfer with FIFO
         Red Line for case of 2:1 Mux Jitter Doubling
                                                            Orange 1:1 PMA-PMA Jitter Transfer
          Blue 1:1 PMA-PMA Jitter Transfer
                                                                   Purple Untrack Jitter for 2:1 PMA with FIFO




                                                                                                                                                                                             10.000





                                                                                                                                                                                                  1.000                                                                                                                                                   Jitter Pass FIFO


                                                                                                                                                                                                                                                                                                                  Untrack Jitter
                                                                                                                                                                                                                                                                                                   (UI)                                                                                                                   FIFO
                                                                                                                                                                                                                                                                                                                                                                                                                                                    Jitter    0.100                                                                                                                                                   Jitter Pass

                                                                                                                                                                                                                                                                                                                  Untrack Jitter





                                                                                                                                                                                                  0.010





                                                                                                                                                                                                  0.001
                                                                                                                                                                                                            0.01                            0.1                         1                         10

                                                                                                                                                                                                     Frequency (MHz)

        A. Ghiasi                                                                IEEE 802.3dJ Task Force                                                           7

## Page 8

Current TDECQ/FRx Jitter Shortcoming
❑Module under test TECQ/TDECQ and FRx results are depended on how well DUT test
   setup captures worst case allowed jitter
    – The highlighted module PMA-PMA may have variety of responses worst case input jitter present:
             • May have BW <4 MHz – AUI receiver may fail and result in errors in input stage that can be caught by FRx
             • May have BW ≥4 MHz – AUI has excessive tracking by passing excessive jitter but TDECQ and FRx expect to
             catch                                                                                                 Measured with
                                                                                                                                 4/4.27* MHz CRU
             •  Excessive CDR peaking – some input jitter gets amplified but TDECQ and FRx expect to catch                                                                                      Loop Response and OJTF
             •  In case of 2:1 PMA integrated jitter may double - but TDECQ and FRx expect to catch                                                                                                                                                               1.21


                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       0.8
             • May include FIFO where xAUI-n jitter is attenuated – class of PMA less sensitive to input jitter    TECQ/TDECQ                               Multiplier 0.6

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       0.4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                Jitter

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       0.2    – Dependeding on the module TX PMA design excessive jitter at TP2 may be generated for worst case

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           0
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           1.0E+3      10.0E+3     100.0E+3      1.0E+6      10.0E+6     100.0E+6
       xAUI input!                                                                                                                                                                                                                                                                                                                                                                                                            Frequency (Hz)
                                                Module Under Test

                                    xAUI-n Input  PMA-PMA                  DUT Transmitter               Proposed FRx CRU
                                                                            Optical TX                                                                                 BW ≤4/≤4.27* MHz
                                                    (CDR)

                                                                                                                                                                                                                                                                                                                                                                                                                                                Loop Response and OJTF


                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             1.2                                                                                        Generator
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                1                                      PMA-PMA                                                                            Optical RX                                                                                                                                                                                                                  0.8
                                                                                            PRBS31Q,       FRx                                                                Multiplier 0.6                                                    (CDR)                                                                                                   Scrambled                                                                                          0.4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            Jitter
                                                                                                                                   Idle, or valid                                                                                      0.2
                                                                                                  xBASE-R                                                                                   1.0E+30          10.0E+3     100.0E+3      1.0E+6      10.0E+6     100.0E+6
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             Frequency (Hz)
                                                                    * CRU BW for clauses 180/181 is 4 MHz and for clauses 182/183 4.27 MHz.
        A. Ghiasi                                                                IEEE 802.3dJ Task Force                                                           8

## Page 9

Proposed Remedy


❑Add following sentence to include JTOL test condition to 180.9.6, 180.9.9, 181.9.6, 182.9.6,
   183.9.6
   – For those cases where there is an xAUI-n chip-to-chip (C2C) or chip-to-module (C2M) interface (see
       Table 180–1 through Table 180–4), the clock source for the test pattern is derived from the clock
      recovered from the xAUI-n input signal. The xAUI-n input signal is that described for the Jitter
       tolerance test in 176D.8.14. The pattern of the xAUI-n input signal may be PRBS31Q, scrambled
        idle, or a valid xBASE-R signal.
❑The proposed remedy does not require testing at all 8 JTOL test frequencies
   – Generally, for a given DUT PMA/Module one of the JTOL frequencies may result in maximum
       penalty at TP2
   – Manufacture may choose to test at one frequency or may determine even testing without the JTOL
       condition present for a specific PMA-PMA device there is negligible jitter transfer penalty .





A. Ghiasi                                                                IEEE 802.3dJ Task Force                                                           9

## Page 10

Summary


❑In D1.4 the task force for first time added requirement that TDECQ clock is derived from x-
   AUI-n PMA and added counter propagating optical crosstalk for the DUT module
   – A significant step in the right direction
❑The Task Force has been investigating how to best capture jitter penalties for the past 1.5
   years
   – Unless worst case jitter transfer is captured during TDECQ and FRx tests a major hole remains in
      the specifications
❑The DUT x-AUI-n need to operate with JTOL conditions for TDECQ and FRx to capture the
   penalty associated with worst case jitter that is allowed in the system!





A. Ghiasi                                                                IEEE 802.3dJ Task Force                                                         10

## Page 11

Thank You!





                                                                      IEEE 802.3dJ Task ForceA. Ghiasi                                                                                                                             11

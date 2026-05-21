# Overview of P802.3dj interoperability workshop of December 2025

## Page 1

HIGH SPEED NETWORKING
DECEMBER 2025 224G PLUGFEST REPORT




Sam Johnson, Intel, HSN chair
John Calvin, Keysight
Adee Ran, Cisco
V8.1
                               January 22nd, 2026





                                                                                                                                      1

                                               www.ethernetalliance.org

## Page 2

Introduction

•  The Ethernet Alliance held an Interoperability Plugfest with a special focus on 224G SerDes
   technology at the Keysight facilities in Cupertino, CA December 8th through 12th, 2025
   – Event is divided into two primary testing efforts, Interoperability and Conformance
   – Interop: Focused on assessing basic link functionality between participating devices
   – Conformance: Focused on measuring device Conformance to IEEE 802.3 electrical and optical
        signaling requirements
•  One of the primary goals of the event was to assess the health of currently available 224G
   products from an interoperability and conformance standpoint
   – A key point of interest was TP2 module Conformance measurements, which this presentation will
       cover
•  5 Ethernet system vendors, 8 interconnect vendors, and 7 test and measurement vendors
   participated, including:
   – Keysight, Intel, MaxLinear, Jabil, Rohde & Schwarz, EXFO, VIAVI Solutions, Arista, Amphenol,
       Synopsys, BizLink, Hyper Photonix, Teledyne LeCroy, MultiLane Inc, Fast Photonics, Wilder
       Technologies, and others, as well as the University of New Hampshire Interop Lab and UL
       Solutions





                                                                                                                                               2

## Page 3

Device Inventory

• Interoperability was tested across 20 Ethernet hosts and T&M
  equipment which support link establishment
  – 12/20 devices supported 224G based technologies
• Device connector form factor count:
  – 15 supporting OSFP IHS
  – 7 supporting QSFP-DD
  – 5 supporting QSFP
  – 3 supporting OSFP-RHS





                                                                                                                                               3

## Page 4

Interconnect Inventory

• 70 integrated cables
   – 52 DAC
          • 28 OSFP
          • 10 QSFP-DD
          • 8 breakout cables
          • 6 QSFP
   – 10 ACC (active copper cable without retimer)
   – 5 AEC (active copper cable with retimer)
   – 3 AOC (active optical cable)
• 77 separable modules
   – 46 retimed DR, 21 LPO, 4 LRO, 2 FR, 2 VR, 2 BiDi
• 62/147 supporting 224G technologies




                                                                                                                                               4

## Page 5

INTEROP ASSESSMENT





                                                 www.ethernetalliance.org

## Page 6

Interop Testing Coverage

•  Goal:
   – Assess basic device functionality and interoperability between various Ethernet
      hosts and interconnects, including test and measurement equipment with L1/L2
       capabilities
   – Identify and debug any link establishment or link health issues across available
      configurations
•  Testing included host-to-host and single host loopback (port-to-port or TX-
   to-RX) configurations
• Each interop test captured the following required results:
   – Link establishment assessment, FLR pass/fail, setup configuration, AN/LT usage
• Optional results captured:
   – Total data received, measured FLR, estimated Pre-FEC BER, highest non-
     zero FEC Bin counter, corrected codewords, link recovery, time to link




                                                                                                                                               6

## Page 7

Interop Results Summary

• 195 interop results from 45 host pairing combinations across 86
  interconnects
• 107 results reported using 224G technology
   – 96 links established out of 107 attempts (90% success rate)
          • 63/68 link up using DR optical transceivers (93% success rate)
          • 15/16 link up using LPO/LRO (94% success rate)
          • 11/12 link up using DAC (92% success rate)
          • 7/8 link up using AEC (88%)
          • 0/3 link up using ACC (0%)
   – 9 claim AN/LT used, follow up needed
• 69/88 link up on results reported using 112G (78%)
   – 15/23 up with AN/LT used (65%)





                                                                                                                                               7

## Page 8

Interop Data Summary – Link Establishment             Blue   Link Establishment Succeeded
                                                                                                                             Red    Link Establishment Failed





                                                                                                                                               8

## Page 9

Interop Data Summary – Time to Link (seconds)





                                                                                                                                               9

## Page 10

Interop Results Assessment

• 224G link establishment is relatively healthy compared to
  newness of technology
• 112G (especially AN/LT) continues to require attention to
  achieve reliable industry performance
• Time to Link notably higher on 224G links, as expected
• Based on reported results, 112G more problematic than 224G





                                                                                                                                              10

## Page 11

CONFORMANCE ASSESSMENT





                                                 www.ethernetalliance.org

## Page 12

Conformance Test Setup Summary

• A wide variety of Conformance test stations were optionally
  available to the host devices and interconnects
• Measurements taken independent of interoperability testing
• Test stations included:
   – 224G Optical TP2
          • TDECQ, TDECQ CER, and Jitter
   – 224G RX TP4
   – 224G electrical TX TP1a (host and module)
   – Multiple VNAs for cable validation and ERL up to 67GHz
   – Stressed BERT
   – Interconnect functional Conformance test station





                                                                                                                                              12

## Page 13

Conformance Test Results Assessment

• The following slides highlight various correlation assessments
  of a variety of measurements and results
  – Further analysis can be completed upon request and reviewed with
     participants for possible sharing
  – Results include those both showing and not showing correlation
• The results are primarily based on 22 optical transceiver
  modules which support 224G and were assessed at TP2





                                                                                                                                              13

## Page 14

Interop and Conformance Correlation

•  45 link interoperability results were captured on configurations exclusively using the 22 modules
   represented in the following measurements
•  Link was established on 43/45 results (95%)
    – 17 TX to RX loopback (single module under test)
    – 6 port to port loopback (two modules under test)
    – 20 host to host connections (two modules under test)
•  No FLR failures reported (46 Pass, 23 N/A)
•  FEC bin 9 reported as the highest non-zero FEC Bin counter across all results
•  Interop failures were not found to correlate with any Conformance results
    –  This is somewhat expected given the limited size of the interop data set and the potential source of interop
         failures (host limitations, misconfiguration, protocol level, etc)





                                                                                                                                              14

## Page 15

Discussion of f(N) (spectral magnitude at Nyquist) at TP2


                                                     TDECQ = 1.69dB





M1 in this case is the optical signal at
TP2 after a 4’th order Bessel Thomson                               TDECQ = 3.75dB
set to 53.125GHz. We then use the FFT
operator to extract the signal spectrum.



                                                                                                                                                   15

## Page 16

TDECQ and CER TDECQ vs. Optical Module Loss at f(N)

• Per-module assessment comparing
  TDECQ and TDECQ CER measured at
  TP2 to the measured loss within the
  optical module
• Minor correlation between failing
  TDECQ and higher optical module loss
  f(N)
  – “Higher” loss is not a guarantee of TDECQ
      failure





                                                                                                                                              16

## Page 17

TDECQ and CER TDECQ vs JHrms

•  Per-module comparison of TDECQ/TDECQ CER and JHrms
•  Passing TDECQ correlated to passing JHrms, but failing TDECQ not correlated to failing JHrms





                                                                                                                                              17

## Page 18

Pre-FEC BER and Post-FEC BLER vs. TDECQ and CER TDECQ

• Pre-FEC BER and Post
  FEC BLER (802.3dj
  174A.9.7) measured on
  a subset of modules,
  comparison to TDECQ
  shown here
• TDECQ and BLER trend
  alignment, but not
   pass/fail correlation
• Limited passing Post-FEC
  BLER results captured




                                                                                                                                              18

## Page 19

Transition Time vs TDECQ and CER TDECQ

• Notable trend lines
  between TDECQ and
  transition time
• Low TDECQ aligned to
  low transition time





                                                                                                                                              19

## Page 20

TDECQ vs. CER TDECQ

• TDECQ and CER TDECQ generally
  well-correlated
• Results:
  – 15 passed both specs
  – 5 failed both
  – 1 failed TDECQ, passed TDECQ CER
  – 1 passed TDECQ, failed TDECQ CER





                                                                                                                                              20

## Page 21

Additional Results Showing No Correlation

• The following data was assessed to look for any other correlations between
  measurements, with none being found:
   – Host-reported Pre-FEC BER estimation vs. link partner module TDECQ and TDECQ CER
   – Host-reported Pre-FEC BER estimation vs. link partner module TX jitter (EOJ, JHrms,
      JH4u)
   – Transition time vs. jitter (EOJ, JHrms, JH4u)
   – Module insertion loss vs. jitter (EOJ, JHrms, JH4u)
   – Overshoot vs. jitter (EOJ, JHrms, JH4u)
   – Overshoot vs. TDECQ and TDECQ CER
•  Takeaways:
   – Neither link partner module TX Jitter nor TDECQ were predictors of received signal
       quality, based on host reported estimate of pre-FEC BER (not a specified measurement).
           • Additional measurements required to predict RX health, such as host insertion losses, local
         module optical RX quality, link partner TX conformance, etc. Further assessment required.
   – TX parameters largely uncorrelated, suggesting measurements are not redundant



                                                                                                                                              21

## Page 22

Module TP4 electrical Jitter and Signal to Noise Distortion Ratio data

                                                                                        TP4 JRMS
                          TP4 JH4U
                                                                                                  20
 120                                                                                                  18

                                                                                                  16 100
                                                                                                  14
  80                                                                                              12

                                                                                                  10
  60
                                                                                                   8
  40                                                                                               6

                                                                                                   4
  20
                                                                                                   2

   0                                                                                               0
       D1     D2     D3     D4     D5     D6     D7     D8     D9    D10    D11    D12           D1    D2    D3    D4    D5    D6    D7    D8    D9    D10    D11    D12

                                      JH4U       JH4u Average                                                                   JRMS       JRMS Average
                            TP4 EOJ
                                                                                         TP4 SNDR
25

                                                                                                  34
20
                                                                                                  33
15                                                                                                  32

10                                                                                                31

                                                                                                  30
 5
                                                                                                  29
 0                                                                                                  28
      D1     D2     D3     D4     D5     D6     D7     D8     D9     D10    D11    D12                                                                                               D1     D2     D3     D4     D5     D6     D7     D8     D9    D10    D11    D12

                                        EOJ03       EOJ03 Average                                                                     Signal-to-Noise-and-Distortion Ratio, SNDR        SNDR Average




                                                                                                                                                  22

## Page 23

Vf (Preset 1) –vs- Rpeak
Steady-state voltage (vf) and linear fit pulse peak ratio (Rpeak)

                                                        Rpeak -vs- Vf

     900



     800



     700



     600



     500
     Rpeak
     400

     300    Inline with comments made on 01/21/2026 related to
        https://www.ieee802.org/3/dj/public/26_01/healey_3dj_01_2601.pdf
     200



     100



       0
         0                50               100              150              200              250              300              350              400              450              500

                                                                                                Vf (Preset 1)



                                                                                                                                              23

## Page 24

BLER Prelimanry Setup



                  BER<0.08E-4            BER<0.24E-4
C2M Host side    PMA C2  PMA      PMA C2M PMA      PMD

                                                           BER<2.28E-4  MDI

C2M Media side    PMA C2C PMA      PMA C2M PMA      PMD

                  BER<0.08E-4            BER<0.24E-4





           BER                   multipler
   pmd       2.28E-04                1  2.28E-04
   c2m       2.40E-05                2  4.80E-05
   c2c        8.00E-06                2  1.60E-05
    total       2.60E-04            2.92E-04


                                                   max





                                                                                                                                                24

## Page 25

================ Keysight Technologies (2025) ==============

                                                                                                                                                                                   ==================== FEC Overlay Summary ================
                                                                                                                                                                                                                       Excel file     : fec_ber_results_FITS.xlsxFailing BLER (174A.9.7)                                                                                                                Sheet / Lane   : Sheet1 / Lane1
                                                                                                                                                                                           Spec mode      : 174A.9.7
                                                                                                                                                                                               Histogram bins  : 0..15 explicit, 16 = 16+ tail lumped
                                                                                                                                                                                         n_symbols      : 544

                                                                                                                                                                                                     Pre-FEC BER    : 3.874e-05
                                                                                                                                                                                                          BER_total      : 2.921e-04
                                                                                                                                                                              BER_added      : 2.681e-04
                                                                                                                                                                    BER_max       : 2.681e-04
                                                                                                                                                                                  RSSER         : 2.678e-03  (Eq. 174A-6)

                                                                                                                                                                                                             N_total       : 4638841799
                                                                                                                                                                               Hm(16+)       : 0.000e+00
                                                                                                                                                                                                   He(16)        : 3.368e-11
                                                                                                                                                                                  BLER          : 3.368e-11 (BLER = He(16))
                                                                                                                                                                                   =======================================================

                                                                                                                                                                                                                                                    H(i) vs Hmax mask (p=1) for bins i=1..16
                                                                                                                                                                               PASS criterion: H(i) <= Mask(i)  (blank when H(i) == 0)

                                                                                                                                                                                                               Bin i | H(i) measured |   Mask(i) | Ratio H/Mask | Pass/Fail
                                                                                                                                                                                                                                                                                             -----------------------------------------------------------------
                                                                                                                                                                                 1 |   1.601e-01 |  1.100e-01 |  1.455e+00 |   FAIL
                                                                                                                                                                                 2 |   1.733e-02 |  7.500e-03 |  2.311e+00 |   FAIL
                                                                                                                                                                                 3 |   1.354e-03 |  3.200e-04 |  4.231e+00 |   FAIL
                                                                                                                                                                                 4 |   8.612e-05 |  1.100e-05 |  7.829e+00 |   FAIL
                                                                                                                                                                                 5 |   4.898e-06 |  2.700e-07 |  1.814e+01 |   FAIL
                                                                                                                                                                                 6 |   2.858e-07 |  5.900e-09 |  4.845e+01 |   FAIL
                                                                                                                                                                                 7 |   2.307e-08 |  1.100e-10 |  2.097e+02 |   FAIL
                                                                                                                                                                                 8 |   1.725e-09 |  1.700e-12 |  1.014e+03 |   FAIL
                                                                                                                                                                                 9 |   2.156e-10 |  2.500e-14 |  8.623e+03 |   FAIL
                                                                                                                                                                                10 |   0.000e+00 |  3.200e-16 |       |
                                                                                                                                                                                11 |   0.000e+00 |  3.700e-18 |       |
                                                                                                                                                                                12 |   0.000e+00 |  4.000e-20 |       |
                                                                                                                                                                                13 |   0.000e+00 |  3.900e-22 |       |
                                                                                                                                                                                14 |   0.000e+00 |  3.600e-24 |       |
                                                                                                                                                                                15 |   0.000e+00 |  3.000e-26 |       |
                                                                                                                                                                                16 |   0.000e+00 |  2.400e-28 |       |

                                                                                                                                                                                                                                                                                           -------------------- Overall Mask Result --------------------
                                                                                                                                                                                                                                  Overall: FAIL
                                                                                                                                                                                                                                              Failing bins: 1, 2, 3, 4, 5, 6, 7, 8, 9
                                                                                                                                                                                                                                                                                             -------------------------------------------------------------

                                                                                                                                                                                        Saved plot: fec_overlay_174A.9.7.png

## Page 26

==================== FEC Overlay Summary ====================Passing BLER (174A.9.7)                                                                                     Excel file     : fec_ber_results_AM-DR-7.xlsx
                                                                                                                                                                 Sheet / Lane   : Sheet1 / Lane1
                                                                                                                                                             Spec mode      : 174A.9.7
                                                                                                                                                                Histogram bins  : 0..15 explicit, 16 = 16+ tail lumped
                                                                                                                                                           n_symbols      : 544

                                                                                                                                                                     Pre-FEC BER    : 1.477e-05
                                                                                                                                                                          BER_total      : 2.921e-04
                                                                                                                                                 BER_added      : 2.681e-04
                                                                                                                                          BER_max       : 2.681e-04
                                                                                                                                                     RSSER         : 2.678e-03  (Eq. 174A-6)

                                                                                                                                                                            N_total       : 4635019056
                                                                                                                                                   Hm(16+)       : 0.000e+00
                                                                                                                                                                   He(16)        : 9.332e-12
                                                                                                                                                      BLER          : 9.332e-12 (BLER = He(16))
                                                                                                                                                      =============================================================

                                                                                                                                                                                                             H(i) vs Hmax mask (p=1) for bins i=1..16
                                                                                                                                                   PASS criterion: H(i) <= Mask(i)  (blank when H(i) == 0)

                                                                                                                                                                             Bin i | H(i) measured |   Mask(i) | Ratio H/Mask | Pass/Fail
                                                                                                                                                                                                                                               -----------------------------------------------------------------
                                                                                                                                                    1 |   6.735e-02 |  1.100e-01 |  6.122e-01 |   PASS
                                                                                                                                                    2 |   3.291e-03 |  7.500e-03 |  4.388e-01 |   PASS
                                                                                                                                                    3 |   1.330e-04 |  3.200e-04 |  4.156e-01 |   PASS
                                                                                                                                                    4 |   4.109e-06 |  1.100e-05 |  3.735e-01 |   PASS
                                                                                                                                                    5 |   8.393e-08 |  2.700e-07 |  3.108e-01 |   PASS
                                                                                                                                                    6 |   1.079e-09 |  5.900e-09 |  1.828e-01 |   PASS
                                                                                                                                                    7 |   0.000e+00 |  1.100e-10 |       |
                                                                                                                                                    8 |   0.000e+00 |  1.700e-12 |       |
                                                                                                                                                    9 |   0.000e+00 |  2.500e-14 |       |
                                                                                                                                                    10 |   0.000e+00 |  3.200e-16 |       |
                                                                                                                                                    11 |   0.000e+00 |  3.700e-18 |       |
                                                                                                                                                    12 |   0.000e+00 |  4.000e-20 |       |
                                                                                                                                                    13 |   0.000e+00 |  3.900e-22 |       |
                                                                                                                                                    14 |   0.000e+00 |  3.600e-24 |       |
                                                                                                                                                    15 |   0.000e+00 |  3.000e-26 |       |
                                                                                                                                                    16 |   0.000e+00 |  2.400e-28 |       |

                                                                                                                                                                                                                                             -------------------- Overall Mask Result --------------------
                                                                                                                                                                                              Overall: PASS (all nonzero bins satisfy H(i) <= Mask(i))
                                                                                                                                                                                                                                               -------------------------------------------------------------

                                                                                                                                                           Saved plot: fec_overlay_174A.9.7.png

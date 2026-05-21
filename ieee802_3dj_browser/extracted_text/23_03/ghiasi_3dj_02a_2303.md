# CRU Bandwidth Recommendation for 200G Interfaces

## Page 1

CRU Bandwidth Recommendation for 200G
                 Interfaces

                            Ali Ghiasi – Ghiasi Quantum/Marvell
                       Vasu Parthasarathy – Broadcom
                          David Cassan – Alphawave
                            Sridhar Ramesh – Maxlinear

                           IEEE P802.3dj Plenary Meeting
                                      Atlanta

                           March 13, 2023

## Page 2

Supporter List

Adee Ran – Cisco
Upen Kareti – Cisco
Phil Sun – Credo
Greg Le Cheminant – Keysight
Arash Farhoodfar – Marvell
Lenin Patra – Marvell
Tobey P.-R. Li – MediaTek
Piers Dawe – Nvidia





A. Ghiasi                                                               IEEE 802.3dj Task Force                                                            2

## Page 3

Background
As a compromise 802.3bs task force selected 4 MHz CRU “Golden CRU or PLL” BW for both
   26.5625 GBd and 53.125 GBd PAM4
   – Several companies developing 100G PAM4 during 802.3bs development wanted 2 MHz for the CDR BW
   – 802.3bs started with a CRU BW of Fbaud/2578 or 10.3 MHz which was not technically feasible for ADC
      based SerDes without significant power penalty
Following presentation were presented in 802.3bs in to reduce golden CDR BW from
  Fbaud/2578 to Fbaud/6640.625 (4 MHz) for 26.5625 GBd PAM4) and Fbaud/13281.25 (4 MHz)
   for 53.125 GBd PAM4
    –  http://www.ieee802.org/3/bm/public/mar14/ghiasi_01_0314_optx.pdf
    –  http://www.ieee802.org/3/bs/public/15_07/ghiasi_3bs_01_0715.pdf
    –  http://www.ieee802.org/3/ba/public/jan10/ghiasi_01_0110.pdf
Following contributions from 802.3cd investigates if jitter/wander passing through 2:1 mux are
  bounded or not with Fbaud/X ratio reduced by ½ in case of 53.125 GBd PAM4
    –  https://www.ieee802.org/3/cd/public/Jan18/ghiasi_3cd_01_0118.pdf
    –  https://www.ieee802.org/3/cd/public/July17/dawe_3cd_03_0717.pdf
In 802.3dj we face the same set of questions to keep Fbaud/13281.25 “doubles CRU BW”, which
  adds complexity and power to 200G SerDes or yet again halve Fbaud/13281.25 ratio.

A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                               3

## Page 4

Comprehensive Jitter Methodology
A comprehensive methodology to test transmitters and receivers for jitter was developed during 1 GFC
   standardization in the FC-MJS project and later used in the Ethernet projects
This methodology was based on systems using low-cost oscillators and a reduction in power supply
    filtering to enable low-cost high-volume applications
    – Transmitter test assumes low frequency jitter should be tracked by a receiver
    – Transmitter specs are relaxed by observing the transmitter using reference PLL with OJTF defined as a high
       pass single pole filter with -20 dB/dec rolloff and -3dB corner frequency at 1/13281.25 x Baudrate
    – Receiver test should complement transmitter test by verifying low frequency jitter is tolerated, example
      shown below is for a CRU/CDR response (Clause 124, 140, 151, 162, 163, 167, 120G, etc.)

                                    53.125 GBd PAM4 Jitter Masks
                                                               TX Jitter Filtering                         5 UI

                                                                           - 20 dB/Dec
                            0.05 UI                               RX Jitter Tracking

                              40 kHz          4 MHz (1/13281.25 x Baudrate)
A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                               4

## Page 5

The Role of Golden CRU in Jitter Tracking and Rejection

   Transmitter jitter calculated with high pass filter “Golden CRU”
       – Graph shown is for 4 MHz Golden CRU





   Receiver jitter analyzed by sliding band-pass filter
       – Graph shown is for 4 MHz Golden CRU


                                                            CDR RJ
                                                              Comes
                                                                    form mid-
                                                                   band
                                                                            frequencies



A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                               5

## Page 6

In 802.3bs we Considered Several CDR Options
CL-88 10 MHz CRU BW offered only marginal benefit but increased CDR power and complexity
   –  In 802.3bs considered 2 MHz and 4 MHz, but for 4 MHz was adopted for both 26.55 GBd and 53.125 GBd PAM4
   – The question ahead of us is to either increase CDR with Baudrate or stay with ~ 4 MHz CRU BW?





  A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                               6

## Page 7

Consideration for Golden CRU and CDR BW

 Consideration for the Golden CRU BW
    –  Oscillator phase noise
             •  Typical oscillator have flat phase noise> 1 MHz
    –  Crosstalk
             •  High frequency effects >> CRU BW
    – VCO phase noise
             • No benefit when CRU BW > 4MHz
 Consideration for CDR BW
    – Pattern dependent effect
             • Does not apply to 64B/66B/scrambled data with spectrum in the ~ 100 KHz
    – Power
             •  Higher loop BW require operating data-path/timing recovery at 2x speed resulting in higher CDR power
    – DSP receiver
             •  Timing recovery introduces latency making it challenging to meet ~8 MHz CDR loop BW if the CDR loop BW stays
              at current Fbaud/13281.25 CDR
    – Backward compatibility
             • 800G-AUI8 to 4x200G PMD require similar FIFO currently used in 400G-AUI8 to 4x100G PMDs
             • Not using jitter FIFO, the 2x1 mux operation will result in 0.05 UI of jitter penalty at the transmitter.

A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                               7

## Page 8

The Challenge of Increasing CDR Tracking Bandwidth

ADC SerDes ~112 GBd likely will use 32+ ways(64, 128) interleaved ADC with digital running at
   ~2 GHz requiring custom digital designs
    – The latency introduced through large interleaved loop limits the CDR tracking BW
    – Doubling tracking BW to 8 MHz would require using much faster-higher power less interleaved ADCs
      and operating digital at 4+ GHz is just too fast.





                                                                                                      Henry Park, 6.2, ISSCC2023
                                                   Timing Recovery Loop
A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                               8

## Page 9

Legacy Low-Cost Oscillators

Contribution from 802.3ba in 2010 where even for 13 years old oscillators there was only
   marginal benefit having CDR BW > 4 MHz
   – https://www.ieee802.org/3/ba/public/jan10/ghiasi_01_0110.pdf





  A. Ghiasi                                                               IEEE 802.3dj Task Force                                                            9

## Page 10

Typical Modern Low-Cost Oscillators
Considering availability of low-cost oscillator doubling the CDR BW only provide small
   incremental relief to the transmitter, but doubling CDR BW is very substantial!





                            312.5 MHz PLL                                                          622 MHz PLL



      Bo Zhang, et. al., 6.1, ISSCC 2023                                                                             Bo Zhang, et. al., 6.1, ISSCC 2023





A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                              10

## Page 11

Implications of Staying with 802.3bs JTOL Limits

 What is the implication of 4 MHz JTOL on transfer jitter from from 100G to 200G PAM4 with 2:1 mux?
     –  Jitter transfer is identical to 802.3bs 50G to 100G PAM4 2:1 mux/CDR
     – A 2:1 Mux chip FIFO needs to absorb 5 UI jitter from 100G inputs instead of 50G inputs
     – Low frequency wander < 40 kHz is also bounded!


                             20 UI

                                             5 UI





                                                                                           0.05 UI





A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                              11

## Page 12

Wander from 2:1 Mux is Bounded
  Wander in excess of FIFO depth will pass through to TX output
      – A 2:1 mux chip with 5 UI (input serial bitrate) FIFO practically speaking has no penalty
      – A 2:1 Mux with no FIFO would have 0.05 UI of penalty!





                                                              No FIFO


                                             5 UI FIFO





A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                              12

## Page 13

Summary

 In 802.3bs wisely the CRU BW was reduced from Fbaud/2504 to support more complex ADC
   PAM4 receivers
    – Otherwise, we would have no digital SerDes implementation given 53.125 GBd PAM4 would require a
      CDR BW of 21.2 MHz
    – Implementations would have been limited to rudimentary analog SerDes
 Jitter/wander penalty through 2:1 mux is bounded and well understood
    – As current CDR/DSP chips already implement jitter FIFOs
 Considering doubling the CRU BW only brings marginal benefit for transmitter but has
    substantial penalty for ADC receivers the recommendation is to reduce current Fbaud/13281.25
   by half to Fbaud/26562.5
    – Corner frequency in jitter tolerance requirements is equal to the CRU BW above
    – Recommending CRU BW for 106.25 GBd PAM4 interfaces to be 4 MHz
    – Recommending CRU BW for ~113 GBd PAM4 interfaces to be ~4.254 MHz (exact BW=Fbaud/26562.5
       based on SFEC Baudrate).

A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                              13

## Page 14

Straw Poll

 I support a CRU bandwidth and jitter tolerance corner frequency of Fbaud/26562.5 for all
     802.3dj interfaces operating at 200 Gb/s/lane.
     – Yes
     – No
     – Need more information
     – No opinion/abstain.





A. Ghiasi, et. al.                                                              IEEE 802.3dj Task Force                                                           14

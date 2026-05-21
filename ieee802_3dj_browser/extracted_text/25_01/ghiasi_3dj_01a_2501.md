# Improving TDECQ Test Definition

## Page 1

Improving TDECQ Test Definition
(Addressing comments 236, 237, 238, 239, 240, 241, 242, 243)





          Ali Ghiasi - Ghiasi Quantum/Marvell
                Karl Muth – Broadcom
               Pavel Zivny - Multilane




               IEEE 802.3dj Interim Meeting
                       Phoenix


                    January 20, 2025

## Page 2

Supporters/Contributors


Chris Cole – Coherent
Phil Sun – Credo
Mike Dudek – Marvell
Bill Simms – Nvidia.





TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                            2

## Page 3

Overview


Concern about TDECQ test method not capturing jitter/block errors
802.3 CL 121 TDECQ definition
802.3dj supplemental TDECQ definition
Mission mode testing
Clause 86 precedence
Enhancement to TDECQ test definition based on CL86 precedence
Summary.





TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Force                                                            3

## Page 4

Improving TDECQ Test Method

Concern raised that high phase noise in the 4-100 MHz may cause error floor, see
   ran_3dj_elec_01_240822
   – Ran suggest adding J3U test to TP2 to protect the receiver
Ghiasi_3dJ_01_2409 investigated number of issues around TDECQ test method which may
   explain lack of correlation to receiver sensitivity
   – The biggest issue maybe due to measuring TDECQ in non-mission mode where no jitter passes
      through the CDR – Testing in mission mode is a must to capture any form of jitter
   – Ghiasi showed that TDECQ does already capture correct J3U jitter only if the module is in the
       mission mode – Adding separate J3U test is redundant and not necessary
   – TDECQ with SSPRQ can capture jitter to ~1.6 MHz which is better the J3U based on PRBS13Q – If
       capturing jitter down 100’s kHz become necessary then phase noise measurement with PRBS31Q
      would be needed
Mi_3dJ_02a_2409 investigates possible method how to better define TECQ/TDECQ to
  capture effect of block errors – will improve TECQ/TDECQ correlation to post-FEC
ghiasi_3dj_02a_2411 investigates block TDECQ method to determine the worst
  TDECQ over ~ 10 SSPRQ waveforms – The current TDECQ provide average penalty.




  TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                            4

## Page 5

802.3bs TDECQ Method


121.8.5.3 TDECQ measurement method
                                                                                                                    is determined with no   – The standard deviation of the noise of the O/E and oscilloscope combination, S,
       optical input signal and the same settings as used to capture the histograms described below.
   – OMAouter is measured according to 121.8.4 on the equalized signal.
   – The test pattern specified for TDECQ (see Table 121–10) is transmitted repetitively by the optical lane
      under test and the oscilloscope is set up to capture samples from all symbols in the complete pattern
      without averaging
     ….. Detail on the scope processing of data
121.8.5.4 TDECQ reference equalizer
No mention that AUI is active and module is in mission mode, and no mention of
  counter propagating traffic during TDECQ test in CL 121!





    TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                            5

## Page 6

Current TDECQ SER Calculation


Two normalized histogram created (Left and Right) are created
   and associated function F(yi) equal to the number of sample
   captured divided by number of sample in the histogram window
   – The sum of all F(yi)=1
   – Three cumulative probability functions are created for left and
        right histogram F(yi)
            • The three histograms are for level 1, 2, 3
   – The left cumulative function given below:

                                 𝑦𝑖
                       σ𝑦=𝑃𝑡ℎ1 𝐹𝑦𝑓𝑜𝑟𝑦𝑖≥𝑃𝑡ℎ1
            • 𝐶𝐹𝐿𝑖𝑦𝑖= ቐ                               𝑃𝑡ℎ1
                       σ𝑦=𝑦𝑖 𝐹𝑦𝑓𝑜𝑟𝑦𝑖< 𝑃𝑡ℎ1
            • Each element of CFL1, CFL2, and CFL3 are multiplied with associated
            threshold to partial SER for each level, then the 3 left cumulative
             distribution summed to get SER(left)
   – The larger of SERL or SERR is used for TDECQ calculation.



     TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dj Task Force                                                            6

## Page 7

802.3dj TDECQ Supplement

180.9.5 Transmitter and dispersion eye closure for PAM4 (TDECQ)
    –  The signaling rate of the test pattern generator is as given in Table 180–7 and uses the test pattern specified for
      TDECQ in Table 180–17.
    –  The reference equalizer is a 15-tap, T-spaced, feed-forward equalizer (FFE), where T is the symbol period, with
        equalizer coefficient constraints as shown in Table 180–18.
    –  The combination of the O/E converter and the oscilloscope has a 3 dB bandwidth of approximately 53.125 GHz
        with a fourth-order Bessel-Thomson response to at least 1.3 × 106.25 GHz, and at frequencies above 1.3 × 106.25
       GHz, the response should not exceed –20 dB. Compensation may be made for any deviation from an ideal fourth-
        order Bessel-Thomson response.
    –  The normalized noise power density spectrum N(f) is equivalent to white noise filtered by a fourth-order Bessel-
      Thomson response filter with a 3 dB bandwidth of 53.125 GHz.
    –  The optical return loss is as given in Table 180–7.
    –  The lowest measured TDECQ values are achieved with the equalizer optimization method described in 121.8.5.
        Alternative optimization methods such as minimum mean squared error (MMSE) may be used to determine
        equalizer tap weights to reduce test time, and are expected to report equal or higher values of TDECQ. These
         alternative methods should not be used for receiver sensitivity and stressed receiver sensitivity calibration.
No mention that AUI is active and module is in mission mode, and no mention of counter
   propagating traffic during TDECQ test in CL 180!



TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                            7

## Page 8

Configuring DUT Module Test for Mission Mode


The module is configured into mission
  mode with worst case stress signal that
   include SJ applied to TP1
   – The data pattern applied to TP1 are one of
       following PRBS31Q, valid FEC encoded                                           Optical Module                                                                                                  CDR/DSP
       data, or SSPRQ                                                                                              Recovered Clock
   – When PRBS31Q or valid FEC encoded data                TP1                       FIFO                  TP2                                                                                                                                                                                                           PMD                                                                                                                                                                        CDR           CMU       are used the CDR recovered clock is used              PRBS31Q                                    TX
       to drive the CMU with SSPRQ pattern                                                     OSC
   –  If the CDR can tolerate operating with                     TP4                                                          PMD     TP3                                                                                                                                                                        CMU            CDR
      SSPRQ then CDR-CMU are put in                                                                              RX
      passthrough mode                                                                                        Recovered Clock
Crosstalk optical source is active and
   applied at TP3 that passes to TP4 during
  TDECQ mission mode testing.





    TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Force                                                            8

## Page 9

Prior Precedence can Guide us to Enhanced TDECQ Definition

Clause 86 is PMD definition for
  40GBBASE-SR4 and 100GBASE-
  SR10
   – Clause 86 PMD use nPPI
       (unretime) electrical interface
           • TP2 is dependent on TP1 input
          and TP4 dependent on TP3 input
   – Below show the usual PMD block
      diagram where retime function is
       prior to TP1 and after TP4 given
       that clause 86 uses PPI interface





     TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                            9

## Page 10

Prior Precedence can Guide Enhanced TDECQ Definition, cont.

Clause 86.5.1 PMD block diagram and some of the associated text:
   – The PMD block diagram is shown in Figure 86–2. Figure 86–3 shows the test points. It is not required
       that the PMD service interface be exposed or measurable (nPPI as defined in Annex 86A with
      compliance points TP1, TP1a, TP4, TP4a). However, if it is not, a conforming implementation must
      behave as though the interface were compliant Clause 86 PMD use nPPI (unretime) electrical
        interface.
Clause 86.8.4.7 Stressed receiver sensitivity and some of the associated text:
   – H) Where nPPI or XLAUI/CAUI is exposed, a PMD receiver is considered compliant if it meets the
      module electrical output specifications at TP4 given in Table 86A–3 for nPPI, or the requirements in
       Table 83B–3 for XLAUI/CAUI.
Clause 86 as an example provide us clear example that optical PMDs where there is an
  exposed nPPI or AUI then optical PMDs may need to meet additional requirements
   – There is no contradiction to state in the 802.3dj optical PMD the condition of TDECQ test or receive
        sensitivity test when there is an exposed AUI!


     TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                           10

## Page 11

Counter Propagating Traffic


Current clause 180.9, 181.9, 182.9, and 183.9
   –  All transmitter optical measurements shall be made through a short patch cable, between 2 m
      and 5 m in length, unless otherwise specified.
Update above text to include counter propagating traffic
   –  All transmitter optical measurements shall be made through a short patch cable, between 2 m
      and 5 m in length, unless otherwise specified.
   – Counter-propagating asynchronous optical signal (crosstalk) at maximum OMA applied to PMD
       receive at TP3. The crosstalk pattern can be PRBS31Q, or a valid 200GBASE-R, or 400GBASE-R, or
      800GBASE-R, or 1.6TBASE-R signal.





TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                           11

## Page 12

Enhancement to TECQ/TDECQ Test Procedure


Additional verbiage to clause 180.9.5, 181.9.5, 182.9.5, and 183.9.5
   – Where PMA Transmit Function/AUI are exposed the recovered PMA transmit clock drives the
      SSPRQ test pattern. When Transmit Function/AUI are exposed a conforming implementation
      must meet TDECQ with applicable stress input tests as defined in 176C.4.4.5 Receiver jitter
       tolerance, 120G.3.4.3 Module stressed input tolerance, or 120E.3.4.1 Module stressed input.





TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Froce                                                           12

## Page 13

Summary


This contribution provide specific verbiage to be added to CL 180.9, 181.9, 182.9, and 183.9
  by adding:
   – Counter-propagating asynchronous optical crosstalk
   – Mission mode testing
   –  Jitter tolerance applied to module AUI
This contribution doesn’t capture following items that have been discussed in the task force:
   – TDECQ block error contributions which is an ongoing effort
   – Phase noise measurement to capture low frequency jitter in sub 1 MHz
   – Maximum Jitter Transfer Function (JTF) corner frequency and maximum jitter peaking.





     TDECQ/ A. Ghiasi                                                       IEEE 802.3dJ Task Force                                                           13

## Page 14

Thank You!





                                                                      IEEE 802.3dJ Task ForceTDECQ/ A. Ghiasi                                                                                                                            14

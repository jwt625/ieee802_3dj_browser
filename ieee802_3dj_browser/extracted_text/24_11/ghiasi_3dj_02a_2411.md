# Block TDECQ Test Method

## Page 1

Block TDECQ Test Method
  Addressing comments: 256, 257, 258, 259,





        Ali Ghiasi - Ghiasi Quantum/Marvell
           Pavel Zivny – Self Employed
            John Calvin – Keysight




              IEEE 802.3dj Plenary Meeting
                  Vancouver, Canada


               November 16, 2024

## Page 2

List of Supporters


Karl Muth – Broadcom
Bill Simms – Nvidia.





TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dJ Task Froce                                                            2

## Page 3

Overview


Concern about TDECQ not capturing jitter
Does TDECQ capture jitter
Correlation of    with EECQ/TDECQ                  JRMS
Background on SONET jitter generation
Weakness in current JTOL
What maybe the real problem
Summary.





TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dJ Task Force                                                            3

## Page 4

Improving TDECQ Test Method

Concern raised that high phase noise in the 4-100 MHz may cause error floor, see
   ran_3dj_elec_01_240822
   – Ran suggest adding J3U test to TP2 can protect the receiver
Ghiasi_3dJ_01_2409 investigated number of issues around TDECQ test method which may
   explain lack of correlation to receiver sensitivity
   – The biggest issue maybe due to measuring TDECQ in non-mission mode where no jitter passes
      through the CDR – it’s a must
   – Ghiasi showed that TDECQ does capture already correct J3U jitter but the moule must be in the
       mission mode – J3U not needed since already captured by TDECQ
   – TDECQ with SSPRQ can capture jitter to ~1.6 MHz and may need to add phase noise measurement –
      not clear if required
Mi_3dJ_02a_2409 investigate possible method how to better define TECQ/TDECQ to capture
   effect of block errors – will improve TECQ/TDECQ correlation to post-FEC
   – We can devise a Golden hardware receiver that may/may not be commercially available
   – As was suggested by healey_3dj_02a_2409 can we do something similar with TDECQ as that would
      be the ideal solution?



  TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dJ Task Froce                                                            4

## Page 5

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





     TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dJ Task Force                                                            5

## Page 6

EECQ/TDECQ Correlation to Input Jitter

Simulation show that there is strong
   correlation between EECQ/TDECQ and J3U as
   function of input JRMS
   – J3U is a redundant measurement that is less
        effective than EECQ/TDECQ measured with a
     more representative SSPRQ pattern
EECQ/TDECQ are very effective to capture
    jitter
   – The key is to make sure stress input applied to
      module input propagates to TP2 for TDECQ test
      otherwise jitter or impact jitter peaking will not
      be captured by TDECQ test or any other test!





                                                                       IEEE 802.3dJ Task ForceTDECQ/Jitter A. Ghiasi, et. al.                                                                                                                   6

## Page 7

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



     TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dj Task Force                                                            7

## Page 8

Block Processing in TDECQ

Historically PRBS data has only provided average BER, but proposal from
   healey_3dj_02a_2409 show mechanisam to process PRBS data similar to FEC symbols block
   processing
   – Exact same mechanisam can be used for optical signal at TP2/TP3 with real HW receiver
   – An ideal test method for optical transmitter is method independent of HW receiver
   – Can we extend TDECQ method to capture block jitter/effects?





    TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dj Task Force                                                            8

## Page 9

Extending TDECQ SER Calculation to FEC Blocks

The current TDECQ calculate SERL or SERR (PAM4 symbols)
   – FEC block would consist of 5 PAM4 symbols
The advantage of Block TDECQ is that there is no need for Golden hardware receiver which may
   introduce its own block errors and may not even be available commercially
   – Currently one full SPPRQ waveform is captured on the Oscope for SERL or SERR and TDECQ calculation which
       takes ~ 3 seconds to capture
   – For Block TDECQ instead of one waveform ten waveforms are captured ~ 30 seconds to capture
   – SERL or SERR will be constructed from consecutive 5 PAM4 symbols
                                                                                                                                         is then   – From every 10 blocks (50 PAM4 symbol) worst block is used for SERL or SERR calculation where sG
       adjusted to determine the TDECQ
   – With 10 waveform capture block TDECQ will also do a better job capturing lower frequency jitter effects
This method is similar to processing blocks with HW receiver except in case of Block TDECQ worst case
   SER blocks are used for TDECQ computation
   – Block TDECQ when measured on Oscope (sampling) the blocks are coming not from consecutive bits but
       rather at sampling rate of Oscope but on real time scope blocks will be from consecutives bits
   – Given that 10 repetition of SSPRQ will be captured then worst 10% of blocks used for TDECQ calculation as
       long as signal is stationary worst blocks will be captured on the Oscope
   – Block TDECQ might be little more conservative as worst-case block are selected over 10 symbol where if you
        select over larger window you allow for more burst.


    TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dj Task Force                                                            9

## Page 10

Summary

Concern raised by ran_3dj_elec_01_240822 receivers having some jitter sensitivity is unlikely that
   even SONET jitter generation test can distinguish good vs bad transmitters
   – Ran has stated that TDECQ doesn't capture jitter due to insufficient statistics, TDECQ with SSPRQ only
       require 3 seconds to provides statistically measurements
Ghiasi_3dJ_01_2409 showed that TDECQ already captures J3U/J4U
   – Low frequency jitter <~1.5 MHz require PRBS31Q or FEC traffic that only phase noise measurement will
       capture these effect – not recommending to add phase noise at this point
   – Another key recommendation was that the TDECQ must be measured in mission mode – maybe the main
       reason for TDECQ discrepancy
There have been reports of compliant TDECQ transmitters resulting in high FEC codeword errors as
   stated above this is likely because the module are tested in non-mission mode but block TDECQ can
   further enhance TDECQ measurement if there are jitter events
   – Block TDECQ by capturing 10 repetition of SSPRQ then only using worst 10% of blocks for SER and TDECQ
         will improve TDECQ-sensitivity correlation
   – Block TDECQ avoid using hardware receiver which may introduce its own block errors
   – Block TDECQ on Oscope expect to provide about the same TDECQ when measured on real time scope
      where blocks are coming from consecutive bits!



TDECQ/Jitter A. Ghiasi, et. al.                                            IEEE 802.3dJ Task Force                                                           10

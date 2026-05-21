# Improving TDECQ Test Coverage

## Page 1

Improving TDECQ Test Coverage
       (Addressing comments 343, 345, 347, 349)




               Ali Ghiasi - Ghiasi Quantum/Marvell





                    IEEE 802.3dj Plenary Meeting
                         Madrid, Spain


                               July 28, 2025

## Page 2

Supporter


Marco Mazzini – Cisco
Roberto Rodes – Coherent
Ahmad El-Chayeb – Keysight Technologies
Mike Dudek – Marvell





TDECQ/A. Ghiasi                                                        IEEE 802.3dJ Task Force                                                            2

## Page 3

Overview


Section I – Background why TDECQ is not capturing jitter
Section II – Block TDECQ/Spherical TDECQ
Section III – Additional tap limits to control block error
Section IV – Functional receiver definition
Summary





Block TDECQ/A. Ghiasi                                                  IEEE 802.3dJ Task Force                                                            3

## Page 4

Section I – Background Why TDECQ is not capturing jitter





                                                                       IEEE 802.3dJ Task ForceBlock TDECQ/A. Ghiasi                                                                                                                         4

## Page 5

Background on Improving TDECQ Test Method

Ghiasi_3dJ_01_2501 proposes several enhancements to TDECQ method
   –  Testing TDECQ in mission mode – part of D1.5
   – Adding counter propagating traffic during TDECQ test – Part of D1.5
Mi_3dJ_02a_2409 investigate possible method how to better define TECQ/TDECQ to capture
   effect of block errors – will improve TECQ/TDECQ correlation to post-FEC
Current TDECQ test method provides average TDECQ over ~ 1 seconds assuming Oscope and
    all perturbation events gets averaged out
   – The problem with average TDECQ method is that over this TDECQ measurement window over 39
       Millions FEC frames are transmitted
           • A single FEC frame with 16 error symbols is sufficient to result in non-correctable FEC frame
   – This contribution leverages method of healey_3dj_02a_2409 to process SSPRQ waveforms as blocks
       with real time scope to determine the TDECQMax
   – TDECQMax will also address concern raised by Mi_3dJ_02a_2409 on how to capture effect of block errors
      and concerns raised by Mazzini OIF 2024.449.02 due to bandlimited RJ later represented by
      ran_3dj_elec_01_240822 in 802.3dj
The advantage of measuring TDECQMax by using Blocks is that there is no need for Golden hardware
   receiver which may introduce its own block errors and may not even be available commercially.


  Block TDECQ/A. Ghiasi                                                  IEEE 802.3dJ Task Froce                                                            5

## Page 6

Getting to the Root Cause

ran_3dj_02a_2407 based on Mazzini work proposed to use J3u03 and JRMS for optical PMDs to mitigate block errors but
    giving these are average measurement will not mitigate block errors
    –  Bad transmitters with high high bandlimited jitter were identified by using a reference receiver
chayeb_3dj_01_2505 showed that some compliant TDECQ transmitters by purposely adding positive pre-cursors results in
    reference receiver having block errors
    –  This problem most likely due to receiver Muller-Muller timing recovery and TDECQ is not expected to catch it
    –  The way to mitigate this issue is by limiting pre/post taps to not allow weirds settings
A BER test was suggested by Mr. Cole, see https://www.ieee802.org/3/df/email/optx/msg00153.html
    –  True BER/Block Error require Golden Hardware receiver which unlikely to exist
    – A compliant 802.3dj receiver adjusted for DUT transmitter and operated +1 dB above sensitivity can be used to observe
         transmitter contribution to block errors, this receiver is called “Functional Hardware Receiver”
Block TDECQ proposed by ghiasi_3dj_03a_2505 tries to captures 60 TDECQ blocks to determine if there is excursion in
   TDECQ due to burst and jitter
    –  Block TDECQ determines if transmitter has block penalty that may cause block errors in the receiver without needing a hardware
         receiver
Sometime transmitter with TX FIR settings resulting in TDECQ>3.4 dB produces better block BER
    –  With increasing overshoot waveform non-linearity increases and TDECQ not incorporating effects of compression and ENOB will
        not show actual penalty is increasing
    –  OLT proposal ghiasi_3dj_01_2311 with presets and allow TDECQ for non-default presets to about + 1 dB excursion and receiver
         1st tries default setting then it will cycle through other setting and pick the best
    –  Also enabling 1 TDFE will mitigate the need for higher overshoot
    –  Adding linearity test by using linear pulse fit is another option.

     Block TDECQ/A. Ghiasi                                                  IEEE 802.3dj Task Force                                                            6

## Page 7

Pro and Cons of Various Methods to Supplement TDECQ

 TDECQ is an average penalty using an ideal receiver and wasn’t designed to captured block
    error penalty!



Additional Test                                 Pro                                                    Cons

J3U/JRMS              Can limit transmitter with high average jitter similar to     Measurement redundant per Ghiasi and Anil Mehta (T11-2025-00114-
                                      TDECQ                            v000) results presented in FC, and may result in additional yield loss

Phase noise           Can limit transmitter with an integrated high phase noise      Better than J3U/JRMS but this measurement is average and may not
measurement                               over a band                                                isolate transmitter with block errors

Overshoot/Peak to     TDECQ detector is ideal signal not penalized with increase      TDECQ can enhanced by incorporating Overshoot/PAR penalty if
Average Penalty        overshoot and reducing overshoot is a good option (TDECQ                       needed longer term
                                 with DFE doesn’t rely on overshoot)

Limiting Weird Tap      Will address issue brought by chayeb_3dj_01_2505 which is    Will address this issue but another DSP may have a different weakness
settings                                 related to timing recovery

Adding DFE to        Make reference receiver more like actual receiver and shifts      May add burst errors for Bmax>0.35 and can make LPO/RTLR
TDECQ                                margin from RX to TX                                         implementations harder

Functional hardware    Catch block errors and to reduce HW receiver block errors    Can only catch growth block errors rather than quality of transmitter,
receiver                     contribution must operate 1-2 dB above sensitivity               may see different result with different DSP’s

Block/Enhanced       Address Mazzini high jitter case and will provide block TDECQ     Will not address issue brought by chayeb_3dj_01_2505 as TDECQ
TDECQ                                  instead of average TDECQ                                 doesn’t include aspect of timing recovery

                                                                          IEEE 802.3dJ Task Force   Block TDECQ/A. Ghiasi                                                                                                                         7

## Page 8

Pro and Cons of Various Method to Mitigate Block Errors

Some may have given up on TDECQ because some compliant transmitters may fail block BER
  and in some cases transmitters with higher TDECQ may have better block BER
   – TDECQ is doing what it should do but can be enhanced and any other test will have its own limitation
             •  Mazzini OIF 2024.449.02 raised issue is due to bandlimited transmit RJ that affect certain blocks unproportionally
             •  chayeb_3dj_01_2505 raised issue with weird tap settings affecting certain DSP Timing Recover (TR) but TDECQ doesn’t
             incorporate a TR
             • TDECQ doesn’t include any compression or Peak-to-Average Ratio (PAR) Penalty, ghiasi_3dj_04a_2507, effects and given
            overshoot drives TDECQ lower without considering ADC penalties!

3 Key Issues Issues    J3U/JRMS  Phase noise      Reduce        Limiting     Adding DFE     Hardware           Block          Adding ILT
                            measurement    Overshoot    Weird Taps                    Functional RX    TDECQ/Chayeb        Presets
                                                                                                  Improved TDECQ

Mazzini Raised Issue     No        No         No         No        NO              Yes               Yes          NO
Passing TDECQ but
failing Block BER

Chayeb Raised Issue     No       NO        NO            Yes         No         Maybe          No            No
Passing TDECQ fail
block BER

TDECQ>3.4 dB has      No       NO            Yes         No            Yes         Maybe          No                Yes
Better block BER

                                                                          IEEE 802.3dJ Task Force   Block TDECQ/A. Ghiasi                                                                                                                         8

## Page 9

Section II – Block TDECQ





                                                                       IEEE 802.3dJ Task ForceBlock TDECQ/A. Ghiasi                                                                                                                         9

## Page 10

Current TDECQ SER Calculation


Two normalized histogram created (Left and Right) are created and
   associated function F(yi) equal to the number of sample captured
   divided by number of sample in the histogram window
    –  The sum of all F(yi)=1
    –  Three cumulative probability functions are created for left and right
        histogram F(yi)
              •  The three histograms are for level 1, 2, 3
    –  The left cumulative function given below:

                                   𝑦𝑖
                         σ𝑦=𝑃𝑡ℎ1 𝐹𝑦𝑓𝑜𝑟𝑦𝑖≥𝑃𝑡ℎ1
              • 𝐶𝐹𝐿𝑖𝑦𝑖= ቐ                                 𝑃𝑡ℎ1
                         σ𝑦=𝑦𝑖 𝐹𝑦𝑓𝑜𝑟𝑦𝑖< 𝑃𝑡ℎ1
              •  Each element of CFL1, CFL2, and CFL3 are multiplied with associated threshold to
                partial SER for each level, then the 3 left cumulative distribution summed to get
                SER(left)
    –  The larger of SERL or SERR is used for TDECQ calculation
The current TDECQ calculate SERL or SERR (PAM4 symbols)
    –  Currently one full SPPRQ waveform is captured on the Oscope for SERL or
       SERR and TDECQ calculation which takes ~ 3 seconds.



     Block TDECQ/A. Ghiasi                                                  IEEE 802.3dj Task Force                                                           10

## Page 11

Block Processing to Determine TDECQMax

Proposal from healey_3dj_02a_2409 show mechanisam to process PRBS data similar to FEC symbols
   block processing
   – Exact same mechanisam can be used for optical signal at TP2 with real time scope and SSPRQ pattern
   – Block processing of SSPRQ waveform at TP2 will capture perturbations and jitter
   – TDECQ processed block waveform results in TDECQMax.
   – To capture blocks as shown below require real time scope but Equivalent Time Oscope (ETO) also
       captures periodic jitter/effects but the reported penalty/TDECQ maybe < TDECQMax
            •  ETO’s blocks are assembled from bits are from later samples but at the same exact location in the waveform and
         may not capture TDECQMax.





    Block TDECQ/A. Ghiasi                                                  IEEE 802.3dj Task Force                                                           11

## Page 12

TDECQMaxBased on Block Processing

Block processing of SSPRQ waveform (SSPRQ pattern length 65,535 PAM4 symbols)
   –           ignores effect of averaging across lanes for simplicity      TDECQMax
   – A FEC block would consist of 5 PAM4 symbols
   – Capture 10 SSPRQ waveform, each SSPRQ waveform forms 655,350 PAM4 symbols
   – KP4 FEC with 4-way interleaving creates 4*544 or 2176 FEC symbol blocks (10880 PAM4 symbols)
   – 10 repetition of SSPRQ forms ~60 4-way KP4 frames
   – Pick the worst 6 4-way KP4 frames to form the PDF
           •  Calculate TDECQ on each of 60 blocks to determine the worst 6 blocks
   – From the PDF calculate     or                            SERL   SERR
   – Use existing TDECQ definition by using the larger of     or      to calculate                                                      SERL   SERR           TDECQMax
TDECQ based on 10 SSPRQ waveforms extend asynchronous jitter capture from ~810 kHz
   (single SSPRQ waveform capture) to ~81 kHz
Number of errors per 4*544 FEC frame or 10880 PAM4 symbol
   – FECo at target SER of 4.8e-4 has ~5 errored PAM4 symbols (or ~15 for 3 4-way KP4 frame)
   – FECi at target SER of 9.6e-3 has ~104 errored PAM4 symbols (or ~312 for 3 4-way KP4 frame).


    Block TDECQ/A. Ghiasi                                                  IEEE 802.3dj Task Force                                                           12

## Page 13

Block/Improved TDECQ


What is in the draft today is average TDECQ
   – Average TDECQ with current limits stay in the draft and will be called Average TDECQ
Block TDECQ captures worst case block penalty which will be higher than current average
  TDECQ
   – Block TDECQ captures             will have excursion above the current average TDECQ (~+0.4                        TDECQMax
     dB under study)
   – chayeb_3dj_01_2507 Hyper-Spherical TDECQ implements some aspects of Block TDECQ to
       better captures bandlimited RJ as was the cause of block errors in Mazzini OIF 2024.449.02
           • Chayeb improved “Hyper-Spherical TDECQ” works with both sampling and real-time scopes, but to
           capture uncorrelated events real-time scope would be required
           • TDECQ still is best metric for transmitter penalty
           • Inexpensive Functional receiver can supplement the improved TDECQ with sampling scope without
           needing real-time scope.



Block TDECQ/A. Ghiasi                                                  IEEE 802.3dj Task Force                                                           13

## Page 14

Section III – Additional tap limits to control block BER





                                                                       IEEE 802.3dJ Task ForceBlock TDECQ/A. Ghiasi                                                                                                                        14

## Page 15

Block Error Due to Weird Tap Settings


Issue was brought up by                        Pre1
                                               SerDes Main
                                                                Post1   chayeb_3dj_01_2505 by setting
   SerDes to have positive pre-cursor
   Pre1 and negative post-cursor Post1
    –  Consequently, TDECQ FFE is trying to
       compensate for positive Pre1 by
        pushing its Pre1 negative and
                                                               Pre1
        pushing its post positive       TDECQ Main                                                                 Post1
    –  Limiting difference Post1-Pre1
      TDECQ taps mitigates the observed
        block errors
              • When C(1) >0 then C(1)-C(-1)≤
             |0.25|
              •  This will prevent setting of FIR1-FIR6
            which has high T-counts or failures!





       Block TDECQ/A. Ghiasi                                                  IEEE 802.3dJ Task Froce                                                           15

## Page 16

FECo and FECi TECQ Data (Pre/Post Taps Normalized to Main)

Data from ghiasi_3dj_02a_2409 with block error issue raised by chayeb_3dj_01_2505
   –  Limiting C(1)-C(-1)≤0.25 when C(1)>0 with all TDECQ having larger negative C(-1) not impact to any yield
       but just prevents weird tap settings!





     Block TDECQ/A. Ghiasi                                                  IEEE 802.3dj Task Force                                                           16

## Page 17

Section IV – Functional receiver definition





                                                                       IEEE 802.3dJ Task ForceBlock TDECQ/A. Ghiasi                                                                                                                        17

## Page 18

Functional Receiver


Background on functional receiver
   – A compliant 802.3dj receiver operating at +1 dB above receive sensitivity to minimize receiver
       contributed block errors
   – The purpose of functional receiver is to test the DUT transmitter block errors with PRBS31 or
       scrambled Idle
Functional receiver proposed test method
   –  Functional receiver is operating +1 dB above the receive sensitivity (result in pre-FEC BER of ~1.0x10-5)
            •   If actual receive sensitivity is as shown in Figure 180-4 -3.4 dBm no further adjustment needed
                  •  Otherwise adjust receive sensitivity in Figure 180-4 based on Functional Receiver sensitivity
            • The functional receiver is operated power level
                   •  -2.4 dBm for TECQ <0.9
                   •  -3.3+TECQ dBm for 0.9≤TECQ≤3.4 dB
   – With a compliant input signal, a PMD receiver is expected to meet the block error ratio of 1.45 × 10–11
       (see 174A.5), measured at the PMA adjacent to the PMD using the method described in 174A.8, with
       BERaddedequal to 6.4 × 10–5



Block TDECQ/A. Ghiasi                                                  IEEE 802.3dJ Task Froce                                                           18

## Page 19

Receiver Sensitivity

Assumed receiver sensitivity as shown in Figure 180-4 show 1:1 relationship between TDECQ and
   receive sensitivity but actual data from he_3dj_01_2505 1:0.4 relationship
   – The reason for shallow slope is that the HW receiver is that hardware receiver is more capable compared
       to TDECQ equalizer
             •  ghiasi_3dj_04a_2507 proposes to add 1T DFE to the TDECQ improves the correlation from 1:0.4 to 1:0.98 a perfect match
             •  Functional receiver relies on accurate TECQ penalty to receive sensitivity for OMA adjustment
             •   If receive sensitivity correlation to TECQ is not improved then functional receiver 1st has to determine the receive
               sensitivity to TECQ slope.





Block TDECQ/A. Ghiasi                                                  IEEE 802.3dJ Task Froce                                                           19

## Page 20

Comments 343, 345, 347, 349 Remedies


Remedies for block errors
   – Consider adopting the improved chayeb_3dj_01_2507 Hyper-Spherical TDECQ which improves
     TDECQ sensitivity to jitter
   – With block TDECQ requiring real time scope Functional receiver can supplement Hyper-Spherical
      TDECQ, see cole_3dj_01b_2507
Limit difference Post1-Pre1 TDECQ taps mitigates the observed block errors When C(1) >0
   then C(1)-C(-1)≤ |0.25|.





A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                           20

## Page 21

Summary


There have been reports of compliant TDECQ transmitters resulting in high FEC codeword
   errors and we need to address these shortcoming in DJ taskforce
TDECQ measurement is now tested in mission mode, see Ghiasi_3dj_01_2501 – Done ✓
Mazzini OIF 2024.449.02 raised issue is due to bandlimited transmit RJ that affect certain
   blocks unproportionally – Need to be addressed ✗
   – Block TDECQ with real-time scope will fully capture bandlimited transmit RJ and
      chayeb_3dj_01c_012507 Hyper-Spherical TDECQ partially captures these effects
   – Functional receiver as proposed in this contribution can supplement the improved Hyper-Spherical
     TDECQ on sampling scopes
chayeb_3dj_01_2505 raised issue with weird tap settings affecting certain DSP Timing
   Recovery (TR) but TDECQ doesn’t incorporate a TR – Need to be addressed ✗
   – As proposed in this contribution limiting TDECQ pre/post taps is the best way to mitigate this issue
Figure 180-4 show 1:1 relationship between TDECQ and receive sensitivity but actual data
  from he_3dj_01_2505 1:0.4 relationship – Need to be addressed ✗
   – As proposed by Ghiasi_3dj_04_2507 adding DFE taps to TDECQ equalizer and enabling ILT
       Presets as proposed by Ghiasi_3dj_01_2507.


Block TDECQ/A. Ghiasi                                                  IEEE 802.3dJ Task Force                                                           21

## Page 22

Thank you





A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                           22

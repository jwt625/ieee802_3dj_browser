# What Problem Jitter Solves for Optical Transmitters

## Page 1

What Problem Jitter Solves for Optical Transmitters
                   (Comments 256, 257, 258, 259)




                                    Ali Ghiasi - Ghiasi Quantum/Marvell
                                   Fred Tang – Broadcom
                                       Karl Muth – Broadcom
                              Marco Mazzini – Cisco
                             Vasu Parthasarathy – Broadcom





                                  IEEE 802.3dj Plenary Meeting
                                     Bangkok


                              November 10, 2025

## Page 2

Overview


Section – I
   – Background
   – Concern with transmitter block errors
Section – II
   – EECQ/TDECQ as function of input jitter
Section – III
   – FRx results
Section – IV
   – Ailments and remedies
Summary.





Jitter/A. Ghiasi et al.                                                    IEEE 802.3dJ Task Force                                                            2

## Page 3

Section I – Problem Statement





                                                                       IEEE 802.3dJ Task ForceBlock TDECQ/A. Ghiasi                                                                                                                         3

## Page 4

Background on Improving Optical Transmitters Quality Metric

Ghiasi_3dJ_01_2501 proposes several enhancements to TDECQ method
   – Testing TDECQ in mission mode – added to D1.5
   – Adding counter propagating traffic during TDECQ test – added to D1.5
Mazzini OIF 2024.449.02 showed due to bandlimited RJ later presented some of the same
   material in 802.3dj by ran_3dj_elec_01_240822 may result in block errors for compliant
   transmitters
   – Mazzini had to use Functional Rx to determine bad transmitter that had good average TDECQ
          •  Jitter and phase noise measurement wouldn’t identify the smoking gun
   – The fundamental issue with current TDECQ test method is that provides average TDECQ penalty over ~ 1
      seconds where jitter perturbations are averaged out
   – Block TDECQ proposed by ghiasi_3dj_03_2501 would be able to identify any problematic transmitters
      but due to cost of real time scope task force voted for FRx in Madrid
   – CER TDECQ chayeb_3dj_01b_2509 based on the concept of Block TDECQ enhances TDECQ by accurately
      computing code word error rate and works for both sampling and real time scopes
In Minneapolis meeting ran_3dj_04_2509 jitter proposal was accepted to supplement TDECQ!


       Jitter/A. Ghiasi et al.                                                    IEEE 802.3dJ Task Froce                                                            4

## Page 5

Concern Raised on Optical Transmit Jitter
Concern raised that high phase noise in the 4-100 MHz may cause error floor, see ran_3dj_elec_01_240822
    – What is not clear if receive DSP/modules were operated at min designed OMA or at levels lower to get a BER floor
       then pump concentrated RJ or SJ in the 4-100 MHz band to further degrade the error floor
    – Comparing Odd (LPF off good) vs Even (LPF on bad) cases even the use of integrated phase would be difficult to
        identify bad from good transmitters
    – There seem to be an issue with the measurement as the reported SNR of ~22.5 dB for filter on/off should result in
      much better BER than ~4E-5 irrespective of jitter!

                            SKU: NA21G





                                                                              Tiny amount of phase noise increase results in error floor
          Jitter/A. Ghiasi et al.                                                    IEEE 802.3dJ Task Force                                                            5

## Page 6

Section II – Jitter Measurements





                                                                       IEEE 802.3dJ Task ForceBlock TDECQ/A. Ghiasi                                                                                                                         6

## Page 7

EECQ/TDECQ Correlation to Input Jitter

For full simulation results, see
   ghiasi_3dj_01a_2409
Simulation show that there is strong correlation
   between EECQ/TDECQ and J3U as function of input
  JRMS
   – J3U is a redundant measurement that is less
        effective than EECQ/TDECQ measured with a more
       representative SSPRQ pattern
   – For TDECQ>1.5 dB, TDECQ and J3U have 1-to-1
        relationship
EECQ/TDECQ are very effective to capture average
   jitter/noise
   – However neither TDECQ (except CER_TDECQ with
       Realtime Scope) or JRMS/EOJ/J4u will identify
       problematic transmitter reported by Mazzini OIF
       2024.449.02 !

                                                                                      TDECQ=1/2 of EECQ




                                                                       IEEE 802.3dJ Task Force                                                                                                                                           7

## Page 8

TECQ and Jitter Measurements

ran_3dj_04_2509 used an 8x100GBASE-DR1 LPO module plugged in to an MCB and driven from a
   pattern generator with jitter injection to determine if jitter is better metric than TECQ
    – TECQ at ~1.3 dB start having correlation with input SJ which is as expected given fairly open eye, see *
    – TECQ with low probability (1E-12) RJ is flat with increasing RJ as expected, see **
            • The main reason FRx was added to identify failing transmitter that may have low probability events
    – With combination of TDECQ and FRx not clear what problem output jitter tests (JRMS, EOJ03, and J4u03) are solving!





                                                                **         *





          Jitter/A. Ghiasi et al.                                                    IEEE 802.3dj Task Force                                                            8

## Page 9

Section III – Functional Receiver





Jitter/A. Ghiasi et al.                                                    IEEE 802.3dj Task Force                                                            9

## Page 10

FRX Definition

Following cole_3dj_01e_2507 proposal, Transmitter functional symbol error mask test
   were adopted 802.3dj
Due to concerns that functional RX ​hardware should not introduce intrinsic errors the
  VOA adjusted at +1.5 dB above the RxS sensitivity
     –  Given that FRx operating 1.5 dB above the sensitivity it may not do well discriminating between shades of gray but is very
          effective to identify bursts and high block errors!




         TX DUT                                                                   Functional receiver                              Sensitivity


                                                                                                                      Sensitivity
                                                                                            + test margin (1.5 dB)
                        VOA                      Per lane
                                                                                       RX OMA range of a                                          PMA
                                                                                                       compliant TX_DUT



                                                                             TP4
      TP1                                                                                            BER
PRBS31 or PRBS31Q                                                                                                                    floor



          Jitter/A. Ghiasi et al.                                                    IEEE 802.3dj Task Force                                                           10

## Page 11

Functional Receiver Mask

Production 200G-DR8 modules operated
   in loopback mode
   – SiPho Module with TECQ of 1.2 dB (DFE on)
   – EML Module tuned to have TECQ of 3.8 dB
      (DFE on)
Transmitter functional error histogram
   180.9.9
   – FRx operated at +1.5 above RxS
   – Pre-FEC BER=2.4E-5 with P=1
   – Use equation 180-27, 180-28, 180-29, and
     18—30 to calculate the VOA attenuation,
      see table on the next page
A compliant transmitter must meet the
  FRx mask in table 180-18




         Jitter/A. Ghiasi et al.                                                    IEEE 802.3dj Task Force                                                           11

## Page 12

Functional Receiver FRx Testing with 200G-DR8 Production Optics

Reference transmitter had TECQ of 1.2 dB then FRx was configured to operate +1.5 dB above RXs
    – For details see the table below

                                max(                                        actual                       estimated           ORx_RxS                     ORx       Test
    DR8                              OMA                                                                                  Test     VOA
             TECQ    TDECQ    TECQ,    margin                                                    @DUT                 _OMA   _margin
     Optics                                  dBm                                                                        _margin    _level
                              TDECQ)                              loss   MPI+DGD  DUT_CD      loss   MPI+DGD  DUT_CD   _TECQ                   dBm      _error

   Sipho Tx     1.2       n/a        1.2        1.5        1.7        0.0        0.0        0.0        0.0        0.0        0.0        -6.8        1.5        5.5        -3.8        0.0

   EML Tx      3.9       n/a        3.9        1.3        4.1        0.0        0.0        0.0        0.0        0.0        0.0        -4.3        1.5        5.7        -1.5        0.0


                        Test_margin_error = (ORx_OMA = Tx_DUT_OMA - Test_SMF_actual_loss - VOA_level) - (ORx_RxS@actual_TECQ + Test_SMF_actual_MPI+DGD+DUT_CD_penalty + Tx_margin + Test_margin)

Data courtesy of Fred Tang Broadcom  Sipho Tx                                            EML Tx


                                                                    ens       e
                                                                                                                                                                       ens       e
                                                                        deal
                                                                           e                                                                                           deal
                                                                        deal                                                                                                       e
                                                                              e                                                                                        deal
                                                                        deal                                                                                                                                                                            e

                                                                                                                                                                                      deal





         Jitter/A. Ghiasi et al.                                                    IEEE 802.3dj Task Force                                                           12

## Page 13

Transmitter functional symbol error test Setup-2nd set of Data


        Viavi ONE LabPro                                VOA                                                                  Viavi ONE LabPro
             TX                                                                RX DUT
                                                           1. Change attenuation until ORx pre-FEC = 2.4E-4 on RX DUT.
             Port 1                           2. Change VOA so to raise power by 1.5dB.                                   Port 2                                                           3.  Record pre-FEC BER and FEC errors bins histogram.
                                                           4.  Set VOA = 0dB (ORx is at BER floor, depending on the TX used).



 Viavi ONE LabPro used to test individual lanes of different 1.6T modules in 8x200G mode.
 Configured duplex mode with variable optical attenuation between the TX and the RX DUT lane.

 Checking RX DUT operation at ORx_RS@DUT_TECQ + Test_margin against all permutation of available TXs.
 Normalized to sensitivity @pre-FEC = 2.4E-4 + 1.5dB: despite this can be considered as worst-case scenario for Transmitter
 functional symbol error histogram test, the need to calibrate against TX TECQ is removed.

 Further test RX DUT tested at BER floor are here presented too





         Jitter/A. Ghiasi et al.                                                    IEEE 802.3dj Task Force                                                           13

## Page 14

Functional RX Results


                                                                                                 Across all test cases, two receivers were
                                                                                                     selected as reference ones.
                                                                                                               Left charts showing permutation against all
                                                                                                            available transmitters at
                                                                            ORx_RS@DUT_TECQ + Test_margin.

                                                                                                                            All transmitters DUT pass the TFSEH mask under
                                                                                                                     this worst-case conditions.
                                                                                            Longer observations are helpful to discriminate
                                                                                              lower probability trends.





                                                                             Same worst-cases transmitter cases are
                                                                                                               identified when measuring the ORx at BER floor
                                                                                                          (input OMA > 0 dBm) on the two functional
                                                                                                          receivers taken as reference .        TX impairment
                                                               TX impairment
                                                                                                               In case of BER floor, one can set a dedicated
                                                                                 mask (e.g. corresponding to 5E-8 BER) to
                                                                                                         further screen parts.

                                                                      Other transmitters showing
                                                                                            Data courtesy of Marco Mazzini, Cisco
                                                                                penalties at lower probability.



Jitter/A. Ghiasi et al.                                                    IEEE 802.3dj Task Force                                                           14

## Page 15

Section IV – Ailments and remedies





Jitter/A. Ghiasi et al.                                                    IEEE 802.3dj Task Force                                                           15

## Page 16

Pro and Cons of Various Methods to Supplement TDECQ

TDECQ is an average penalty using an ideal receiver and wasn’t designed to captured blo  ck
    error penalty!


Additional Test                                 Pro                                                    Cons

J3U/JRMS              Depending on the jitter frequency and probability may     Measurement redundant per Ghiasi and Anil Mehta (T11-2025-00114-
                                 identify a failing transmitter that TECQ may not          v000) results presented in FC, may result in additional yield loss, and
                                                                                 FRx is a direct measurement if there are any block errors

Phase noise           Can limit transmitter with an integrated high phase noise      Better than J3U/JRMS but this measurement is average and may not
measurement                               over a band                                                isolate transmitter with block errors

Overshoot/Peak to     TDECQ detector is ideal signal not penalized with increase      TDECQ can enhanced by incorporating Overshoot/PAR penalty if
Average Penalty        overshoot and reducing overshoot is a good option (TDECQ                       needed longer term
                                 with DFEdoesn’t rely on overshoot)

Limiting Weird Tap      Will address issue brought by chayeb_3dj_01_2505 which is    Will address this issue but another DSP may have a different weakness
settings                                 related to timing recovery

Adding DFE to        Make reference receiver more like actual receiver and shifts      May add burst errors for Bmax>0.35 and can make LPO/RTLR
TDECQ                                margin from RX to TX                                        implementations harder

Functional hardware    Catch block errors and to reduce HW receiver block errors    Can only catch growth block errors rather than quality of transmitter,
receiver FRx                contribution must operate 1-2 dB above sensitivity               may see different result with different  DSP’ P’s

CER TDECQ            Address Mazzini high jitter case and will provide CER TDECQ     To capture asynchronous effects and jitter requires real time scope
                                        instead of average TDECQ

                                                                          IEEE 802.3dJ Task Force   Jitter/A. Ghiasi et al.                                                                                                                          16

## Page 17

Key Issues and Optimum Solution
Some may have given up on TDECQ because some compliant transmitters may fail block BER
  and in some cases transmitters with higher TDECQ may have better block BER
   – TDECQ is doing what it should do but can be enhanced and any other test will have its own limitation
             •  Mazzini OIF 2024.449.02 raised issue is due to bandlimited transmit RJ that affect certain blocks unproportionally
             •  chayeb_3dj_01_2505 raised issue with weird tap settings affecting certain DSP Timing Recover (TR) but neither TDECQ or
                 jitter will address the issue but the combination limiting taps and FRx is the best solution
             •    TDECQ CQ doesn’t include any compression or Peak-to-Average Ratio (PAR) Penalty, ghiasi_3dj_04a_2507, effects and given
            overshoot driving TDECQ lower without considering penalty due to ADC clipping!

4 Key Issues Raised in   J3U/JRMS   Phase noise        Reduce         Limiting      Adding DFE       Hardware        CER TDECQ
DJ TF                          measurement     Overshoot     Weird Taps                      Functional RX

Mazzini Raised Issue     Maybe       Maybe         No          No          No               Yes         Yes (with real time
Passing TDECQ but                                                                                                           scope)
failing Block BER

Chayeb Raised Issue      No         No          No             Yes          No          Maybe           No
Passing TDECQ fail
block BER

TDECQ>3.4 dB has       No         No             Yes          No             Yes          Maybe           No
Better block BER

PAR/ADC clipping        No         No             Yes          No          No         Yes (if tested at        No
                                                                             Max Overshoot)

                                                                          IEEE 802.3dJ Task Force   Jitter/A. Ghiasi et al.                                                                                                                          17

## Page 18

Summary


Mazzini OIF 2024.449.02 showed due to bandlimited RJ later presented some of the same material
   in 802.3dj by ran_3dj_elec_01_240822 may result in block errors for compliant transmitters
    –  Block TDECQ (CER TDECQ) and Functional receiver were investigated to identify transmitters with potential
        block errors
             •  TF added Functional receiver FRx was added in Madrid to supplement TDECQ and address potential block errors
             • CER TDECQ improves TDECQ methodology by relating penalty to CER but may not address block errors
TDECQ as was shown by ghiasi_3dj_01a_2409 can capture J3U jitter and ran_3dj_04_2509 showed
   that SJ is captured also by TDECQ but low probability RJ is not captured by TDECQ
    – Ran uses FRx to identify block errors as function of increasing RJ
    –  This is exactly the reason FRx was added to supplement TDECQ
    – Adding jitter would be redundant measurement but inferior to direct block error measurement with FRx
           •  If we still believe a jitter test is required for optical transmitters let's not reinvent and instead consider
         SONET jitter generation that is proven
Unless it can be shown that the combination of TDECQ and FRx are insufficient to
   guarantee interoperability per comments 256, 257, 258, and 259 recommend removing
    jitter test from clause 180-183.


Jitter/A. Ghiasi et al.                                                    IEEE 802.3dJ Task Force                                                           18

## Page 19

Thank You!





                                                                      IEEE 802.3dJ Task ForceJitter/A. Ghiasi et al.                                                                                                                          19

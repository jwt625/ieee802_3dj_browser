# Considerations on an 800G-FR4 baseline

## Page 1

CONSIDERATIONS ON AN 800G-FR4
BASELINE





Roberto Rodes, Coherent

Maxim Kuschnerov, Huawei





                                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                       1
                                                                       Ethernet Task Force

## Page 2

SUPPORTERS



 John Johnson, Broadcom

 Mark Kimber, Semtech

 Mark Dudek, Marvell

 Rangchen (Ryan) Yu, SiFotonics

 Xiang Liu, Huawei

 Frank Chang, Source Photonics

 Vipul Bhatt, Coherent

 Ali Ghiasi, Ghiasi Quantum





                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            2
                                                                             Ethernet Task Force

## Page 3

INTRODUCTION



 This presentation introduces some consideration for 800G-FR4 PMD specs regarding:
     Reflections and TDECQ reference equalizer
    FEC and optical link budget gain

 It proposes few modifications to the previously presented baseline in welch_3dj_03a_2305





                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            3
                                                                             Ethernet Task Force

## Page 4

Key RF reflection locations
TDECQ AND RF REFLECTION LOCATIONS
                                                                                                    ~7-8UI @ 113.44 GBd
                                                                                                         ~1.6-1.9UI @ 26.5625 GBd
 TDECQ with 5-tap FFE was developed for 26GBd, where 5UI would cover      EML with integrated
 188ps. At 113.4375GBs this would correspond to 21UI.                              driver in DSP       DSP die                                                                                                                                                                                                 Ind     Cap               EML

                                                                                                                                                                                                                                                Carrier
 For every baudrate increase, margins are getting tighter, so we might need                                     PCB
                                                                                                                                                                                                                                       Optical bench
 to revisit previously overlooked analysis or suboptimal specs that were
 supported by higher margins
                                                                                                       ~6-7UI @ 113.44 GBd
 From 100G to 200G per lane, reflections are:                                                                ~1.4-1.6UI @ 26.5625 GBd                                                         EML with external •  > 2x UI farther away for the same physical distance                                                                                              driver
                                                                                                                    DSP die               Driver •  higher as signal transitions are faster                                                                                                                                                                                                           Ind   Cap           EML
 Rx DSPs include long enough FFE to deal with these reflections.                                                                                                                           Carrier
                                                                                                                               PCB

                                                                                                                                                                                                                                         Optical bench
 Each Tx technology/architecture has different requirements in terms of
 reference equalizer length
 •  EML-based Tx are more prone to suffer reflection due to the higher
    return loss in single ended EMLs                                  DFB-MZ or SiPh MZM
                                                                                                                         DSP die •  DFB-MZ and SiPh MZM both have good return loss and could be have
    shorter distance reducing the severity and distance of reflections                                                                           DFB-MZ or SIPh                                                                                                                               PCB                                                                                                                                                                                                                                                 Carrier
                                                                                                                                                                                                                                         Optical bench
 To write specs that enable wider range of Tx technologies, we should
 consider updating TDECQ reference equalizer accordingly

                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            4
                                                                             Ethernet Task Force

## Page 5

TECQ VS REFERENCE EQUALIZER LENGTH                     Case of EML with integrated driver in DSP
                                                                                                     ~7-8UI @ 113.44 GBd

                                                                                                                       DSP die                                                                                                                                                                                                 Ind     Cap               EML
  Simulation analysis on reference equalizer length requires 3D EM simulations of                                                                                                                                                                                                                                               Carrier
                                                                                                                             PCB
  interconnects and circuit models of driver and EML
                                                                                                                                                                                                                                       Optical bench

 Rx equalizer tap coefficients are significant up to postcursor #15, corresponding to                                                                                                                  Simulation on EML-based 800G-FR4 module @
 round trip from DSP to EML.                                                                         113.4375GBd and BER = 3.5e-3

  Shorter length on the reference equalizer FFE results on higher residual ISI, and
  therefore higher TDECQ

 Beyond 19 -tap FFE, TDECQ value plateaus





                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            5
                                                                             Ethernet Task Force

## Page 6

TECQ VS REFERENCE EQUALIZER LENGTH


                                                                          Measured TDECQ on EML-based 800G-FR4
                                                                             module @ 106.25GBd and BER = 3.5e-3
  Experimental TECQ measurement show similar trend when sweeping
  reference equalizer length.

  Notice that the PMD is running at 106.25GBd. When running at
  113.4375GBd the FFE length required would correspond to ~7% longer
   for the same round-trip reflection.

  Propose to use 17-tap FFE on reference equalizer baseline





                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            6
                                                                             Ethernet Task Force

## Page 7

REFERENCE EQUALIZER LENGTH IMPLICATIONS ON TX+RX

 The next four slides try to explain why:
 More taps in reference receiver does not mean less taps are available for Rx path equalization.
 There is no split in the Rx DSP taps on what is used to equalize Tx and Rx.
 The Rx DSP will equalize the combined response. ‘Near’ and ‘far’ taps are available to equalize both Tx and Rx channels.
 Shorter TDECQ reference equalizer is not an effective way to protect the Rx.

Example:

 Tx:
 5% reflection at 9,10 and 12UI
                                                                               reflections


                                                        Conv                           Combined reflections

  Rx:
 10% reflections at 10UI

                                                                              reflection
                                                                                                                                 Negligible second order reflections




                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                             7
                                                                             Ethernet Task Force

## Page 8

EXAMPLE: TDECQ FFE LENGTH ON TX

Small reflections when not equalized will generate
   residual ISI that can rapidly degrade TDECQ
Small values in Rx FFE are enough to greatly reduce the
   penalty





                                         reflections                                                Taps equalizing
                                                                                                      reflections




        17-tap TDECQ can equalize the signal by using postcursors 9,10 and 12
        11-tap TDECQ cannot equalize these reflections and would reject this transmitter
       Is the shorter reference equalizer protecting the Rx?
        If the Rx has another reflection, can I still use those ‘far’ taps for Rx?

                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            8
                                                                            Ethernet Task Force

## Page 9

EXAMPLE: TDECQ FFE LENGTH ON TX+RX
Do we need to save the FFE taps for the Rx? Can the Rx equalize both Tx and Rx at the same time?
This slide simulates Rx performance with the Tx from previous slide, and compare with the same Tx without reflection


 Case1:                                                      Case2:
 Tx with reflections                          Tx without reflections
 Rx with reflections                        Rx with reflections





               Combined
                    reflections                           Taps equalizing Tx+Rx
                                                                                                            Only Rx reflections
                                                                 reflections





Minimal difference on Rx Sensitivity from Tx reflections. Rx reflections get equalized even though Tx has similar
   reflections
We could limit the absolute value of ‘far’ taps on TDECQ (i.e. <10%) to ensure negligible second-order reflections
  (10%*10% = 1%), and a minimum tap weight available for the Rx channel

                                                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                             9
                                                                             Ethernet Task Force

## Page 10

PROBLEM OF SHORTER TDECQ FFE: TX MISCLASSIFICATION

Example of Tx misclassifications using
two transmitters with same TECQ:      Tx TECQ 11-tap FFE            Rx 17-tap FFE             Tx TECQ 17-tap FFE


        Tx1:
          •  No reflection
          •  ~3dB more noise than Tx2





        Tx2: (same than previous slide)
          •  5% reflections at 9,10&12UI
          •  Low Noise




   17-tap TDECQ better predicts the impact of Tx1 and Tx2 in Rx Sensitivity
   11-tap TDECQ could reject Tx2 which causes no harm on Rx, while passing Tx1 which causes higher sensitivity penalty
   Shorter FFE TDECQ will either overreject good Txs (such as Tx2), or underreject bad Txs (such as Tx1)

                                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            10
                                                                              Ethernet Task Force

## Page 11

FEC AND RX SENSITIVITY CONSIDERATIONS

 Theoretical BER for a PAM4 signal assuming uniform noise, ISI-free Tx
 with equal level spacing can be described by:

        3    𝑄                                                       200G Rx
  𝐵𝐸𝑅=   erfc
        8      2
   where
               𝐼1 −𝐼0
    𝑄=
           𝜎1 + 𝜎0                                                 100G Rx

 The equation can be used to analyze impact of BER and Rx noise on
 Rx sensitivity

 Total Rx input referred noise of 200G is expected to be ~2x of 100G.
 This is due to:
 ~1.4x with the same IRN density and just doubling the BW
 ~1.4x from higher IRN density to achieve higher BW TIA
 This results on ~3 dB optical penalty, assuming same responsivity.

 Moving from 2.4e-4 (KP4) to ~3.5e-3 (KP4+SFEC) results in ~ 1.1dB
 higher optical link budget, reducing some of the burden of doubling
 the speed.                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                           11
                                                                             Ethernet Task Force

## Page 12

FEC AND RX SENSITIVITY CONSIDERATIONS


                                                                                 1.4dB
 On a realistic optical link, the shallower waterfall makes
  the optical link power budget gain from 2.4e-4 to 3.5e-3
  larger than theoretical 1.1dB.

 On the other hand, overhead reduces gain by ~0.3dB at
  BER 3.5e-3                                                               1.1dB

  Overall, the total expected gain in link power budget
  from using concatenated FEC is ~1.4dB

  This is in line with results presented in
  parthasarathy_3dj_01_2303

  The results differ from welch_3dj_01a_230206 that
  showed negligible FEC gain





                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                           12
                                                                             Ethernet Task Force

## Page 13

TX BASELINE PROPOSAL

                                                        welch_3dj_02_2305

Building from option B on
welch_3dj_02_2305:



TDECQmax:
3.4dB until there is evidence that it needs
to be reduced.

Reference equalizer:                                                   1.4dB <= TDECQ <= 3.4dB          -0.2
                                                                                                                                   3.4
Suggest baseline with 17tap                                                                                              3.4





                                                        FFE17                                               7e-3



                                                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            13
                                                                             Ethernet Task Force

## Page 14

RX BASELINE PROPOSAL

                                                        welch_3dj_02_2305

Building from option B on
welch_3dj_02_2305:

SECQmax:
3.4dB until there is evidence that it needs
to be reduced.

Reference equalizer for SECQ:
Suggest baseline with 17tap                                                                                              3.2
                                                                         1.4dB <= TDECQ <= 3.4dB
                                                                                                                                             -1.2

                                                                                                                                   3.4

                                                        FFE17                                               7e-3





                                                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            14
                                                                             Ethernet Task Force

## Page 15

POWER BUDGET COMPARISON OF PROPOSALS





                      In general, the power budget spec proposals are similar:
              WelchB has lower TDECQ compared to the other two
           Mi has lower Rx Nominal sensitivity compared to the other two

                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                           15
                                                                             Ethernet Task Force

## Page 16

CONCLUSIONS


 Propose reference equalizer with 17-tap FFE to enable a wider range of transmitter implementation
    Shorter equalizer will unnecessarily overreject transmitter
    Small unequalized reflections can cause large TDECQ degradation
     Introducing tap weight limits in reference equalizer could enable longer FFE TDECQs while allowing only limited
         reflection equalization on TDECQ

 More Rx data is required to better estimate TDECQmax. The proposal is to maintain the same 3.4dB used in 100G/lane
   and revise this number based on Rx measurements evidence.

 Inner Code provides ~1.4dB extra optical link including overhead based on simulations

 Propose the following changes on baseline in welch_3dj_02_2305
    TDECQ max = 3.4 dB
     Reference equalizer: 17-tap FFE





                                                             IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                           16
                                                                             Ethernet Task Force

## Page 17

Thank you





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   17
                                                                   Ethernet Task Force

## Page 18

APPENDIX: SECONDARY PROBLEM OF SHORTER TDECQ FFE: RX MISCLASSIFICATION

   This example shows SRS testing of the same Rx from previous slide, plus an additional Rx with high noise
   Both Txs in slide#9 are valid SRS test sources when using 11-tap SECQ (SECQmax = 3.4dB).

           Testing SRS with Tx2 based on 11-tap SECQ                          Performance in the field facing Tx1


                             Rx1:
                                     •  17-tap FFE
                                                                                                   Tx1 (same than previous slide)Tx2 (same than previous slide)      •  Low Noise





                            Rx2:
                                     •  17-tap FFE
                                     •  High Noise



   11-tap SECQ will pass SRS test for both, Rx1 and high-noise Rx2
  When Rx2 faces Tx1 in the field, it will have poorer performance and compromise the link
   Shorter FFE SECQ could allow for bad receivers, such as Rx2, to pass the SRS test, which will fail in the field
                                                               IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                            18
                                                                              Ethernet Task Force

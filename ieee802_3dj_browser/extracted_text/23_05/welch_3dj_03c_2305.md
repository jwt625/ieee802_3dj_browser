# FEC Inner Code Bypass Options for 200G/L IMDD Optics

## Page 1

FEC Inner Code Bypass Options
    for 200G/L IMDD Optics

                        Brian Welch (Cisco)

                         Zvi Rechtman (Nvidia)
                          Piers Dawe (Nvidia)

## Page 2

Supporters

• Bill Simms (Nvidia)                    • Sridhar Ramesh (Maxlinear)
• Vishnu Balan (Nvidia)                • Mike Li (Intel)
• Vasu Parthasarathy (Broadcom)     • Lenin Patra (Marvell)
• John Calvin (Keysight)                • Jamal Riani (Marvell)
• Rob Stone (Meta)                     • Roberto Rodes (Coherent)†
• Yan Zhuangyan (Huawei)             • Vipul Bhatt (Coherent)†
• Leon Bruckman (Huawei)            • Ryan Yu (Sifotonics)
• Mark Gustlin (Cisco)                  • Jamie Gaudette (Microsoft)
• Adee Ran (Cisco)                      • Phil Sun (Credo)

                                                                † Indicates support for DR reaches only
                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    2
                                                                   Ethernet Task Force

## Page 3

Overview

• In the March 802.3dj task force meeting, a motion was approved to
 adopt an inner code as part of the FEC approach for 200G/L IMDD
  optics
    • https://www.ieee802.org/3/dj/public/23_03/motions_3dfdj_2303.pdf (page
     19)

• This proposal even with bypassing the convolutional interleaver yields
 longer latency than desired for AI/ML applications.

• An alternate proposal is presented to enable inner-FEC bypass as an
 option for latency sensitive applications.



                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    3
                                                                   Ethernet Task Force

## Page 4

Motivations


• Inner-code FEC proposals with the 12-way convolutional interleaver add up to 280ns of latency per link/hop,
  with breakout applications (which tend to be shortest reach) the most impacted.
       •  brown_3dj_optx_01b_230413.pdf
       •  This is the equivalent of approximately 60m of single mode fiber.
       •  Approximately 7% additional overhead for 1.2 decades of BER improvement

• Inner-code FEC has little gain to give up (to optimize latency), given the high overhead requirement
       •  CI bypass options will degrade the coding gain, but still adds ~23 nsec latency

•  Flexibility to bypass the Inner Code FEC will enable DC operators to run the 200G/L link with end-to-end KP
  FEC for Low Latency application.
       •  Also, likely to reduce module/system power consumption

• CPO/NPO/Linear optics architectures may not have DSP as part of the optical transceiver, and as such may
  not have FEC inner-code available.
       •  The possibility of relocating the inner code to the host may exist, however that would result in higher line rates over the AUI
       and likely degrade soft decision performance. Would also require customized host silicon.




                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    4
                                                                   Ethernet Task Force

## Page 5

2024-2028 From LightCounting March 2023 (with permission).
                                                                                                             2029-2030 Extrapolated based on 400GE

   Motivations

                                                        800G/1.6T/3.2T Volume Projections

32,000,000                                                                                                                                                                                       100.0%

                                            Over 95% of 200G/L volume                                                         90.0%
                                               expected to come ≥ 2027
                                                                                                                                                                                                 80.0%

24,000,000

                                                                                                                                                                                                 70.0%

                                                       Optical components expected to                                                                             (%)
                                                                                                                                                                                                 60.0%
                                            be better in 2027+                                                                                                                                                                                                                       Volume
16,000,000                                                                                                                                                                                        50.0%Volume/Year
                                                                                                                                                                                                 40.0%                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     Cumulative
    We should enable adoption here (inner-code)   While also optimizing adoption here (bypass)
                                                                                                                                                                                                 30.0%
       Less than 5% of 200G/L volume 8,000,000
       expected to come ≤ 2026                                                                                                                                           20.0%



                                                                                                                                                                                                 10.0%                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   Extrapolated                                                                                       Extrapolated
            -                                                                                                                                                                                          0.0%
                      2024                     2025                     2026                     2027                     2028                     2029                     2030

                                                              IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                             5
                                                                             Ethernet Task Force

## Page 6

Technical Feasibility

• Numerous Contributions (from different contributors) have demonstrated
  technical feasibility of 200G links based on RS(544,514) FEC.
     • https://www.ieee802.org/3/df/public/22_10/22_1005/simms_3df_01_221005.pdf
     • https://www.ieee802.org/3/df/public/22_10/22_1011/welch_3df_01a_221011.pdf
     • https://www.ieee802.org/3/dj/public/23_01/23_0206/li_3dj_01a_230206.pdf
     • https://www.ieee802.org/3/dj/public/23_03/parthasarathy_3dj_01_2303.pdf


• FEC consensus presentation at last meeting proposed using RS(544,514) for
  all single wavelength PMD types:
     • https://www.ieee802.org/3/dj/public/23_03/patra_3dj_01b_2303.pdf




                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    6
                                                                   Ethernet Task Force

## Page 7

Option 1: Auto-Detect

• Proposal: Make the use of the inner code a transmitter optimization
  function, such that transmitters with better performance do not need to
  enable it.
     • (Minimally) Different optical specs for each mode of operation

• The receiver would need to accommodate both operating modes
  (with/without inner code), however many options exist to do so.
     • Rate detect: Clock recovery subsystem determines FEC mode based on what rate it
      locks to.
     • Data detect: Optical receiver looks for Hamming codewords and bypasses FEC if not
      present.
     • Receivers must support RS544 and RS544+Inner Code mode, with affiliated specs.




                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    7
                                                                   Ethernet Task Force

## Page 8

Option 1: Auto-Detect



 Host                   Optical Transmitter                        Optical Receiver                  Host


                                                                                                                PMA        PMA                                                              PMD       PMD          PMA        PMA                 Select                                   Select                                                                                                                                                             Detect        Select                                Select                                                                            FEC_i                                                                                                       FEC_i                                                                                    PMA_i                                                                                       PMA_i


  MGMT    MGMT                      MGMT                   MGMT


Optical transmitter chooses inner-FEC mode (with           Optical receiver detects inner-FEC mode (with host
            host override function)                                       override function)





                                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                      8
                                                                     Ethernet Task Force

## Page 9

Option 2: Auto-Negotiation


• Leverage the BASE-R Negotiating concept to bypass the inner-FEC.
• Optimize host2host link performance including both AUI(s) and PMD errors.
• A path to negotiate additional capabilities (e.g. 12-way Convolutional Interleaver bypass/enable)
• There are several options for AN, this contribution focus on performing AN within PCSs
• Note 1: Margin determination for auto-negotiation can be determined at the host discretion (ie, if host has
   specific requirements due to link aging)
• Note 2: Forced host control via management interface also an option for networks where both sides of the
   link are under common management.





                         AN                                                                                     AN

                                                     Medium                                                                                                                PMD        PMA        AUI        PMA        PCS         RS        MII       PCS        PMA       AUI        PMA        PMD                                                                                                                                                                      MII     RS       MAC  MAC





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                    9
                                                                   Ethernet Task Force

## Page 10

Precedent

• 802.3 has a long history of allowing performance dependent tradeoffs
  for optical transmitters:
    • Ex: OMA vs. TDECQ

• 802.3 also has precedent for allowing different FEC types for the same
 PMD spec:
    • Ex: 10GBASE-KR, 25GBASE-KR/CR





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   10
                                                                   Ethernet Task Force

## Page 11

Summary

• The use of an inner-code for 200G/L adds considerable latency to an optical
  link/network

• Inner-code bypass can be easily supported using existing Ethernet
  techniques (auto-detect and/or auto-negotiation)
     • The proposal is not to remove the inner-code, but to supplement with a bypass
     mode.
     • Technical feasibility has been demonstrated through prior task force contributions.

• Note: Inner code bypass option also likely to have meaningful power
  benefits.




                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   11
                                                                   Ethernet Task Force

## Page 12

Thank You

## Page 13

Technical Feasibility
                                                                                Welch_3df_01a_221011

                     Simms_3df_01_221005





                                                                                    parthasarathy_3dj_01_2303

                  Li_3dj_01a_230202





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                   13
                                                                   Ethernet Task Force

## Page 14

AN between PCSs



                        AN                                                                                     AN

                                                    Medium                                                                                                                PMD        PMA        AUI        PMA        PCS        RS        MII       PCS        PMA       AUI        PMA        PMD                                                                                                                                                                     MII     RS       MAC MAC



• Similar concept as in Clause 37
     • Define 64/66 ordered set which carries AN information.
     • Clause 73 Paged structure with the same handshake variables as in clause 73 (Ack, Next-Page etc.)
• Leverage existing PCSs (Clause 119, 172 and 1.6T PCS) and Clause 73 state machines.
     • Potential for short definition process.
• No implications to traditional Module’s sub-layering (PMA/PMD)
• AN pages protected by KP4 FEC and leverages 64/66 encoding - very reliable!
• Require MDIO register/interference primitive to bypass (or enable) inner-FEC





May 2023                                                          IEEE P802.3dj task force                                                       14

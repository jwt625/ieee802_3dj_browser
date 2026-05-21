# Towards a 200G/lane Backplane Objective – An Update

## Page 1

Towards a 200G/lane Backplane Objective – An Update

                            Kent Lusted, Intel
                        Howard Heck, Intel
                             Rich Mellitz, Samtec
                      Tom Palkert, Samtec
                             Jim Weaver, Arista
                             Jason Chan, Arista
                           Nathan Tracy, TE
                      Megha Shanbag, TE
                     Sam Kocsis, Amphenol
                           Priyank Shukla, Synopsys
                         Matt Brown, Huawei
                           March 2023

                                                       v01a

                                                                                                                                                        1

## Page 2

Introduction

• This contribution proposes a form for a set of backplane PHY
  objectives
• Intend to have a straw poll to measure support for the direction
  – No motion to adopt at this meeting





                                                                                                                                                           2

## Page 3

Adopted Physical Layer Objectives
                                           This Presentation’s Focus



                                                                                                                                  Leverage existing or work-in-progress
                                                                                                                    100 Gb/s per lane (e.g. 3cu, 3ck, 3db) to
                                                                                                                                                 higher lane counts


                                                                                                                             Develop 200 Gb/s per lane electrical
                                                                                                                                                    signaling for 1/2/4/8 lane variants of AUIs
                                                                                                                           and electrical PMDs


                                                                                                                            Develop 200 Gb/s per optical fiber for
                                                                                                                                 1/2/4/8 fiber based optical PMDs and 4
                                                                                                                         lambda WDM optical PMD


                                                                                                                                                 Potential for either direct detect and / or
                                                                                                                                     coherent signaling technology

                       Making it all work together
                                                                                                        https://www.ieee802.org/3/B400G/public/21_1028/B400G_overview_c_211028.pdf

                                               Doc #xxxxx                                                                                  3
                                                                                                                                                                3

## Page 4

Background

•  Initial thoughts on 200G/lane Backplane Objectives were provided in a
  January 2023 contribution
   – https://www.ieee802.org/3/dj/public/23_01/23_0116/lusted_3dj_01a_230116.pdf
• Strong support per Straw Poll #1
• Feedback received included:
   – Confusion between objective
     and specification details
         • “Die-die” reference
         • Package aspects
   – Clarify the difference from
     high loss AUIs
   – Request for channels to study
                                                                                                  https://www.ieee802.org/3/dj/public/23_01/motions_3dfdj_a_2301.pdf

                                                                                                                                                           4

## Page 5

Objective form

• We propose to reshape the backplane objective format to be inclusive of the
  package structures. In other words, “die-to-die” insertion loss
   – Test points and compliance methods would be a subject for baseline proposals

Add a one-lane 200 GbE, a two-lane 400 GbE, a four-lane 800 GbE, and an eight-lane 1.6
TbE backplane objective of the form:
   – “Define a physical layer specification that supports [n*200] Gb/s operation over [n] lanes over
       electrical backplanes supporting a die-to-die insertion loss ≤ X dB at 53.125 GHz”


                                                   Agree upon “X” later




                                                                                                                                                           5

## Page 6

Insertion Loss Allocation

• Having a die-to-die insertion loss objective does not contradict the
   ability, need or intention to budget
• Die-to-die budget consists of the following elements:
  – Transmit Package
  – Transmit board/line card
  – Backplane
  – Receiver side board/line card
  – Receiver side package
• The budget of each element is a tradeoff amongst the other elements
  – This can be addressed in a baseline proposal
                                                                                    Slide courtesy of Liav Ben-Artsi

                                                                                                                                                           6

## Page 7

Specification form

• The test points (e.g. TP0 to TP5) could be defined like the transmitter and receiver
   characteristics and compliance methodologies in IEEE Std. 802.3ck-2022 Clause 163
   – This would be a subject for the baseline proposal candidate specification
   – The baseline might consider test points at the die



                              “die-to-die” insertion loss objective




                          “TP0 to TP5” specification

                                                                                                                                                           7

## Page 8

Some differences from a AUI C2C

• PMDs are architecturally different from an AUI, even if all electrical specifications are
  the same
• Needs Cl 73 Auto-negotiation
• Needs in-band PMD control function (“link training”)
   – Link performance optimization with a partner “outside the box” (i.e. not under the same
     management domain)
   – AUI C2C has a choice of in-band or out-of-band “link training”
•  Potentially higher IL target
   – May make use of higher complexity reference receiver
   – Exact IL number subject to discussion later, potentially coupled to passive copper cable
•  Likely different BER target
   – AUI BER targets are typically lower than PMD BER targets
   – AUI BER targets are not yet adopted
            Much is dependent on what happens with AUIs

                                                                                                                                                           8

## Page 9

Stack Comparison





AUI



                                             AN73
                                Backplane PMD
                         & Medium





                                                                                                                                                                9

## Page 10

More Channels Available for Study

• Since January 2023, individuals created more backplane channels for study
• Channels and supporting material are available on the Task Force “Tools
  and Channels” website
   – (https://www.ieee802.org/3/df/public/tools/index.html)
• Summaries were provided on the next slides for reference
   – Questions about the channels should be directed to the email reflector or the
     channel contributor(s)
   – Detailed review planned for future electrical ad hoc meetings
• These channels can help determine the value of the insertion loss target
  “X” in the objectives and help to form the baseline proposals



                                                                                                                                                          10

## Page 11

Backplane Channel Summaries (1/4)

•  TP0 to TP5
   insertion losses
   range from
   23.5dB to
   27.7dB in five
   different model
   variants





          Jim Weaver, Jason Chan                 Contribution: https://www.ieee802.org/3/dj/public/23_03/weaver_3dj_01_2303.pdf
                                                         Channels: https://www.ieee802.org/3/df/public/tools/KR/weaver_3dj_02_2303.zip                                                                                                                                                          11

## Page 12

Backplane Channel Summaries(2/4)

•  27 channels
    –  16.2 dB to
       33.8 dB @
       53.125 GHz
    – Two flavors
        of crosstalk





                                                                   Contribution: https://www.ieee802.org/3/dj/public/23_03/mellitz_3dj_01_2303.pdf
          Rich Mellitz, Brandon Gore                Channels: https://www.ieee802.org/3/df/public/tools/KR/mellitz_3dj_02_2303.zip                                                                                                                                                          12                                                                            https://www.ieee802.org/3/df/public/tools/KR/mellitz_3dj_03_2303.zip

## Page 13

Backplane Channel Summaries (3/4)

•  25 channels
    –  7.7 dB and
      29 dB @
       53.125 GHz
    –  Crosstalk
       not available
        yet





          Rich Mellitz, Brandon Gore                    Contribution: https://www.ieee802.org/3/dj/public/23_03/mellitz_3dj_01_2303.pdf                                                                                                                                                          13                                                            Channels: https://www.ieee802.org/3/dj/public/tools/c2c/mellitz_3dj_04_2303.zip

## Page 14

Backplane Channel Summaries (4/4)

•  Both PCB right
   angle and
   cabled
   connector
   versions
•  2.7 dB and
  7 dB loss host
   traces





         Nathan Tracy, Megha Shanbhag                       Contribution: https://www.ieee802.org/3/dj/public/23_03/tracy_3dj_01_2303.pdf                                                                                                                                                          14                                                                     Channels: https://www.ieee802.org/3/df/public/tools/KR/tracy_3dj_02_2303.zip

## Page 15

Nomenclature

• Once the objectives are adopted, nomenclature is needed for these
  PHY types
• We propose to use: 200GBASE-KR1, 400GBASE-KR2, 800GBASE-KR4,
  1.6TBASE-KR8





                                                                                                                                                          15

## Page 16

Summary

•  This contribution is trying to get an agreement on the objective form for backplane PHYs
   – The insertion loss target “X” is the subject of a future contribution
   – Other items, such as test point definitions and allocation of the budget, is a subject for baseline
      proposals
• The PMDs are distinct from AUI C2C in various ways
• More channels are available on the TF website
•  Various physical instantiations of backplanes have been illustrated

Next Steps
•  Provide analysis of the channels
•  Agree on a value for insertion loss target “X” in the objectives
•  Adopt the objectives
•  Develop and adopt baseline proposals




                                                                                                                                                          16

## Page 17

THANKS!





                                                                                                                                                     17

## Page 18

Proposed Straw Poll

•  I would support adopting a one-lane 200 GbE, a two-lane 400 GbE, a
  four-lane 800 GbE, and an eight-lane 1.6 TbE backplane objective of
  the form:
  – “Define a physical layer specification that supports [n*200] Gb/s operation
     over [n] lanes over electrical backplanes supporting a die-to-die insertion loss
    ≤ X dB at 53.125 GHz”
• Y:   , N:  , NMI:, A:





                                                                                                                                                          18

## Page 19

APPENDIX





                                                                                                                                                     19

## Page 20

Objectives as documented in P802.3ck

• Define a [n-lane, 100G/lane] PHY for operation over twin-axial copper
  cables with lengths up to at least 2 meters

• Define a [n-lane, 100G/lane] PHY for operation over electrical
  backplanes supporting an insertion loss ≤ 28dB at 26.56GHz





                                                                                                                                                          20

# 200G/lane AUI BER Allocation for Type 1 and Type 2 PHYs

## Page 1

200G/lane AUI BER Allocation
  for Type 1 and Type 2 PHYs


                Kent Lusted, Intel Corporation
               Matt Brown, Alphawave Semi





                                                                                        v1p0


                                                  IEEE P802.3dj Task Force, September 2023                                                     1

## Page 2

Supporters and Contributors


Supporters:                         Contributors:
●Adee Ran, Cisco             ●Tobey P.-R. Li, MediaTek
                          ●John D’Ambrosia, FutureWei,
                              US Subsidiary of Huawei
                         ●Mike Dudek, Marvell
                              ●Ali Ghiasi, Ghiasi Quantum /
                                     Marvell
                               ●Piers Dawe, NVIDIA





                                                                                                                                     2

## Page 3

Introduction


          •  In July 2023, the 3dj Task Force
       adopted a DER_0 value of 2.67E-5
        for the AUIs within a PHY

          •  This contribution will focus on
       the allocation of BER for AUIs
        inside a Type 1 or Type 2 PHY (not
        part of an extender sublayer)
                 •  AUIs are optional instantiations

          •  Note: “BER” is loosely used in
         this contribution to represent
      “random BER” and recognize
                                                                                                      https://www.ieee802.org/3/dj/public/23_07/motions_3cwdfdj_2307.pdf       there is much discussion on the
        topic




PHY/FEC types defined in https://www.ieee802.org/3/dj/public/23_03/brown_3dj_01a_2303.pdf

                                                                   IEEE P802.3dj Task Force, September 2023                                                 3

## Page 4

Current status

The allocation of the DER_0 between the AUI C2M vs. AUI C2C is
currently not adopted
Presentations on the topic include:
 ●  https://www.ieee802.org/3/dj/public/23_07/ran_3dj_01a_2307.pdf
 ●  https://www.ieee802.org/3/dj/public/23_07/ghiasi_3dj_02a_2307.pdf
 ●  https://www.ieee802.org/3/dj/public/adhoc/electrical/23_0817/ran_3dj_01_230817.pdf
 ●  https://www.ieee802.org/3/dj/public/adhoc/electrical/23_0622/lit_3dj_elec_01_230622.pdf
 ●  https://www.ieee802.org/3/dj/public/adhoc/electrical/23_0622/ghiasi_3dj_02_2309.pdf
 ●  https://www.ieee802.org/3/dj/public/adhoc/electrical/23_0622/lusted_3dj_02_2309.pdf
Explicit allocation of DER_0 is needed to progress towards AUI C2M and
AUI C2C baseline proposals





                                                           IEEE P802.3dj Task Force, September 2023                                                 4

## Page 5

Link Diagram Reference - BER


                        Type 1                                                                  PMA  PMD                                    PMD  PMA
 Note: IC assumed to
 be a retimer/CDR
 (no FEC term/regen)
                        Type 2                                                               PMA    FEC_I  PMA  PMD                    PMD  PMA    FEC_I  PMA


                    AUIC2C              AUIC2M                                                AUIC2M               AUIC2C
MAC  PCS               IC           Module             Module               IC            PCS  MAC


                                                            BERPMD
                   BERC2C             BERC2M                                              BERC2M              BERC2C

                            BERHOST                                BERModule-module                             BERHOST


                                                                  BERP2P

                                                              The model above was provided for illustrative purposes to enable discussion. No formal budget has been adopted.

                                                              IEEE P802.3dj Task Force, September 2023                                                 5

## Page 6

Link Diagram Reference Using DER_0


                                         Will use DER_0 to avoid “BER”
                                 term conundrum
                              DER_0 total was set by a motion
                              DER_0 needed for COM analysis
                       AUIC2C              AUIC2M
 MAC  PCS               IC           Module



                   DER_0C2C          DER_0C2M


                            DER_0HOST
                               2.67E-5




                                                                 The model above was provided for illustrative purposes to enable discussion. No formal budget has been adopted.
Note: AUIs inside Type 1 and Type 2 PHYs

                                                                 IEEE P802.3dj Task Force, September 2023                                                 6

## Page 7

Common AUI Use Case Examples - FPP




                                                                          connector
                       AUIC2C MAC  PCS                             IC                                   Host IC “Retimer” to passive copper cable

                             AUIC2M
 MAC  PCS                        Module                            No IC “Retimer” to Module


                       AUIC2C              AUIC2M
 MAC  PCS               IC           Module                                   Host IC “Retimer” to Module





                                                                 The model above was provided for illustrative purposes to enable discussion. No formal budget has been adopted.
Note: AUIs inside Type 1 and Type 2 PHYs

                                                                 IEEE P802.3dj Task Force, September 2023                                                 7

## Page 8

Two Choices for DER_0 Allocation of C2M


Choice A: “always a single value”
Choice B: “one of two values”





                                                                                                    https://www.ieee802.org/3/dj/public/adhoc/electrical/23_0817/ran_3dj_01_230817.pdf




                                                                                                                                     8

## Page 9

A1: “always a single value” - 50/50




                                                                          connector
                       AUIC2C MAC  PCS                              Divide the allocation equally                             IC
                   1.33E-5                                between C2M and C2C (50%/50%)
                             AUIC2MAUIC2M
 MAC  PCS                        Module      Allocation never changes                              1.33E-5
                                     Favors simplicity over DER_0
                       AUIC2CAUIC2C              AUIC2MAUIC2M
 MAC  PCS                             IC                                  Module     budget                   1.33E-5                                       1.33E-5


                   DER_0C2C          DER_0C2M


                            DER_0HOST
                               2.67E-5




                                                                 The model above was provided for illustrative purposes to enable discussion. No formal budget has been adopted.
Note: AUIs inside Type 1 and Type 2 PHYs

                                                                 IEEE P802.3dj Task Force, September 2023                                                 9

## Page 10

A2: “always a single value” - X/Y




                                                                          connector
                       AUIC2C MAC  PCS                              Divide the allocation with ratio                             IC
                     xE-5                    TBD between C2M (Y) and C2C (x)
                             AUIC2MAUIC2M
 MAC  PCS                        Module        x+y = 2.67 and x != y and x < y                              yE-5
                                        Allocation never changes
                       AUIC2CAUIC2C              AUIC2MAUIC2M
 MAC  PCS               IC           Module
                   xE-5                 yE-5                                     Favors simplicity over DER_0
                                  budget
                   DER_0C2C          DER_0C2M


                            DER_0HOST
                               2.67E-5




                                                                 The model above was provided for illustrative purposes to enable discussion. No formal budget has been adopted.
Note: AUIs inside Type 1 and Type 2 PHYs

                                                                 IEEE P802.3dj Task Force, September 2023                                                10

## Page 11

B1: “one of two values” - 50/50




                                                                          connector
                       AUIC2C MAC  PCS                              Divide the allocation between                             IC
                    2.67E-5                          C2M and C2C:
                             AUIC2MAUIC2M
 MAC  PCS                        Module                   •  If host has only one AUI ,                            2.67E-5
                                   DER_0 = 2.67E-5
                       AUIC2CAUIC2C              AUIC2MAUIC2M                                                                               •  If two has two AUIs (e.g. MAC  PCS               IC           Module
                   1.33E-5              1.33E-5
                              C2M and C2C), each AUI is
                                              allocated a DER_0 = 1.33E-5                   DER_0C2C          DER_0C2M
                                     Favors DER_0 budget over
                            DER_0HOST                    simplicity
                               2.67E-5




                                                                 The model above was provided for illustrative purposes to enable discussion. No formal budget has been adopted.
Note: AUIs inside Type 1 and Type 2 PHYs

                                                                 IEEE P802.3dj Task Force, September 2023                                                11

## Page 12

B2: “one of two values” - X/Y




                                                                          connector
                       AUIC2C                        Divide the allocation between MAC  PCS
                             IC             C2M and C2C:                   2.67E-5
                                                                               •  If host has only one AUI ,                             AUIC2MAUIC2M
 MAC  PCS                                  Module          DER_0 = 2.67E-5                            2.67E-5
                                                                               •  If two has two AUIs (e.g.
                       AUIC2CAUIC2C              AUIC2MAUIC2M             C2M and C2C) with ratio
 MAC  PCS               IC           Module                   xE-5                 yE-5                 TBD between C2M (Y) and
                                    C2C (x)
                   DER_0C2C          DER_0C2M                                •    x+y = 2.67 and x != y and
                                           x < y
                            DER_0HOST                 Favors DER_0 budget over
                               2.67E-5                    simplicity



                                                                 The model above was provided for illustrative purposes to enable discussion. No formal budget has been adopted.
Note: AUIs inside Type 1 and Type 2 PHYs

                                                                 IEEE P802.3dj Task Force, September 2023                                                12

## Page 13

AUI DER_0 Allocation Choices





                                                  DER_0 allocation

                          AUI C2C and AUI C2M         AUI C2C only            AUI C2M only

 Choice A1                    1.33E-5 and 1.33E-5             1.33E-5                   1.33E-5

 Choice A2                   xE-5 and yE-5                   xE-5                     yE-5
                                (x+y = 2.67 and x != y and x < y)

 Choice B1                    1.33E-5 and 1.33E-5             2.67E-5                   2.67E-5

 Choice B2                   xE-5 and yE-5                   2.67E-5                   2.67E-5
                                (x+y = 2.67 and x != y and x < y)





                                                           IEEE P802.3dj Task Force, September 2023                                                13

## Page 14

Summary


●The allocation of the DER_0 between the AUI C2M vs. AUI C2C is
   currently not adopted
●Two high-level choices for DER_0 allocation for C2M:
   ○Choice A: “always a single value”
   ○Choice B: “one of two values”
●Each choice has a second level decision of 50/50 or x/y ratios

Straw polls and possible motions on these topics were requested

We must determine the AUI DER_0 allocation (C2M vs. C2C) now to
progress towards baselines!

                                                           IEEE P802.3dj Task Force, September 2023                                                14

## Page 15

Thanks!





                                                           IEEE P802.3dj Task Force, September 2023                                                15

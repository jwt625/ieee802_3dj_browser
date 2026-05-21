# AUI-C2C Only DER_0 baseline proposal for Type 1 and Type 2 PHYs

## Page 1

AUI-C2C Only DER_0 baseline
proposal for Type 1 and Type 2
          PHYs

                 Kent Lusted, Intel Corporation
              Howard Heck, Intel Corporation




                                                                                          v1p0

                                                       IEEE P802.3dj Task Force, March 2024                                                      1

## Page 2

Contributors & Supporters

 Supporters
 • Femi Akinwale, Intel
 •  Ali Ghiasi, Ghiasi Quantum
 • Mike Dudek, Marvell
 • Tobey P.-R. Li, MediaTek
 • Adam Healey, Broadcom





                                                                                                                                     2

## Page 3

Introduction

        •  This contribution will focus on the allocation of BER for AUIs
       inside a Type 1 or Type 2 PHY (not part of an extender sublayer)
              •  AUIs are optional instantiations

        •  Note: “BER” is loosely used in this contribution to represent
     “random BER” and recognize there is much discussion on the
       topic





PHY/FEC types defined in https://www.ieee802.org/3/dj/public/23_03/brown_3dj_01a_2303.pdf

                                                                     IEEE P802.3dj Task Force, March 2024                                                   3

## Page 4

Recap of AUI Adopted DER_0 values

   When two AUIs are on a host, the
   adopted DER_0 allocation is C2C =
    0.67E-5 and C2M =2E-5





                                                                                                                                                                                                        https://www.ieee802.org/3/dj/public/23_0921/motions_3dj_230921.pdf   When only one AUI C2M is on a
    host, the adopted DER_0 allocation
     is C2M = 2E-5

                          AUIC2MAUIC2M
MAC  PCS                        Module                          2E-5

                    AUIC2CAUIC2C              AUIC2MAUIC2M
MAC  PCS               IC           Module
                0.67E-5             2E-5                                                                                                                                                                                                        https://www.ieee802.org/3/dj/public/23_0921/motions_3dj_230921.pdf
                                                                IEEE P802.3dj Task Force, March 2024                                                   4

## Page 5

Not Adopted Yet - AUI C2C Only

 ●The TF has not yet formally adopted the DER_0 value for the case
   when the AUI is only a C2C (no C2M) inside of a Type 1 or Type 2
   PHY
    ●Zero presentations on the topic since Sept 2023





                                                                      connector
                    AUIC2CMAC  PCS
                           IC                 Example use case: Host IC “Retimer” to
                                     passive copper cable



                                                                IEEE P802.3dj Task Force, March 2024                                                   5

## Page 6

Proposal

 Set C2C DER_0 = 0.67E-5 for the case when the AUI is only a C2C (no
 C2M) inside of a Type 1 or Type 2 PHY





                                                                      connector
                    AUIC2CMAC  PCS                           IC
                 0.67E-5





                                                                IEEE P802.3dj Task Force, March 2024                                                   6

## Page 7

Summary

 ●Most of the AUI DER_0 values are already adopted
 ●The TF has not yet formally adopted the DER_0 value for the case when the AUI
     is only a C2C (no C2M) inside of a Type 1 or Type 2 PHY
     ○  The proposed DER0 value for AUI C2C was assumed in the analysis that justified the
       adopted DER0 value for KR/CR PMDs (see
        https://www.ieee802.org/3/dj/public/23_11/healey_3dj_01a_2311.pdf )
     ○  Increasing DER0 above 0.67e-5 for the C2C will be impacting the allowed DER0 for CR
 ●Let’s see if we can make a DER_0 decision on the “C2C only” case to complete a
   gap in the specification
Straw polls and possible motions on these topics were requested





                                                             IEEE P802.3dj Task Force, March 2024                                                   7

## Page 8

Thanks!





                                                             IEEE P802.3dj Task Force, March 2024                                                   8

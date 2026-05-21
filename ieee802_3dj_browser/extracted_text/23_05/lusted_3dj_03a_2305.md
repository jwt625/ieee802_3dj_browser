# Joint Ad hoc Chairs: BER Targets for Type 1 and Type 2 PHYs

## Page 1

BER Targets for Type 1 and
      Type 2 PHYs


                Kent Lusted, Intel Corporation
                  Mark Nowell, Cisco





                                                     IEEE P802.3dj Task Force, May 2023                                                       1

## Page 2

Introduction

•In the past, we primarily defined Type 1 PHYs that allowed the
  electrical and optical specs to essentially be specified independently
•Now, we have Type 2 PHYs with an inner code FEC for some PMDs
     • And much more challenging channels (electrical and optical) @ 200
     Gbps/lane
•The AUI BER nor the PMD BER specs are no longer “isolated” from
 each other in Type 2 PHYs
     • There are consequences and impacts to serdes design, packaging, system
     design, optical transceiver design, etc.





                                                              IEEE P802.3dj Task Force, May 2023                                                    2

## Page 3

Type 1 PHY Reminder





                                                                                      https://www.ieee802.org/3/dj/public/23_03/brown_3dj_01a_2303.pdf

                                                              IEEE P802.3dj Task Force, May 2023                                                    3

## Page 4

Type 2 PHY Reminder





                                                                                      https://www.ieee802.org/3/dj/public/23_03/brown_3dj_01a_2303.pdf

                                                              IEEE P802.3dj Task Force, May 2023                                                    4

## Page 5

Link Diagram Reference


                      Type 1                                                              PMA  PMD                                    PMD  PMA



                      Type 2                                                            PMA    FEC_I  PMA  PMD                    PMD  PMA    FEC_I  PMA


                 AUIC2C              AUIC2M                                                AUIC2M               AUIC2C
  MAC                 IC           Module             Module               IC          MAC


                                                                BERMedium
                 BERC2C             BERC2M                                              BERC2M              BERC2C

                           BERAUI                                 BERModule-module                              BERAUI

                                                             BERE2E < 10-13
                                                                                 Diagram courtesy of John D’Ambrosia

                                                              IEEE P802.3dj Task Force, May 2023                                                    5

## Page 6

AUI BER observations and tradeoffs


 • The end-to-end BER budget is already fixed and defined by the adopted RS544
 • Traditional IEEE 802.3 architecture supports existence of both C2M and C2C per
  host
     •  Even though there is strong product pressure to only implement a single C2M interface
 • “AUI BER” target should consider the combination of C2M + C2C and define the
  leftover BER allocation for optical/module
      • Implementers may use the C2C+C2M budget for a single C2M
      • In 802.3dj, various allocations between C2M and C2C can be considered (such as
      ran_3dj_01_2305, brown_3dj_elec_01_230420)
 • Error propagation is more of a factor at 200 Gbps/lane (Type 2, but also Type 1)
 • Interest exists to also support Type 1 (bypass FECi proposal) to optimize for
  latency. Dependent on target AUI BER



                                                              IEEE P802.3dj Task Force, May 2023                                                    6

## Page 7

AUI BER observations and tradeoffs (2)

•AUI C2M BER is a normative spec
    • Example, Annex 120G.1.1
•Categorization of medium-loss and high-loss AUI C2Ms doesn’t
 change the single AUI BER target we could adopt
     • More of an implementation consideration





                                                              IEEE P802.3dj Task Force, May 2023                                                    7

## Page 8

AUI BER observations and tradeoffs (3)


AUI BER targets, total    Pros                                      Cons
(C2C + C2M)

2e-5                          •  Consistent with 100G AUI BER Target             •  Early host implementation challenges
(Adee Ran proposal)       •  Consistent with 100G/λ BER allocation
                               •  Supports FECi bypass

2.5e-5                       •  Extra design margin for host implementations   • No support for FECi bypass
(Lenin Patra proposal)                                                                •  Reduces coding gain available for optics
                                                                                          •  higher FLR floor
                                                                                          •  Less tolerance for error propagation

2.4e-4                Assumes host implementations exceed ability for optical module BER allocation to be met,
                         therefore requiring extender in module (FEC encode/Decode)*


         *Note: we may want to define a formal naming for an AUI channel that exceeds the AUI BER target and
         requires an extender to be implemented in the optics

                                                                      IEEE P802.3dj Task Force, May 2023                                                    8

## Page 9

Summary


The AUI BER and the PMD BER specs are no longer “isolated” from
each other in Type 2 PHYs.
   ●It is more complicated than ever before
“AUI BER” target should consider the combination of C2M + C2C and
define the remaining BER allocation for optical/module
An AUI BER target needs to be adopted now by the P802.3dj TF to
move us forward
   ●Optical and electrical baseline proposals are currently blocked!
  ●We can refine as needed in the future




                                                                                                                                     9

## Page 10

Straw Poll #n


I would support having a single AUI BER target for all loss categories of
C2M AUI inside a Type 1 or Type 2 PHY
•Y: N:  A:





                                                              IEEE P802.3dj Task Force, May 2023                                                   10

## Page 11

Straw Poll #n+1


I would support adopting a AUI BER target of ___ for Type 1 and Type 2
PHYs
A: 2E-5 (Adee Ran proposal)
B: 2.5E-5 (Lenin Patra proposal)
C: NMI





                                                                                                                                    11

# FLR allocation for 800GBASE-ER1/ER1-20

## Page 1

FLR allocation for 800GBASE-ER1/ER1-20
      (comment #585 against 2.0)




                Gary Nicholl - Cisco

              IEEE 802.3dj, 16 July 2025

                                                                                                                  1

## Page 2

Background

       •   During the March plenary the consensus was to adopt option# 2 of
         https://www.ieee802.org/3/dj/public/25_03/brown_3dj_04a_2503.pdf, for the FLR
          allocation for 800GBASE-ER1/ER1-20.
       •  An implication of this decision is that 800GBASE-ER1/ER1-20 PHYs are different all from
         other 802.3dj PHYs,  in that you are only allowed to have AUIs  in the PHY or Extender, but
         not both (see slide 18 of brown_3dj_04a_2503). For all other 802.3dj PHYs you are
         allowed to have AUIs in both the PHY and the Extender.
       •   This means it is possible to have a host design that contains two AUIs (one in an Extender
        and one in the PHY) that would not support an 800GBASE-ER1/ER1-20 PHY, but which
        would support all other 802.3dj PHYs.
       •   This contribution is proposing to change the FLR allocation for the 800GBASE-ER1/ER1-20
       PHY to be consistent with all other 802.3dj PHYs, such that there are no restriction on which
         hosts an 800GBASE-ER1/ER1-20 PHY can be deployed in.
       •   This is essentially option #3 in brown_3dj_04a_2503


-                                                                                                                                             2

## Page 3

Straw polls TF-3 and TF-4 from March Plenary





-                                                                                                                                             3

## Page 4

FLR allocation
       (all PHYs excluding 800GBASE-ER1/ER1-20)





                                            •  FLR allocation supports AUIs in both xMII Extender and PHY
                                            •  FLR allocation for PHY-to-PHY < 6E-11



      Source: slide 7 in brown_3dj_03a_2507                                                                                                          4


-

## Page 5

FLR allocation for 800GBASE-ER1/ER1-20
     (option #2 of brown_3dj_04a_2503)





                                     •  FLR allocation only supports AUIs in either xMII Extender or PHY
                                     •  FLR allocation for PHY-to-PHY is different in the two cases

           If an ER1/ER-20 module (with C2M AUI in the PHY) is plugged into a host with an 800GMII extender, FLR budget is broken


      Source: slide 18 of https://www.ieee802.org/3/dj/public/25_03/brown_3dj_04a_2503.pdf-                                                                                                                                             5

## Page 6

FLR allocation for 800GBASE-ER1/ER1-20
     (option #3 of brown_3dj_04a_2503)





                                              •  Consistent with all other 802.3dj PHYs
                                              •  Single FLR allocation for PHY-to-PHY of < 6E-11
                                              •  Need to reduce ER-1 FEC-to-FEC FLR from 6E-11 to 5.8 E-11 (minor)

                Ensures that all 800GBASE-ER1/ER1-20 solutions are plug-and-play with all potential hosts

      Source: slide 18 of https://www.ieee802.org/3/dj/public/25_03/brown_3dj_04a_2503.pdf-                                                                                                                                             6

## Page 7

Proposal

      •  Update the draft to implement option #3 of
       https://www.ieee802.org/3/dj/public/25_03/brown_3dj_04a_2503.pdf





-                                                                                                                                             7

## Page 8

Further Consideration

        •   Presume we would need to also update the proposed figure on slide 10 of
        brown_3dj_03a_2507 to include ER1/ER1-20, something like the following:





-                                                                                                                                             8

## Page 9

Thanks





-                                                                                                                                             9

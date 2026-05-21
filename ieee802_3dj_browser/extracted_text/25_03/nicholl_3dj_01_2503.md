# Editorial Team Comment Resolution Background - Logic Topics

## Page 1

802.3dj D1.4
        Comment Resolution
               Logic Track


                  Gary Nicholl (Cisco), Logic Track Lead Editor
                 Eugene Opsasnick (Broadcom), Logic Editor
                 Matt Brown (Alphawave Semi), 802.3dj Chief Editor





-    March 2025                                                     IEEE P802.3dj Task Force                                                               1

## Page 2

Introduction


    ●  This slide package was assembled by the 802.3dj editorial team to provide
       background and detailed resolutions to aid in comment resolution.
    ●  Specifically, these slides are for the logic track comments





-    March 2025                                                     IEEE P802.3dj Task Force                                                               2

## Page 3

PCS Decode


                       Comment #239





-    March 2025                                                     IEEE P802.3dj Task Force                                                               3

## Page 4

Comment #239





                 Add note after table 172-4.
                                                          Note - The stateless decoder does not detect …

-    March 2025                                                     IEEE P802.3dj Task Force                                                               4

## Page 5

PCS IS_SIGNAL.request


                  Comments #248, #251, #236





-    March 2025                                                     IEEE P802.3dj Task Force                                                               5

## Page 6

Comment #248 - 200G/400G PCS, 800G PCS, 1.6T PCS





   PMA:IS_SIGNAL.request

                                               inst:IS_SIGNAL.request                                 inst:IS_SIGNAL.request
-    March 2025                                                     IEEE P802.3dj Task Force                                                               6

## Page 7

Comment #251 - PMA IS_SIGNAL Generation



                                                                           PMA:IS_SIGNAL.request (from the
                                                                                     sublayer above the PMA) can come
                                                                                        from:
                                                                    ●   Another PMA
                                                                    ●   AUI
                                                                    ●  PCS (newly added input)
                                                                    ●  DTE XS (newly added input)

                                                                                    inst:IS_SIGNAL.request generation
                                                                                                                is more clear and consistent.





-    March 2025                                                     IEEE P802.3dj Task Force                                                               7

## Page 8

Comment #236 - Example overview figures for 200G and 800G





                               PMA:IS_SIGNAL.request                                                              PMA:IS_SIGNAL.request





-    March 2025                                                     IEEE P802.3dj Task Force                                                               8

## Page 9

Comment #236 - examples with extender



                                      PMA:IS_SIGNAL.request                   Fig. 174-3 Is a typical xBASE-R PHY         Add new proposed
                                                with extender (Copper/IMDD PHYs).           diagram for Figure 185-2
                                            ●   IS_SIGNAL.request added to both DTE         here. (Per comment #21)                                                    and PCS Tx outputs

                                                   Fig. 185-2 and 185-3 are a special case         Include any new
                                                     for coherent PHY 800GBASE-LR1            IS_SIGNAL.request and
                                            ●   Coherent links do not support ILT             IS_SIGNAL.indication                                            ●   Per comment #21, Fig. 185-3 is removed
                                      PMA:IS_SIGNAL.request                               Instructions for changes to Fig. 185-3 in
                                                 comment #236 can be ignored.
                                            ●   Per comment #21, Fig. 185-2 is adding
                                                    an 800G-AUI.
                                            ●      It is unclear how IS_SIGNAL.request
                                                           should be added to the new inter-
                                                              sublayer interfaces in Fig. 185-2

                                                    (Should pull #21 from bucket and resolve along
                                                          with comments #236 and #248).




-    March 2025                                                     IEEE P802.3dj Task Force                                                               9

## Page 10

Convolutional Interleaver


                       Comment #47





-    March 2025                                                     IEEE P802.3dj Task Force                                                               10

## Page 11

Comment #47 - Clause 177, Convolutional Interleaver




                                                           From 177.4.2:





-    March 2025                                                     IEEE P802.3dj Task Force                                                               11

## Page 12

Comment #47 - Comparison to CL 184 Convolutional Interleaver

                  From 184.4.5:
                                                                       184.4.5: Convolutional Interleaver
                                                                         description

                                                                                  Part a) Input and Output switches are always
                                                                                  aligned to the same row.

                                                                                                 Is this not necessary?





-    March 2025                                                     IEEE P802.3dj Task Force                                                               12

## Page 13

ER1 MDIO


                     Comments #106, #107





-    March 2025                                                     IEEE P802.3dj Task Force                                                               13

## Page 14

Variables related to the inverse FEC sublayer


   General strategy: add references to the clause 186 subclause for the
   related function, as well as to the clause 172 subclause that defines the
   variable





-    March 2025                                                     IEEE P802.3dj Task Force                                                               14

## Page 15

Comment #106 and #107





-    March 2025                                                     IEEE P802.3dj Task Force                                                               15

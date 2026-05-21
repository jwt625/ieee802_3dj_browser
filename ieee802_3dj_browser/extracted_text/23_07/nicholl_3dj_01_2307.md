# Thoughts on AUI BER budgeting when considering electrical and optical interfaces

## Page 1

Thoughts on AUI BER budgeting when
considering electrical and optical interfaces




                  Gary Nicholl, Cisco


         IEEE 802.3dj Task Force Meeting, July 2023

                                                                                                                                        1

## Page 2

Background

 •  This contribution will provide some thoughts around the BER budgeting
   between 200G/lane host electrical and optical interfaces , and in the context
   of inter-generational interop and migration.
 • To maximize broad market potential, we want to be able to mix and
   interoperate:
      • 800GbE hosts based on 100G/lane AUIs with new 200G/lane PMDs
      • 800GbE hosts based on 200G/lane AUIs with “legacy” 100G/lane PMDs
 •  This was the case for 200 GbE and 400 GbE , with the transition from
   50G/lane technology to 100G/lane technology





                                                                                                                                      2

## Page 3

Interoperability Examples

 • The following slides will review four separate 800GbE inter-generational
    interoperability examples, and consider the implications on BER budgeting
    for 200G/lane host and optical interfaces:
     •   100G/lane host and 100G/lane PMD (all 100G/lane, i.e. 802.3df)
     •   100G/lane host and new 200G/lane PMD (inter-generational #1)
     •  New 200G/lane host and 100G/lane PMD (inter-generational #2)
      •  New 200G/lane host and New 200G/lane PMD (all 200G/lane)

 •  Additional examples are provided in the backup, but were removed
   from the main presentation to simplify the messaging




                                                                                                                                      3

## Page 4

Link Reference Diagram



                    AUIC2C              AUIC2M                                                AUIC2M               AUIC2C
MAC  PCS               IC           Module             Module               IC            PCS  MAC



                                                     BERPMD
                    BERC2C             BERC2M                                             BERC2M              BERC2C


                                                                      BERModule                                  BERHost                             BERHost


                                                                   BERPCS

              The model above is provided for illustrative purposes to enable discussion. No formal budget has been adopted.




  Note, Random “BER” is used here as an indication of performance for the various sub-links to simplify the
  analysis (recognize there is much discussion on that topic, and that FLR is the ultimate goal)


                                                                                                                                      4

## Page 5

Legacy: 100G host and 100G PMD (i.e. 802.3df)
1st Generation Host                                                                                                           1st Generation Host

                                                                   e.g. 800GBASE-SR8
                AUIC2C            AUIC2M                                          AUIC2M             AUIC2C    PCS                    IC          Module             Module           IC              PCS   (RS544)                                                                                                     (RS544)               8x100G          8x100G                 8x100G                 8x100G           8x100G

                                                      BERPMD
                                                                                       2.4e-4
               BERC2C           BERC2M                                        BERC2M           BERC2C
                        1e-5                     1e-5                                                                 1e-5                     1e-5

                          BERHost                             BERModule                             BERHost
                                    2e-5                                            2.4e-4                                           2e-5

                                                    BERPCS = 2.8e-4


                                             (100G) = 1e-5                                               •  BERC2C
                                             (100G) = 1e-5                                               •  BERC2M
                                             (100G) =  2.4e-4                                               •  BERPMD
                                             (100G) = 2.8e-4                                               •  BERPCS

               All of these specifications were set by 802.3ck and leveraged by 802.3df
                                                                                                                                          5

## Page 6

Inter-generational #1: 100G host with 200G PMD
1st Generation Host                                                                                                           1st Generation Host

                                                                   e.g. 800GBASE-DR4
                AUIC2C            AUIC2M    Module               Module    AUIC2M             AUIC2C    PCS                    IC                                                 IC              PCS   (RS544)                         /w FECi              /w FECi                              (RS544)              8x100G           8x100G                 4x200G                 8x100G           8x100G

                                                      BERPMD
               BERC2C           BERC2M                                        BERC2M           BERC2C
                        1e-5                     1e-5                                                                 1e-5                     1e-5

                          BERHost                             BERModule                             BERHost
                                    2e-5                                            2.4e-4                                           2e-5

                                                    BERPCS = 2.8e-4


        Hosts are unchanged, therefore BERModulemust remain unchanged at 2.4e-4

        Inner FEC must convert from BERPMD (200G) to BERModule= 2.4e-4 (or better)

                        BERModule (200G) = BERModule (100G) = 2.4e-4 (or better)
                                                                                                                                          6

## Page 7

Inter-generational #2: 200G host with 100G PMD
2nd Generation host                                                                                                           1st Generation Host

                                                                   e.g. 800GBASE-SR8
                AUIC2C            AUIC2M                                          AUIC2M             AUIC2C    PCS                    IC          Module             Module           IC              PCS   (RS544)                                                                                                     (RS544)              4x200G           4x200G                8x100G                  8x100G          8x100G

                                                      BERPMD
                                                                                       2.4e-4
               BERC2C           BERC2M                                        BERC2M           BERC2C
                                                                                                                      1e-5                     1e-5

                          BERHost                             BERModule                             BERHost
                                    2e-5                                            2.4e-4                                           2e-5

                                                    BERPCS = 2.8e-4

             BERModule and BERHost of 1st generation host (right side) are unchanged

             The BERHost of 2nd generation host is still constrained to 2e-5

                         BERhost (200G) = BERhost (100G) = 2e-5 (or better)

                                                                                                                                          7

## Page 8

Brave new world: 200G host with 200G PMD
New Host (#3)                                                             New Host (#3)

                                                                   e.g. 800GBASE-DR4
                AUIC2C            AUIC2M    Module               Module    AUIC2M             AUIC2C    PCS                    IC                                                 IC              PCS   (RS544)                         /w FECi              /w FECi                              (RS544)               4x 200G           4x 200G                  4x 200G                   4x 200G          4x 200G

                                                      BERPMD
               BERC2C           BERC2M                                        BERC2M           BERC2C

                          BERHost                             BERModule                             BERHost
                                    2e-5                                            2.4e-4                                           2e-5

                                                    BERPCS = 2.8e-4


      Nothing new to see here ! Everything already constrained by the previous slides.

                       BERModule (200G) = BERModule (100G) = 2.4e-4 (or better)

                         BERhost (200G) = BERhost (100G) = 2e-5 (or better)
                                                                                                                                          8

## Page 9

Summary

 •  Maintaining a consistent AUI BER target across 100G/lane and 200G/lane
   generations greatly simplifies the goals of interoperability and reduces product
   implementation variants
      •  Inter-generational example #1 (100G host and 200G PMD) constrains
       BERModule(200G)  to be 2.4e-4 (or better)
      •  Inter-generational example #2 (200G host and 100G PMD) constrains
        BERHost (200G)  to be 2e-5 (or better)
 •  Deviating from the above BER targets may impact broad market potential through
   more and/or more complex (e.g. use of MII Extender) product variants and should
   be carefully considered by the task force





                                                                                                                                      9

## Page 10

Thank You!





                                                                                             10

## Page 11

Inter-generational: Mixed host (200G C2C, 100G C2M)

2nd generation host                                                                                                            1st Generation Host

                                                                   e.g. 800GBASE-SR8
                AUIC2C            AUIC2M                                          AUIC2M             AUIC2C    PCS                    IC          Module             Module           IC              PCS   (RS544)                                                                                                     (RS544)                              100G                 100G                  100G            100G              200G

                                                     BERPMD
                                                                                     2.4e-4
               BERC2C           BERC2M                                        BERC2M           BERC2C
                        1e-5                     1e-5                                                                 1e-5                     1e-5

                          BERHost                             BERModule                             BERHost
                                    2e-5                                            2.4e-4                                           2e-5

                                                    BERPCS = 2.8e-4


  Only thing that is changed is that the C2C AUI on left host is upgraded to 200G/lane

   Since nothing else has changed the AUI C2C (200G) can only be budgeted 1e-5

                              BERC2C (200G) = 1e-5
                                                                                                                                                  11

## Page 12

Inter-generational: Mixed host (100G C2C, 200G C2M)

New Host (#2)                                                                                                                  1st Generation Host

                                                                   e.g. 800GBASE-SR8
                AUIC2C            AUIC2M                                          AUIC2M             AUIC2C    PCS                    IC          Module             Module           IC              PCS   (RS544)                                                                                                     (RS544)                              200G                 100G                  100G            100G              100G
                                                      BERPMD
                                                                                       2.4e-4
               BERC2C           BERC2M                                        BERC2M           BERC2C
                        1e-5                     1e-5                                                                 1e-5                     1e-5

                          BERHost                             BERModule                             BERHost
                                    2e-5                                            2.4e-4                                           2e-5

                                                    BERp2p = 2.8e-4


      Only thing that is changed is that the C2M AUI on left host is upgraded to 200G/lane

       Since nothing else has changed the AUI C2C (200G) can only be budgeted 1e-5

                           BERC2M (200G) = 1e-5
                                                                                                                                        12

## Page 13

Inter-generational: Single 200G C2M AUI
2nd Generation host                                                                                                           1st Generation Host

                                                                   e.g. 800GBASE-SR8
                        AUIC2M                                                   AUIC2M             AUIC2C    PCS                               Module             Module           IC              PCS   (RS544)                                                                                                     (RS544)                      4x200G                         8x100G                  8x100G          8x100G

                                                      BERPMD
                                                                                       2.4e-4
                      BERC2M                                                 BERC2M           BERC2C
                                    2e-5                                                                               1e-5                     1e-5

                          BERHost                             BERModule                             BERHost
                                    2e-5                                            2.4e-4                                           2e-5

                                                    BERp2p = 2.8e-4


           The        of 2nd generation host is still constrained to 2e-5                  BERHost

              Can define a single C2M AUI (200G) with a BER target of 2e-5


                                                                                                                                        13

# P802.3dj Draft 0.1Architecture considerations

## Page 1

P802.3dj Draft 0.1
Architectural considerations




Matt Brown, Alphawave, P802.3dj Editor-In-Chief
     Gary Nicholl, Cisco, Logic Track Lead

         IEEE P802.3dj Task Force
                January 2024

## Page 2

Introduction


 ●  In Draft 0.1, the editorial team made some discussion-worthy
    decisions in favor of a concise and elegant standard.
 ●  Define PMD service interface to be analog signal vs symbols.
 ●  Define Inner FEC with PMA above forming 200G lanes.
 ●  Define separate PMA for bit-muxing and symbol muxing.
 ●  Unique nomenclature for symbol and bit multiplexing PMAs.
 ●  Unique nomenclature for IMDD Inner FEC and Coherent Inner FEC.





IEEE P802.3dj Task Force, January 2024                                                                                              2

## Page 3

PMD Service Interface

## Page 4

PMD service interface (SI) primitives


●During 802.3df comment resolution…
     ○  specified the 800GBASE-R PMA and PMD sublayer delay limits
       as though the equalization, clock recovery, and data recovery,
          etc., were part of the PMA (not PMD)
     ○  for symmetry amongst 100 Gb/s per lane PHYs, left the
      800GBASE-R PMD SI primitives defined as though the PMD is
        detecting the PAM4 symbols
     ○  this left a bit of dissonance that might be addressed in 802.3dj
         for new lane rates
●In 802.3dj Draft 0.1, redefined the PMD SI primitives
   appropriately.





IEEE P802.3dj Task Force, January 2024                                                                                              4

## Page 5

PMD SI primitives


In particular, we are
discussing the primitives
PMD:IS_UNITDATA_i.request
PMD_IS_UNITDATA_i.indication
as shown in the figure to the
right.





    IEEE P802.3dj Task Force, January 2024                                                                                              5

## Page 6

PMD SI primitives


In Draft 0.1, reusing all of the SI
primitive definitions from Clause
116, except for the PMD SI.

The PMD SI parameters are
redefined as a signals rather than
symbols, leveraging work in
P802.3cw.

The TX and RX parameters are
tx_signal and rx_signal.

The excerpt to the right is for
1.6TBASE-R PHYs.


      IEEE P802.3dj Task Force, January 2024                                                                                              6

## Page 7

PMA symbol and bit muxing

## Page 8

PMA, conversion between symbol-mux and bit-mux


 ●  The following is how it was portrayed in the adopted PMA baseline.
 ●  For 200 Gb/s per lane AUI/PMD the PMA must support
   FEC-symbol-muxing.
 ●   If a 100 Gb/s (or lower) AUI is used along with a 200 Gb/s AUI
    and/or PMD then a conversion between bit-muxing (BM) and
   symbol-muxing (SM) is required.
 ●  For example, for 800GE, in addition to the 32:4, 4:4, 4:32 SM PMAs,
    8:4 and 4:8 PMAs which convert between SM and BM are required.
 ● Some examples follow.





IEEE P802.3dj Task Force, January 2024                                                                                              8

## Page 9

800G, with mixed interleaving per PMA (option #1)




                  800GMII                                   800GMII                                 800GMII

             DTE 800GXS                          800GBASE-R PCS                      800GBASE-R PCS

                    32:4 PMA                                       32:4 PMA                                    32:4 PMA

                 800GAUI-4                                 800GAUI-4                              800GAUI-4

                      4:8 PMA                                          4:8 PMA                                       4:8 PMA

                 800GAUI-8                                 800GAUI-8                                   8-lane PMD

                    8:32 PMA                                         8:8 PMA                               MDI

             PHY 800GXS                                      8-lane PMD

                   800GMII                                 MDI



                   800GMII                                   800GMII                                 800GMII

              DTE 800GXS                          800GBASE-R PCS                      800GBASE-R PCS

                     32:8 PMA                                       32:8 PMA                                    32:8 PMA

                 800GAUI-8                                 800GAUI-8                              800GAUI-8

                      8:4 PMA                                          8:4 PMA                                       8:4 PMA

                 800GAUI-4                                 800GAUI-4                                    4-lane PMD

                      4:4 PMA                                          4:4 PMA                               MDI

             PHY 800GXS                                      4-lane PMD

                   800GMII                                 MDI



IEEE P802.3dj Task Force, January 2024                                                                                              9

## Page 10

PMAs, mux conversion alternate


 ●  Conversion between SM and BM requires that the PMA first demux
    to PCS lanes then mux back to physical lanes.
● So rather than defining a single PMA to convert between and have
    to define both SM and BM in the same clause we can use a pair of
   PMAs, one with BM and the other with SM.
●  For examples, for 800GE, conversion from 8 lanes AUI (BM) to 4
    lanes PMD (SM) we can use an 8:32 BM PMA (Clause 173) plus a
    32:4 SM PMA (Clause 176).
 ●  This was the path taken in Draft 0.1.
 ● Some examples follow.





IEEE P802.3dj Task Force, January 2024                                                                                             10

## Page 11

800G, without mixed interleaving per PMA (option #2)



                  800GMII                                   800GMII                                 800GMII

             DTE 800GXS                          800GBASE-R PCS                      800GBASE-R PCS

              32:4 PMA (Clause 176)                           32:4 PMA (Clause 176)                       32:4 PMA (Clause 176)

                 800GAUI-4                                 800GAUI-4                              800GAUI-4

              4:32 PMA (Clause 176)                           4:32 PMA (Clause 176)                       4:32 PMA (Clause 176)
                                            4:8 PMA                                          4:8 PMA                                       4:8 PMA
              32:8 PMA (Clause 173)                           32:8 PMA (Clause 173)                       32:8 PMA (Clause 173)

                 800GAUI-8                                 800GAUI-8                                   8-lane PMD

              8:32 PMA (Clause 173)                             8:8 PMA (Clause 173)                          MDI

             PHY 800GXS                                      8-lane PMD

                   800GMII                                 MDI



                   800GMII                                   800GMII                                 800GMII

              DTE 800GXS                          800GBASE-R PCS                      800GBASE-R PCS

              32:8 PMA (Clause 173)                           32:8 PMA (Clause 173)                       32:8 PMA (Clause 173)

                 800GAUI-8                                 800GAUI-8                              800GAUI-8

              8:32 PMA (Clause 173)                          8:32 PMA (Clause 173)                        8:32 PMA (Clause 173)
                                             8:4 PMA                                         8:4 PMA                                       8:4 PMA
              32:4 PMA (Clause 176)                          32:4 PMA (Clause 176)                        32:4 PMA (Clause 176)

                 800GAUI-4                                 800GAUI-4                                    4-lane PMD

                      4:4 PMA                                          4:4 PMA                               MDI

             PHY 800GXS                                      4-lane PMD

                   800GMII                                  MDI

IEEE P802.3dj Task Force, January 2024                                                                                                    11

## Page 12

Inner FEC and PMAs

## Page 13

PMA above IMDD Inner FEC


 ●  The baselines for the IMDD Inner FEC (see Clause 177) were
    written with the assumption that a PMA above would multiplex PCS
    lanes to a 200 Gb/s physical lane.
 ●  For 200G and 400G the PMA would also extend the RS-FEC
   codeword interleaving from 2 to 4 codewords.
 ●  Traditionally, a PMA is not required between a PCS/XS and a
    supplementary FEC sublayer, however, in this case a PMA will
    always be required with or without an AUI above the Inner FEC
    sublayer.
 ●  Related baselines are here:
     ○  https://www.ieee802.org/3/dj/public/23_03/patra_3dj_01b_2303.pdf
     ○  https://www.ieee802.org/3/dj/public/23_07/he_3dj_01_2307.pdf
     ○  https://www.ieee802.org/3/dj/public/23_07/he_3dj_02a_2307.pdf




IEEE P802.3dj Task Force, January 2024                                                                                             13

## Page 14

PMA below IMDD and Coherent Inner FEC


 ●  The baselines for both the IMDD (Clause 177) and Coherent
    (Clause 194) Inner FEC sublayer showed a PMA below the Inner
   FEC.
 ●  However, it was not clear that a PMA is required there as some of
    that functionality is subsumed in the inner FEC soft decoder.
 ● So rather than define a PMA below the Inner FEC the draft defines
    the Inner FEC as including all of the (below) PMA functionality thus
    avoiding defining a pair of sublayers and definition of service
    interface between that likely would not be physically instantiated.
 ●  Thus in Draft 0.1 the Inner FEC is defined to be immediately above
    the PMD, subsuming the sparse functionality of the PMA.





IEEE P802.3dj Task Force, January 2024                                                                                             14

## Page 15

IMDD Inner FEC in Draft 0.1





IEEE P802.3dj Task Force, January 2024                                                                                             15

## Page 16

Coherent Inner FEC
in Draft 0.1





IEEE P802.3dj Task Force, January 2024                                                                                             16

## Page 17

Terminology

## Page 18

Terminology: Inner FEC for IMDD and Coherent PHYs


- Two Inner FEC sublayers are specified
        -  “IMDD” Inner FEC (Clause 177)
        -  “Coherent” Inner FEC (Clause 184)
- We have not adopted a short form to use for these and the long forms
  above are rather verbose to include in text, tables, etc.
-  More compact, yet distinguishable, terms would be helpful in various
   parts of the draft.
-  For the time being in Draft 0.1…
        -  Using just “Inner FEC” within the Inner FEC clauses (177 and 184).
        -  Elsewhere, if necessary to distinguish, using “IMDD Inner FEC” and
       “Coherent Inner FEC”.





  IEEE P802.3dj Task Force, January 2024                                                                                             18

## Page 19

cont…





IEEE P802.3dj Task Force, January 2024                                                                                             19

## Page 20

Terminology: Symbol/Bit muxing PMAs


-  For PMDs or AUIs with 200 Gb/s per lane the PMA provides
  FEC-symbol multiplexing, rather than bit multiplexing.
-  Terms are required to distinguish between the SM and BM PMAs
   especially when both are described within the same text, tables, and
   figures.
-  Where necessary in Draft 0.1, using the the term “SM PMA” for the
  symbol multiplexing PMA and “BM PMA” for the bit multiplexing PMA.





  IEEE P802.3dj Task Force, January 2024                                                                                             20

## Page 21

cont…





IEEE P802.3dj Task Force, January 2024                                                                                             21

## Page 22

Thanks!

# Error ratio for coherent PHY types

## Page 1

Error ratio for coherent PHY types
     Draft 1.4 comments 16, 115, 117, 118

                       Matt Brown, Alphawave Semi





March 2025                                                            IEEE 802.3dj Task Force                                                           1

## Page 2

Supporters


  • Adee Ran, Cisco





March 2025                                                            IEEE 802.3dj Task Force                                                           2

## Page 3

Introduction


  •  Addresses Draft 1.4 comments 115, 117, and 118 related to the
    800GBASE-LR1 Inner FEC PRBS31 generator and checker, including
     adding block error checking to the checker.
  •  Addresses Draft 1.4 comments 16 related to the allocation of error ratios
      for an 800GBASE-ER1/ER1-20 Physical Layer implementation.





March 2025                                                            IEEE 802.3dj Task Force                                                           3

## Page 4

Part 1
      PRBS31 test pattern and block error ratio for 800GBASE-LR1
                    Comments 115, 117, 118





March 2025                                                            IEEE 802.3dj Task Force                                                           4

## Page 5

Comments





March 2025                                                            IEEE 802.3dj Task Force                                                           5

## Page 6

800GBASE-LR1 PHY
 (single-lane coherent,
 10 km)
 For this Inner FEC, the interface to the sublayer
 above is 32 PCS lanes, i.e., not one lane per
 PMD lane.
 Implement block error counters on the PMA would                                                                  Single PRBS31
 require 32 instances and they’d all have to be                                                                          pattern checker here
 convolved together.
                                                                                             The pattern from 32
                                                                                FEC flows is
                                                                                                       reassembled then
          Single PRBS31 pattern generator here                                                              processed by the
                                                                                                                 checker.
        The pattern from a single generator is
          round-robin distributed to each of the                                                               Corresponds well to
        32 FEC flows.                                                                                            the single optical
                                                                                                                           lane.





March 2025                                                            IEEE 802.3dj Task Force                                                           6

## Page 7

Proposed changes 1



     Change 184.4.3 and 184.5.10 as follows…

       184.4.3 Test pattern generator
      The Inner FEC may optionally shall include a PRBS31 test pattern generator (see Figure 184–2). In test mode, 10-bit blocks from the
     PRBS31 generator are round-robin distributed to the 32 pcsla Inner FEC flows.
      The PRBS31 generator implements the free-running PRBS31 pattern defined by Equation 49–2 and shown in Figure 49–9.
         If supported the test pattern generator is enabled by the tx_generator_enable control variable.
   …
       184.5.10 Test pattern checker
      The Inner FEC may optionally shall include a PRBS31 test pattern checker over the inverse permutation output PCS lanes (see
        184.4.3). To recover the PRBS31 test pattern, 10-bit blocks are round-robin collected from the 32 inverse permutation function output
       flows.
         If supported the test pattern checker is enabled by the rx_checker_enable control variable.
      Each PRBS31Q test pattern checker shall include block error detection and 17 related counters. Block error detection and behavior of
        the counters is defined in 174A.7.
      The following counters shall be implemented:
       test_block_error_bin_0_k
      A set of 16 48-bit counters where counter k counts once for each test block received with exactly k errored test symbols, k = 0 to 15.
       test_block_error_bin_0_16p
      A 48-bit counter that counts once for each test block received with 16 or more errored test symbols.


March 2025                                                            IEEE 802.3dj Task Force                                                           7

## Page 8

Proposed changes 2





   Add the new counters (based on Table 176-9) to Table 184-5 as follows:




            Status variable          Variable reference   MDIO register/bit number   MDIO register/bit reference

  …             …         …            …

     test_block_error_bin_0_<0:15>   184.5.10               1.2600 to 1.2647               45.2.1.213n

     test_block_error_bin_0_16p      184.5.10               1.2648 to 1.2650               45.2.1.213n

  …             …         …            …





March 2025                                                            IEEE 802.3dj Task Force                                                           8

## Page 9

Proposed changes 3



    Add new test methods for the 800GBASE-LR1 PMD ISL, based on methods in 174A.7, after 174A.7 as follows…


     174A.x Error ratio tests for 800GBASE-LR1 ISLs
     This subclause defines test methods for an ISL (see 178B.3) with 800 Gb/s per lane signaling between a pair of 200GBASE-LR1 Inner FEC sublayers
      including a PMD and Inner FEC at each end and the medium between.
     These tests are based on those defined in 174A.7.
     174A.x.1 Block error ratio test methods using Inner FEC measurements
     174A.x.1.1 Inner FEC block error ratio test configuration
      Test configuration for an 800GBASE-LR1 ISL is illustrated in Figure 174A–x.
     <Include figure from following slide>
     174A.x.1.2 Inner block error counters
     The block counters are defined in 174A.7.1.2 with the number of lanes p = 1.
     174A.x.1.3 Inner FEC error histogram measurement
      Error histograms are measured according 174A.7.1.3.
     174A.x.1.4 Inner FEC error mask test method using Inner FEC measurements
     Conformance using an error histogram mask is defined in 174A.7.1.5 for a single lane (p = 1).
     174A.x.1.5 Block error ratio method for using Inner FEC measurements
     Conformance using block error ratio is defined in 174A.7.1.6 for a single lane (p = 1).
     The expected block error ratio is met if the measured value is less than the codeword error ratio limit specified in 174A.4 for a PHY-to-PHY link.

    Update other text in 174A to align, as necessary.

March 2025                                                            IEEE 802.3dj Task Force                                                           9

## Page 10

Proposed changes 4





   Add new test configuration diagram in 174A.x.1.1



                     Inner FEC transmit function                                                     Inner FEC receive function

                                                                                        Receive       PRBS31
               PRBS31        Transmit                                                     functions          block
                    generator         functions                                                                             error
                                                                                                          checker





                            X                        800GBASE-LR1 PMD





March 2025                                                            IEEE 802.3dj Task Force                                                          10

## Page 11

Proposed changes 5




    Change 185.2 as follows…


     185.2 Error ratio allocation
   A complete PHY is expected to meet the frame loss ratio specifications in 174A.5.
   A PHY receiver is expected to meet the block error ratio specifications in 174A.8, measured at the PCS, with BERadded equal to 3.2 × 10–5.
   A PMD receiver is expected to meet the block error ratio specifications in 174A.8x, measured at the PCS Inner FEC, with BERadded equal to 6.4 × 10–5.





March 2025                                                            IEEE 802.3dj Task Force                                                          11

## Page 12

Part 2

                   Error ratio allocation for 800GBASE-ER1/ER1-20
                           Comments 16





March 2025                                                            IEEE 802.3dj Task Force                                                          12

## Page 13

Comments





                                                             Other options:

                                                                            (d) leave allocations as they are but add a note pointing out that the
                                                 sum of FLR for the xMII Extender plus the RS-FEC path are unlikely
                                                                         to exceed the allocation for the xMII Extender of 0.1E-11 if compliant
                                                         AUIs are used.

                                                                            (e) allocate 0.5E-11 FLR to all xMII Extenders and to RS-FEC path in
                                                        segmented PHYs like 800GBASE-ER1/ER1-20.


March 2025                                                            IEEE 802.3dj Task Force                                                          13

## Page 14

Comments





Error ratio allocations for 800GBASE-ER1/ER1-20 PHY types…





     March 2025                                                            IEEE 802.3dj Task Force                                                          14

## Page 15

Current error ratio budgets





                                                                     Not accurate. This table is for optical PHYs with
                                                                        concatenated Inner FEC. This table does not
                                                                           apply to optical PHYs with a segmented FEC, like
                                                               800GBASE-ER1/ER1-20.


                                                                         Footnote b is also relevant to the 800GBASE-LR1
                                                              PHY. Should fix this.

                                                                     There is ample margin in the xMII extender budget that
                                                                          might be shared between the xMII extender and the RS-
                                                      FEC to RS-FEC path on the PHY.

                                                                        For random BER of 0.34E-4, FLR of 2.5E-25 can be
                                                                         supported on each path. Therefore, in practice, with
                                                                            compliant AUIs, the sum of FLR for the xMII Extender and
                                                                             the RS-FEC path will be far below 0.1E-11.



March 2025                                                            IEEE 802.3dj Task Force                                                          15

## Page 16

Draft 1.4 error ratio allocations for 800GBASE-ER1/ER1-20
 Physical Layer Implementations




                                           In practice, with compliant AUIs, the sum of                                  In practice, with compliant AUIs, the sum of
                            FLR is going to be much less than 0.1E-11.                      FLR is going to be much less than 0.1E-11.




                                    800GMII         No FLR allocation     FEC-to-FEC path     No FLR allocation          800GMII
                                       Extender            remaining for this   FLR < 6E-11 per 174A.5   remaining for this            Extender
                             FLR < 0.1E-11               path      CRC error ratio calculated        path            FLR < 0.1E-11
                                        per 174A.4                               on this basis                                    per 174A.4


                                                                                    FEC                     FEC
                                 MII  XS  AUI(s)  XS  MII        AUI(s)                Optical link               AUI(s)        MII  XS  AUI(s)  XS  MII                                                                PCS                                                           PCS                                                        MAC/RS                                                                                                RS-FEC  ER1                     ER1    RS-FEC                                                                                                MAC/RS



                                                                        PCS-to-PCS path
                                                             FLR < 6E-11 per 174A.5

                                                                   MAC-to-MAC path
                                                             FLR < 6.2E-11 per 174A.3



March 2025                                                            IEEE 802.3dj Task Force                                                          16

## Page 17

Option #1: No Extenders allowed.





                                              No FLR allocation                      No FLR allocation
                              No 800GMII          remaining for this      FEC-to-FEC path      remaining for this        No 800GMII
                                    Extender allowed              path       FLR < 6E-11 per 174A.5         path              Extender allowed
                                                FLR < 0.1E-11  CRC error ratio calculated   FLR < 0.1E-11
                                                                per 174A.4          on this basis            per 174A.4


                                                                                    FEC                          FEC
                                             MII                    AUI(s)                Optical link               AUI(s)                    MII                                                                PCS                                                           PCS                                                        MAC/RS                                                                                                RS-FEC  ER1                                          RS-FEC  ER1                                                                                                MAC/RS



                                                                  PCS-to-PCS path get full budget
                                                             FLR < 6.2E-11 per 174A.5

                                                                   MAC-to-MAC path
                                                             FLR < 6.2E-11 per 174A.3



March 2025                                                            IEEE 802.3dj Task Force                                                          17

## Page 18

Option #2: Allow either AUIs in the PHY or Extender, but not both





                                  One or the other (not both)                                  One or the other (not both)



                                    800GMII           RS-FEC path       FEC-to-FEC path      RS-FEC path            800GMII
                                       Extender          FLR < 0.1E-11   FLR < 6E-11 per 174A.5   FLR < 0.1E-11             Extender
                             FLR < 0.1E-11            per 174A.4    CRC error ratio calculated     per 174A.4         FLR < 0.1E-11
                                        per 174A.4                               on this basis                                    per 174A.4


                                                                                    FEC                          FEC
                                 MII  XS  AUI(s)  XS  MII        AUI(s)                Optical link               AUI(s)        MII  XS  AUI(s)  XS  MII                                                                PCS                                                           PCS                                                        MAC/RS                                                                                                RS-FEC  ER1                                          RS-FEC  ER1                                                                                                MAC/RS



                                                                        PCS-to-PCS path
                                                      FLR < 6.0E-11 per 174A.5 (if no AUIs in PHY)
                                                     FLR < 6.2E-11 per 174A.5 (if no xMII Extender)
                                                                   MAC-to-MAC path
                                                             FLR < 6.2E-11 per 174A.3



March 2025                                                            IEEE 802.3dj Task Force                                                          18

## Page 19

Option #3: Reduce FLR option for ER1 FEC path





                                      Both are permitted in a physical layer                                 Both are permitted in a physical layer
                                                  implementation                                                       implementation
                                                                         FEC-to-FEC path
                                                                 FLR < 5.8E-11
                                                       CRC error ratio re-                                    800GMII           RS-FEC path                         RS-FEC path            800GMII
                                                                                       calculated on this basis                                       Extender          FLR < 0.1E-11                        FLR < 0.1E-11             Extender
                                                                               (reduced from 5.903 to                             FLR < 0.1E-11            per 174A.4                                   per 174A.4         FLR < 0.1E-11
                                                                                           5.706)                                        per 174A.4                                                                                   per 174A.4


                                                                                    FEC                          FEC
                                 MII  XS  AUI(s)  XS  MII        AUI(s)                Optical link               AUI(s)        MII  XS  AUI(s)  XS  MII                                                                PCS                                                           PCS                                                        MAC/RS                                                                                                RS-FEC  ER1                                          RS-FEC  ER1                                                                                                MAC/RS



                                                                        PCS-to-PCS path
                                                      FLR < 6.0E-11 per 174A.5 (if no AUIs in PHY)

                                                                   MAC-to-MAC path
                                                             FLR < 6.2E-11 per 174A.3



March 2025                                                            IEEE 802.3dj Task Force                                                          19

## Page 20

Option #4: add a note that the FLR allocation for the xMII
 Extender can be shared with the RS-FEC path




                                         Total FLR allocation for 800GMII Extender                                 Total FLR allocation for 800GMII Extender
                                      and RS-FEC path is 0.1E-11                                     and RS-FEC path is 0.1E-11




                                    800GMII           RS-FEC path       FEC-to-FEC path      RS-FEC Path            800GMII
                                       Extender                        FLR < 6E-11 per 174A.5                              Extender
                                                     CRC error ratio calculated
                                                                          on this basis


                                                                                    FEC                          FEC
                                 MII  XS  AUI(s)  XS  MII        AUI(s)                Optical link               AUI(s)        MII  XS  AUI(s)  XS  MII                                                                PCS                                                           PCS                                                        MAC/RS                                                                                                RS-FEC  ER1                                          RS-FEC  ER1                                                                                                MAC/RS



                                                                        PCS-to-PCS path
                                                             FLR < 6E-11 per 174A.5

                                                                   MAC-to-MAC path
                                                             FLR < 6.2E-11 per 174A.3



March 2025                                                            IEEE 802.3dj Task Force                                                          20

## Page 21

Option #5: Reduce xMII allocation in half (for all PHY types) and
 allocate same to RS-FEC path





                                      Both are permitted in a physical layer                                 Both are permitted in a physical layer
                                                  implementation                                                       implementation


                                                                         FEC-to-FEC path
                                    800GMII           RS-FEC path                         RS-FEC path            800GMII                                                             FLR < 6E-11 per 174A.5
                                       Extender          FLR < 0.05E-11                        FLR < 0.05-11             Extender                                                     CRC error ratio calculated
                             FLR < 0.05E-11                                                            FLR < 0.05E-11                                                                          on this basis
                                        per 174A.4                                                                                   per 174A.4


                                                                                    FEC                          FEC
                                 MII  XS  AUI(s)  XS  MII        AUI(s)                Optical link               AUI(s)        MII  XS  AUI(s)  XS  MII                                                                PCS                                                           PCS                                                        MAC/RS                                                                                                RS-FEC  ER1                                          RS-FEC  ER1                                                                                                MAC/RS



                                                                        PCS-to-PCS path
                                                      FLR < 6.0E-11 per 174A.5 (if no AUIs in PHY)

                                                                   MAC-to-MAC path
                                                             FLR < 6.2E-11 per 174A.3



March 2025                                                            IEEE 802.3dj Task Force                                                          21

## Page 22

Backup slides





March 2025                                                            IEEE 802.3dj Task Force                                                          22

## Page 23

Editorial changes for option #1



•  Exclude 800GMII Extender from Table 187-1.
•   In 174A.4 and Table 174A add that the allocation for
   the xMII Extender also applies to the segment between
   the 800GBASE-R PCS and the 800GBASE-ER1 FEC.





 March 2025                                                            IEEE 802.3dj Task Force                                                          23

## Page 24

Editorial changes for option #2



•  Add footnote to Table 187-1 that either if there are AUIs
    in the PHY then an 800GMII extender is not permitted
   and vice versa. (Note that D1.4 comment #30 proposes                                                                                   c
    to add a set of 800GAUI-n to Table 187-1).
•   In 174A.4 and Table 174A add that the allocation for
   the xMII Extender also applies to the segment between
   the 800GBASE-R PCS and the 800GBASE-ER1 FEC.



                                                                                      c If one or more 800GAUI-n are implemented in the PHY then
                                                                             an 800GMII Extender is not permitted and vice versa.





 March 2025                                                            IEEE 802.3dj Task Force                                                          24

## Page 25

Editorial changes for option #3



•  Change CRC error ratio limit to 5.706E-11.
•   In 174A.4 and Table 174A add that the allocation for
   the frame loss ratio of 0.1E-11 applies to both the xMII
   Extender and the segment between the 800GBASE-R
  PCS and the 800GBASE-ER1 FEC.





 March 2025                                                            IEEE 802.3dj Task Force                                                          25

## Page 26

Editorial changes for option #4



•   In 174A.4 and Table 174A add that the allocation for
   the applies to the combination of xMII Extender and
   the segment between the 800GBASE-R PCS and the
   800GBASE-ER1 FEC.





 March 2025                                                            IEEE 802.3dj Task Force                                                          26

## Page 27

Editorial changes for option #5



•   In 174A.4 and Table 174A add that the allocation applies equally to the xMII Extender
   and the segment between the 800GBASE-R PCS and the 800GBASE-ER1 FEC.
•  Change the allocation to FLR 0.05E-11, codeword error ratio 1.2E-13, BER 2.11E-4
   and update codeword error ratio and BER columns accordingly.
•  No changes are necessary to the AUIs since the BER for the entire XS-to-XS link or
   RS-FEC-to-ER1 link is sufficient.





                                                                                                0.05E-11   1.2E-13     2.11E-4





 March 2025                                                            IEEE 802.3dj Task Force                                                          27

## Page 28

March 2025                                                            IEEE 802.3dj Task Force                                                          28

## Page 29

Thanks





March 2025                                                            IEEE 802.3dj Task Force                                                          29

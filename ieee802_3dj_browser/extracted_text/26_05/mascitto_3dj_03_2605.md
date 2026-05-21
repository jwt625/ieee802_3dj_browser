# Proposal to add Cl186 test pattern checkers

## Page 1

Proposal to add Cl186
 test pattern checkers
  Addresses comment 211 against D3.0

        Marco Mascitto, Nokia





                       IEEE P802.3dj May 2026 Session                                                 1

## Page 2

Comment





                                                       IEEE P802.3dj May 2026 Session                                                 2

## Page 3

PRBS31 test patterns for ER1

• The PRBS31 test pattern generator operates at a nominal rate of
 100.385723 Gb/s (+/- 50 ppm).
• Each output bit from the generator is copied into the eight
  tributary frame payload areas shown in Figure 186-11.
• There needs to be eight instances of PRBS31 test pattern
 checkers, one for each FEC flow, operating at that same nominal
  rate of 100.385723 Gb/s (+/- 50 ppm).





                                                        IEEE P802.3dj May 2026 Session                                                 3

## Page 4

Proposed change to Figure 186-3





                  Test pattern                                                                                             Test pattern
                  generator                                                                                       checkers





                                                        IEEE P802.3dj May 2026 Session                                                 4

## Page 5

Proposed text changes (1)

• Modify CL186.2.1 (page 648, line 29):

Replace:
In the receive direction, the 800GBASE-ER1 FEC sublayer synchronization
process continually monitors the PMA:IS_SIGNAL.indication primitive.

With:
When the receive function is in normal mode, the 800GBASE-ER1 FEC
sublayer synchronization process continually monitors the
PMA:IS_SIGNAL.indication primitive.



                                                        IEEE P802.3dj May 2026 Session                                                 5

## Page 6

Proposed text changes (2)

• Add a new paragraph to the end of 186.2.1 (page 648, line 41):


When the receive function is in test pattern mode, it operates identically
to when it is in normal mode, with the exception that the output of the
demapper passes each of the eight FEC flows to an associated pattern
checker instance, as described in 186.2.4.11.





                                                        IEEE P802.3dj May 2026 Session                                                 6

## Page 7

Proposed text changes (3)

• Create a new clause 186.2.4.11, with the following text:


The FEC sublayer shall include eight PRBS31 test pattern checkers, one for each
FEC flow presented by the GMP demapper. The group of eight PRBS31 test pattern
checkers are enabled by the FEC control variable rx_test_mode (set to 1).
For the test configuration illustrated in Figure 174A-2, each PRBS31 test pattern
checker instance shall include the block error detection and 17 related counters, as
defined in Annex 174A.9.





                                                        IEEE P802.3dj May 2026 Session                                                 7

## Page 8

Proposed text changes (4)

• Fix typo in Table 186-7: replace FEC_tx_test_mode with tx_test_mode.
• Add a new control variable for rx_test_mode in Table 186-7.
• Propose using the same control register bits as Cl184.


                                               MDIO     MDIO
                                                           Variable
                     Control variable                                        register/bit   register/bit
                                                            reference
                                                           number     reference
    tx_test_mode                                            186.2.3.12     1.1501.3      45.2.1.170

    rx_test_mode                                            186.2.4.11     1.1501.0      45.2.1.170





                                                        IEEE P802.3dj May 2026 Session                                                 8

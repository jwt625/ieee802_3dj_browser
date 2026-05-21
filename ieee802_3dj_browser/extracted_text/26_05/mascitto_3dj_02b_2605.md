# 800GBASE-LR1 & ER1 support of APSU with refactored FSMs

## Page 1

800GBASE-LR1 & ER1 support
of APSU with refactored FSMs
                   Addresses comment 140 against D3.0

                        Marco Mascitto, Nokia
                            Luz Osorio, Nokia
                       Tom Huber, Nokia





                                           IEEE P802.3dj May 2026 Session                                                 1

## Page 2

Supporters

• Matt Brown (Qualcomm)
• Mike Dudek (Marvell)
• Gary Nicholl (Cisco)
• Sebastien Gareau (Ciena)
• Jeffery Maki (HPE)





                                                        IEEE P802.3dj May 2026 Session                                                 2

## Page 3

Overview
• The presentation explores how one might map the functionality
 described in brown_178b_01_260422 (for 800GBASE-LR1) and
 nicholl_178b_01_260422 (for 800GBASE-ER1) if the APSU FSMs
 were refactored according to huber_178b_01_260414.
• Key postulates in the refactoring proposal:
    • “Training” is PMD specific and means different things for different PMDs.
    Not all PMDs need to be trained, but all need to support APSU.
    • The refactored ILT FSM only provides the functionality to train lanes of an
     interface and report this status to the RTS FSM.
          • There is one instance of this ILT FSM per lane.
          •  It does not switch the transmit mode of a lane.
    • The refactored RTS FSM is wholly responsible for setting the transmit
    mode and includes a new tx_mode <= RTS, allowing the transmitter to
     signal RTS
          • Signaling RTS is PMD specific and is a different signal for different PMDs.


                                                        IEEE P802.3dj May 2026 Session                                                 3

## Page 4

Signaling RTS with refactored FSMs

• The signal used to represent RTS is now interface specific.
• A tx_mode <= RTS is how the RTS signal is forwarded from an interface
  to its peer interface.
• Those interfaces that make use of the E1 format or the O1 format use
 the CT bit to signal RTS (i.e., nothing changes for these).
• The LR1 and ER1 PMDs don’t train and don’t have associated training
 frame formats, so there is no CT bit to exploit. The current proposal is:
     • LR1 represents RTS by unsquelching the transmitter.
     • ER1 represents RTS with a specific MNT value in the CSTAT octet.
• These coherent PMDs don’t train, so there is no instantiation of the ILT
 FSM per lane (or per interface) required.
• These coherent PMDs need to support APSU, so there is an instance of
 the RTS FSM per interface.




                                                        IEEE P802.3dj May 2026 Session                                                 4

## Page 5

Test the new paradigm: APSU should complete in these two applications with only
   RTS FSMs instantiated on the blue ISLs. Green ISLs have both ILT and RTS FSMs.




      800GBASE-LR1
            application





800GBASE-ER1/ER1-20
            application





From mascitto_3dj_01_2603
                                                                IEEE P802.3dj May 2026 Session                                                 5

## Page 6

800GBASE-LR1
Supporting APSU with refactored FSMs





                                                        IEEE P802.3dj May 2026 Session                                                 6

## Page 7

reset or mr_restart



Blue is here                                                                 Green is here

                                                               Green Interface
                                                                                      1.  Stay here unit reset and mr_restart are false




                                                                     Blue Interface
                                                                                      1.  Stay here until reset and mr_restart are false





                                                 IEEE P802.3dj May 2026 Session                                                 7

## Page 8

Start training


                                                                 Green Interface
                                                                     Green is here            1.  Set local_rts and remote_rts to false
                                                                                         2.  Use local clock
                                                                                         3.  Change tx_mode to training
Blue is here                                                                               4.  Stay here until isl_ready



                                                                       Blue Interface
                                                                                         1.  Set local_rts and remote_rts to false
                                                                                         2.  Use local clock
                                                                                         3.  Set tx_mode <= training, which is equivalent to
                                                                                       tx_disable <= true
                                                                                         4.   Isl_ready implicitly always true, so transition to
                                                                   TRAINING_COMPLETE
                                                                                         5.  Set tx_mode <= !RTS, which is equivalent to
                                                                                       tx_disable <= true
                                                                                         6.  Stay here until adjacent_intf_rx_ready

                                                    IEEE P802.3dj May 2026 Session                                                 8

## Page 9

Green isl_ready


                                                                 Green Interface
                                                                                         1.   Transition to TRAINING_COMPLETE
                                                                                         2.  Set tx_mode <= !RTS, which means keep sending
                                                                      E1 frames on local clock with CT bit set to 1
Blue is here                                                          Green is here            3.  Stay here until adjacent_intf_rx_ready



                                                                       Blue Interface
                                                                                         1.  Stay here until adjacent_intf_rx_ready





                                                    IEEE P802.3dj May 2026 Session                                                 9

## Page 10

Meanwhile,

READY
                                       at ISL A…

                ISL A has finished training and transitions to the
                       LOCAL_RTS state
                                          Green Interface
                                                   1.  TRAINING_COMPLETE
                                                   2.  Set tx_mode <= !RTS, which means keep sending
                                          E1 frames on local clock with CT bit set to 1
                                                   3.   This interface !uses_recovered_clock and its
                                                    adjacent_intf_rx_ready is always true
                                                   4.   Transitions to LOCAL_RTS
    Green is here                                     5.  Set local_rts <= true
                                                   6.  Sets tx_mode <= RTS, which means send E1
                                              frames with CT = 0 using mission clock
                                                   7.  Stay here until remote_rts

               This AUI component’s receiver now seeing E1 frames with CT = 0 (so it has remote_rts),
                      which is the implicit signal for SIGNAL_OK parameter = READY
                                                           (i.e., E1 frames with CT = 0 AND local_tf_lock means service interface can signal READY)

                                               IEEE P802.3dj May 2026 Session                                                 10

## Page 11

Blue interface READY      READY                          READY


                                                                 Green Interface
                                                                                          1.  Stay here until adjacent_intf_rx_ready



                                                                      Green is here

                                                                       Blue Interface
                                                                                          1.  SIGNAL_OK parameter = READY, therefore
                                                                                       adjacent_intf_rx_ready
                                                                                          2.  Switch to using the mission clock
                                                                                          3.  Wait until forward_rts_timer expires
Blue is here                                                                               4.  Set local_rts <= true
                                                                                          5.  Set the tx_mode <= RTS, which means unsquelch
                                                                      and send local_pattern* using mission clock
                                                                                          6.  Stay here until remote_rts

                                                            *This PMD interprets reception of local_pattern
                                                     as SIGNAL_OK = READY

                                                     IEEE P802.3dj May 2026 Session                                                 11

## Page 12

Green interface READY      READY                          READY


                                                                 Green Interface
                                                                                          1.  SIGNAL_OK parameter = READY, therefore
                                                                                       adjacent_intf_rx_ready
                                                                                          2.  Switch to using the mission clock
                                                                                          3.  Wait until forward_rts_timer expires
                                                                                          4.   Transition to LOCAL_RTS





Blue is here                                                       Green is here

                                                                       Blue Interface
                                                                                          1.  Stay here until remote_rts



                                                     IEEE P802.3dj May 2026 Session                                                 12

## Page 13

READY                                              READY                           READY                                    Meanwhile,

             READY                          READY                                           at ISL C…

                                                                     Green Interface*This allows ISL B to enter the READY
  state, which in turn allows ISL A to                                                 1.  TRAINING_COMPLETE
                                                                                                 2.  Set tx_mode <= !RTS, which means keep sending
       enter the READY state                                                                            E1 frames on local clock with CT bit set to 1
                                                                                                 3.   This interface !uses_recovered_clock and its
                                                                                             adjacent_intf_rx_ready is always true
                                                                                                4.   Transitions to LOCAL_RTS
                                                                                                 5.  Set local_rts <= true
                                                                                                 6.  Sets tx_mode <= RTS, which means send E1
                                                                                  frames with CT = 0 using mission clock*


                                                                                  Green is here





                                                           IEEE P802.3dj May 2026 Session                                                 13

## Page 14

READY                                      READY                           READY                                           Green interface

      READY                          READY                          READY                                                forwards RTS


                                                                 Green Interface
                                                                                          1.  Set local_rts <= true
                                                                                          2.  Set tx_mode <= RTS, which means send E1 frames
                                                                                    with CT = 0 using mission clock
                                                                                          3.  Peer interface receives RTS and transitions to
                                                                      BOTH_DIR_RTS state



                                                                       Blue Interface
                                                                                          1.  Both local_rts and remote_rts are true                                                                  Green is here
                                                                                          2.   Transition to BOTH_DIR_RTS state and wait until
                                                                                   the propagation_timer expires

Blue is here





                                                     IEEE P802.3dj May 2026 Session                                                 14

## Page 15

READY                                      READY                           READY                                           Green interface

      READY                          READY                          READY                                        BOTH_DIR_RTS


                                                                 Green Interface
                                                                                          1.  Both local_rts and remote_rts are true
                                                                                          2.   Transition to BOTH_DIR_RTS state and wait until
                                                                                   the propagation_timer expires




                                                                       Blue Interface
                                                                                          1.  Waiting until propagation_timer expires




Blue is here                                                         Green is here





                                                     IEEE P802.3dj May 2026 Session                                                 15

## Page 16

OK
                                    OK                           OK            Tx_mode <= data       OK                           OK                          OK


                                                                 Green Interface
                                                                                          1.   Transitions to PATH_UP state after propagation
                                                                                    timer expires
                                                                                          2.  Sets tx_mode <= data




                                                                       Blue Interface
                                                                                          1.   Transitions to PATH_UP state after propagation
                                                                                    timer expires
                                                                                          2.  Sets tx_mode <= data





Blue is here                                                          Green is here
                                                     IEEE P802.3dj May 2026 Session                                                 16

## Page 17

800GBASE-ER1
Supporting APSU with refactored FSMs





                                                        IEEE P802.3dj May 2026 Session                                                 17

## Page 18

reset or mr_restart



Blue is here                                                                 Green is here

                                                               Green Interface
                                                                                      1.  Stay here unit reset and mr_restart are false




                                                                     Blue Interface
                                                                                      1.  Stay here until reset and mr_restart are false





                                                 IEEE P802.3dj May 2026 Session                                                 18

## Page 19

Start training


                                                                 Green Interface
                                                                     Green is here            1.  Set local_rts and remote_rts to false
                                                                                         2.  Use local clock
                                                                                         3.  Change tx_mode to training
Blue is here                                                                               4.  Stay here until isl_ready



                                                                       Blue Interface
                                                                                         1.  Set local_rts and remote_rts to false
                                                                                         2.  Use local clock
                                                                                         3.  Set tx_mode <= training, which sets the MNT bits
                                                                                        to 010
                                                                                         4.   Isl_ready implicitly always true, so transition to
                                                                   TRAINING_COMPLETE
                                                                                         5.  Set tx_mode <= !RTS, which sets the MNT bits to
                                                                        010 (IN_PROGRESS)
                                                                                         6.  Stay here until adjacent_intf_rx_ready

                                                    IEEE P802.3dj May 2026 Session                                                 19

## Page 20

Green isl_ready


                                                                 Green Interface
                                                                                         1.   Transition to TRAINING_COMPLETE
                                                                                         2.  Set tx_mode <= !RTS, which means keep sending
                                                                      E1 frames on local clock with CT bit set to 1
Blue is here                                                          Green is here            3.  Stay here until adjacent_intf_rx_ready



                                                                       Blue Interface
                                                                                         1.  Stay here until adjacent_intf_rx_ready





                                                    IEEE P802.3dj May 2026 Session                                                 20

## Page 21

Meanwhile,

READY
                                       at ISL A…

                ISL A has finished training and transitions to the
                       LOCAL_RTS state
                                          Green Interface
                                                   1.  TRAINING_COMPLETE
                                                   2.  Set tx_mode <= !RTS, which means keep sending
                                          E1 frames on local clock with CT bit set to 1
                                                   3.   This interface !uses_recovered_clock and its
                                                    adjacent_intf_rx_ready is always true
                                                   4.   Transitions to LOCAL_RTS
    Green is here                                     5.  Set local_rts <= true
                                                   6.  Sets tx_mode <= RTS, which means send E1
                                              frames with CT = 0 using mission clock
                                                   7.  Stay here until remote_rts

               This AUI component’s receiver now seeing E1 frames with CT = 0 (so it has remote_rts),
                      which is the implicit signal for SIGNAL_OK parameter = READY
                                                           (i.e., E1 frames with CT = 0 AND local_tf_lock means service interface can signal READY)

                                               IEEE P802.3dj May 2026 Session                                                 21

## Page 22

Blue interface READY      READY                          READY


                                                                 Green Interface
                                                                                          1.  Stay here until adjacent_intf_rx_ready



                                                                      Green is here

                                                                       Blue Interface
                                                                                          1.  SIGNAL_OK parameter = READY, therefore
                                                                                       adjacent_intf_rx_ready
                                                                                          2.  Switch to using the mission clock
                                                                                          3.  Wait until forward_rts_timer expires
Blue is here                                                                               4.  Set local_rts <= true
                                                                                          5.  Set the tx_mode <= RTS, which sets the MNT bits
                                                                                         to 001 (READY)
                                                                                          6.  Stay here until remote_rts

                                                            *This PMD interprets reception of MNT = 001 as
                                                SIGNAL_OK = READY

                                                     IEEE P802.3dj May 2026 Session                                                 22

## Page 23

Green interface READY      READY                          READY


                                                                 Green Interface
                                                                                          1.  SIGNAL_OK parameter = READY, therefore
                                                                                       adjacent_intf_rx_ready
                                                                                          2.  Switch to using the mission clock
                                                                                          3.  Wait until forward_rts_timer expires
                                                                                          4.   Transition to LOCAL_RTS





Blue is here                                                       Green is here

                                                                       Blue Interface
                                                                                          1.  Stay here until remote_rts



                                                     IEEE P802.3dj May 2026 Session                                                 23

## Page 24

READY                                              READY                           READY                                    Meanwhile,

             READY                          READY                                           at ISL C…

                                                                     Green Interface*This allows ISL B to enter the READY
  state, which in turn allows ISL A to                                                 1.  TRAINING_COMPLETE
                                                                                                 2.  Set tx_mode <= !RTS, which means keep sending
       enter the READY state                                                                            E1 frames on local clock with CT bit set to 1
                                                                                                 3.   This interface !uses_recovered_clock and its
                                                                                             adjacent_intf_rx_ready is always true
                                                                                                4.   Transitions to LOCAL_RTS
                                                                                                 5.  Set local_rts <= true
                                                                                                 6.  Sets tx_mode <= RTS, which means send E1
                                                                                  frames with CT = 0 using mission clock*


                                                                                  Green is here





                                                           IEEE P802.3dj May 2026 Session                                                 24

## Page 25

READY                                      READY                           READY                                           Green interface

      READY                          READY                          READY                                                forwards RTS


                                                                 Green Interface
                                                                                          1.  Set local_rts <= true
                                                                                          2.  Set tx_mode <= RTS, which means send E1 frames
                                                                                    with CT = 0 using mission clock
                                                                                          3.  Peer interface receives RTS and transitions to
                                                                      BOTH_DIR_RTS state



                                                                       Blue Interface
                                                                                          1.  Both local_rts and remote_rts are true                                                                  Green is here
                                                                                          2.   Transition to BOTH_DIR_RTS state and wait until
                                                                                   the propagation_timer expires

Blue is here





                                                     IEEE P802.3dj May 2026 Session                                                 25

## Page 26

READY                                      READY                           READY                                           Green interface

      READY                          READY                          READY                                        BOTH_DIR_RTS


                                                                 Green Interface
                                                                                          1.  Both local_rts and remote_rts are true
                                                                                          2.   Transition to BOTH_DIR_RTS state and wait until
                                                                                   the propagation_timer expires




                                                                       Blue Interface
                                                                                          1.  Waiting until propagation_timer expires




Blue is here                                                         Green is here





                                                     IEEE P802.3dj May 2026 Session                                                 26

## Page 27

OK
                                    OK                           OK            Tx_mode <= data       OK                           OK                          OK


                                                                 Green Interface
                                                                                          1.   Transitions to PATH_UP state after propagation
                                                                                    timer expires
                                                                                          2.  Sets tx_mode <= data




                                                                       Blue Interface
                                                                                          1.   Transitions to PATH_UP state after propagation
                                                                                    timer expires
                                                                                          2.  Sets tx_mode <= data, which sets the MNT bits to
                                                                        000 (OK)





Blue is here                                                          Green is here
                                                     IEEE P802.3dj May 2026 Session                                                 27

## Page 28

Summary

• APSU can complete successfully for these two coherent PMD
 applications by only instantiating an RTS FSM at the PMD
    • No ILT FSM was required
• The result is a very natural, intuitive mapping of the signals chosen
 to represent RTS for LR1 and ER1
• Future PMDs can benefit from the refactored model, as they may
 not support ILT but can take advantage of APSU’s plug-n-play
  functionality





                                                        IEEE P802.3dj May 2026 Session                                                 28

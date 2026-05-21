# 800GBASE-LR1 Coherent APSU Continued

## Page 1

800GBASE-LR1 Coherent
   APSU Continued
                   Matt Brown, Qualcomm
                          Jeff Slavick, Broadcom
                    Gary Nicholl, Cisco
                   Adee Ran, Cisco
                 Marco Mascitto, Nokia
                 Leon Bruckman, Nvidia
                        Eric Maniloff, Ciena


                                                                                                               1

## Page 2

Introduction

• Task force discussions on Monday led to apparent preference for
 the encoded PRBS31 sequence to indicate RTS state
• We also need to think about how we would map the signaling
 using PRBS31 and inverse into the APSU state diagrams.
• But we had not thought to consider squelch as an option.
    • Perhaps we should give this a little thought.
• These slides will explore both.
• This slide package is not a recommendation.





                                                                                                                              2

## Page 3

Straw polls





                                             Based on these two straw polls for 800GBASE-
                                          RL1 the room seems to be most supportive of
                                                     using PRBS31 and inverse for signaling the
                                      RTS state.





                                                                                                                              3

## Page 4

Retimer model (clocking perspective)


   Regardless, transition to/from mission clock and mission data is based on the retimer model
    in Figure 178B-13. This transition requires careful coordination accommodated by RTS
   signaling and state diagrams.





         AUI ISL                                           Coherent ISL





                                                                                                                              4

## Page 5

APSU state machines required at each of the 6 interfaces





800GBASE-LR1                                                                                                                  5

## Page 6

Using PRBS31 and PRBS31
   inverted (no squelch)





                                                                                                             6

## Page 7

General

• Use the local_pattern path on the state diagram.
• Some state machine variables need to be redefined.
• Note state diagram is required for careful switchover of clocks
 from local clock to adjacent clock, then switch to data.
• PRBS31 encoded by Inner FEC used to convey not RTS (or
 equivalently tx_disable = true).
    • Permits currently defined pattern checker to be used to detect.
• Inverted PRBS31 encoded by Inner FEC used to convey RTS.
    • This is an intermediate pattern sent while waiting for reliable data from
     the adjacent interface.




                                                                                                                              7

## Page 8

local_rx_ready





For 800GBASE-LR1, it is not waiting for a PAM4 signal.

Need to reword to be universal to both PAM4 and the coherent DP-16QAM.

So change “PAM4 signal” to “valid signal with appropriate modulation format” or similar.

This change is also needed for the squelch as signaling method.




                                                                                                                                  8

## Page 9

State machine variable tx_disable





For 800GBASE-LR1, the behavior in response to tx_disable state is as follows:
tx_disable is true: transmit PRBS31 pattern encoded by the Inner FEC
tx_disable is false and tx_mode is local_pattern: transmit inverted PRBS31 pattern encoded by the Inner FEC
tx_disable is false and tx_mode is data: transmit data from the adjacent encoded by the Inner FEC

Potential implementation of this is covered on later slides.




                                                                                                                                  9

## Page 10

State machine variable remote_rts





We will need an exception for remote_rts along the following lines. This variable is set to true if not detecting
PRBS31 encoded by the Inner FEC and local_rx ready is set to true. It is otherwise set to false.

A later slide provide potential implementation of this as an exception in Clause 185.

The peer interface might be sending mission data rather than PRBS31 before remote_rts is asserted. Other
information from the PMA might be helpful but requires further definition of these service interfaces to convey
the information.


                                                                                                                                  10

## Page 11

Local transmitter is sending
                                                                                        PRBS31 encoded by the Inner
                                                                                                  FEC. Not squelched.

                                                                                                 The PMD behavior here would
                                                                                                     be different from copper and
                                                                                    IMMD optical PMDs.

  Waiting for adjacent interface then send
  inverted PRBS31 encoded by Inner FEC.
  Waiting for peer to transmit then Rx to adapt.
  Could happen in either order.
  Note that until Rx has adapted, we cannot
  identify which PRBS31 state is being sent.





Transmitter is inverted PRBS31 encoded by
Inner FEC.
Tx clock is derived from adjacent interface.
Rx is receiving a good signal and has
completed adaptation.




       Inner FEC now encodes the data from the
       adjacent interface (mission data).



                                                                                                                                    11

## Page 12

Implementation: New APSU subclause


Add a new subclause in Clause 185 as follows:


185.x.x Autonomous path startup functions (APSU) functions
A PMD shall provide the ready-to-send (RTS) function and the ILT function as specified in Annex 178B.
The variable mr_training_enable is always set to false.
When tx_disable is true, the PMD transmits PRBS31 encoded by the 800GBASE-LR1 Inner FEC, as defined for the
test pattern generator in 184.6.1.
When tx_disable is false and tx_mode is local_pattern (see 178B.8.3.1) the PMD transmits inverted PRBS31 encoded
by the 800GBASE-LR1 Inner FEC, as defined for the test pattern generator in 184.6.1, except that all PRBS31 bits are
inverted.
When tx_disable is false and tx_mode is data transmit data from the adjacent interface encoded by the Inner FEC. [this
sentence may not be required as a similar sentence is not provided in other PMD clauses]
The remote_rts variable is redefined as follows. The remote_rts is set to false in the QUIET state. Remote_rts is set to
true after failing to identify PRBS31 encoded by Inner FEC.


Note that we might need to be prescriptive about how PRBS31 is identified as being present or not.


                                                                                                                             12

## Page 13

Detecting PRBS31

• Detection of PRBS31 might be accomplished by monitoring errors over an
  appropriate window using the PRBS31 test pattern checker defined in
  184.6.2.
• Note however that the checker provides only a set of bin counters that need
  to be summed together. An alternate method, perhaps at the discretion of
  the implementer, may be needed.





                                                                                                                             13

## Page 14

Generating PRBS31





PRBS31 test pattern input to the Inner
FEC is defined in 184.6.1.

Note that the (not inverted) PRBS31
generator, shown in Figure 49-9,
includes an inversion of the feedback
shift register.

Inverted PRBS31 defined as an
alternate pattern requires a second
inversion.

## Page 15

Service interface

• Need to update the 800GBASE-LR1 sublayer service interfaces to
 include signal_ok in the downward direction.
    • FEC:SIGNAL.request(SIGNAL_OK) [above]
    • PMD:SIGNAL.request(SIGNAL_OK) [below]

• This is also need for the squelch signaling method.





                                                                                                                             15

## Page 16

Switching from PRBS31 to data

• The PRBS31 test pattern generator
  is replacing aligned/deskewed PCS
 lanes as provided in the Inner FEC.
• Switching from PRBS31 pattern to
 data requires both signal_ok from
 above to be OK but also the local
 alignment lock and deskew to be
 complete.
• Need to work this into the process.
• Note this consideration is relevant
 to the squelch method as well.


                                                                                                                             16

## Page 17

Observations

• RTS signaling using PRBS31 and inverse is viable.
• Previous slides provided some suggestions in defining.
• There are a number of issues to resolve to have complete
 proposal.





                                                                                                                             17

## Page 18

800GBASE-LR1 APSU using
         squelch





                                                                                                                   18

## Page 19

APSU with squelch + PRBS31

• For 800GBASE-LR1, squelch does not result in a system performance
  issue since it is not used in a multiple wavelength, amplified system.
• However, receiver adaption will likely take much longer than for an
 IMDD receiver.
     • Is this an issue?
• While waiting for mission data fill the Inner FEC with PRBS31.
• Use tx_disable as we do for IMDD to squelch the PMD output.
• The local_pattern path on the training control state diagram (Figure
 178B-10) can otherwise be used with only minor rewording.





                                                                                                                             19

## Page 20

Transmit disable





                                                  Transmit disable is already defined for
                                          800GBASE-LR1. The definition is essentially
                                                    the same as for the IMDD PMDs.

                                                                                       It is currently optional, but would have to be
                                              mandatory if we need it for APSU.





                                                                                                                             20

## Page 21

Local transmitter is squelched.

                                                                                                                    This is same behavior as
                                                                                                            copper and IMDD PMDs.





 Waiting for adjacent interface then enable TX
 and send PRBS31 within Inner FEC.
 Waiting for peer to transmit, then Rx to adapt.
 Could happen in either order.





Transmitter is not squelched.
Sending PRBS31 encoded by Inner FEC.
Tx clock is derived from adjacent interface.
Rx is receiving a good signal and has
completed adaptation.




     Inner FEC now encodes the data from the
     adjacent interface (mission data).



                                                                                                                                   21

## Page 22

New APSU subclause


Add a new subclause in Clause 185 as follows:


185.x.x Autonomous path startup functions (APSU) functions
A PMD shall provide the ready-to-send (RTS) function and the ILT function as specified in Annex 178B.
The variable mr_training_enable is always set to false.
When tx_mode is local_pattern (see 178B.8.3.1) the PMD transmits PRBS31 encoded by the 800GBASE-LR1
Inner FEC as defined for the test pattern generator in 184.6.1.





                                                                                                                             22

## Page 23

Observations

• RTS signaling using squelch is viable.
• The mapping is simpler in some ways compared with the PRBS31
 method.
• Previous slides provided some suggestions in defining.
• There are a number of issues to resolve to have complete
 proposal; but fewer than for the PRBS31 method.





                                                                                                                             23

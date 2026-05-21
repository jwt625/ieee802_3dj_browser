# ILT Training FSM Update

## Page 1

ILT Training FSM Update

    comments #463, 45, 230, 481

                     Jeff Slavick (Broadcom)
                 Adee Ran (Cisco)




                                                                                                       1

## Page 2

Supporters

Matt Brown (Alphawave Semi)

Marco Mascitto (Nokia)

Leon Bruckman (Nvidia)

Kent Lusted (Synopsys)





                                                                                                                      2

## Page 3

ReferenceNomenclature                                                                                                               Interface (this)


                                                                                        adjacent                   peer
Adjacent interface:                                                                interface                      interface

     Interface whose service interface is
                                                                                                                 medium
connected (directly or indirectly) with this      RX            TX         RX
interface (logical).  There may be multiple
sub-layers between the two ILT interfaces.
                                                                          Intf 0                    Intf 1               Intf 2                                                          Device
Peer interface:

          Interface that’s connected with
this interface through a medium of some
type (physical)



                                                                                                                      3

## Page 4

Example of Peer and Adjacent Interfaces in a Link





                                                                                           Adjacent interfaces

                                                                                   Peer interfaces
                                                                                                                      4

## Page 5

Flow of the start-up process between adjacent ISLs


                                                                                                                         medium                                                                                                                          fwd_clk
When using training frames, an interface has           RX            TX         RX                                                                                          SIGNAL_OK
information about the peer interface state, the
adjacent interface and its own state.
                                                                                                                                  remote_rx_rdy             local_rx_rdy
                                                                                  Intf 0                    Intf 1               Intf 2This permits starting training with the peer                        Device
interface using a local clock prior to the adjacent                                                                                                                     When using
                                                                                                                                                                                          traininginterface supplying a stable data mode clock (fwd_clk).                                                                                                                                                      frames
The swap from local clock to data mode clock occurs when adjacent interface, peer interface and
local interface are fully adapted and the adjacent interface Rx is receiving data mode clock..

The Ready-To-Send (RTS) indicator is used to denote the signal is operating on data mode clock.
Path start-up process cascades the RTS indicator down the path beginning from the RS. This is
encoded in the Continue Training field of the training frames.





                                                                                                                      5

## Page 6

ILT FSMs

There are two state diagrams that control the behavior of the Start-up process.

Per interface RTS update state diagram (Figure 178B-9) currently managing:

 ●  Clock Forwarding state
 ●  Service Interface SIGNAL_OK state set by training_status variable
 ● RTS indicator

Per lane Training control state diagram (Figure 178B-10) currently managing:

 ●  Tx data mode & pattern
 ●  Transmit disable state
 ●  Per lane training/receiver status



                                                                                                                      6

## Page 7

RTS update state diagram (Figure 178B-9)

This diagram is new for ILT compared to legacy PMD Control functions
(Clause 162, 136, 93, 72).

Its addition is to support Path-Startup and should be limited to changing the Tx
state to “Ready To Send” state.

This assignment of the training_status variable needs to be removed from (Figure
178B-9) as that’s information to be sent to another interface, not used by the local
interface.





                                                                                                                      7

## Page 8

Operation with training
(mr_training_enable=true)





                                                                                            8

## Page 9

How do we communicate these states?


peer & local rx rdy: Existing definition of isl_ready is valid. After local and peer
Rx are done adapting.

Adj Rx done adapting: Add a new lane_training_status state of TRAINED that
indicates local_rx_ready and remote_rx_ready are both true. This is used in
training_status state generation which is mapped to SIGNAL_OK

Adj Rx receiving data clk: Existing definition of remote_rts is valid. (true when
CT=0 on all lanes) This is mapped in to SIGNAL_OK



                                                                                                                                                                                            lane_training_statusSIGNAL_OK primitive is used to transfer the above states to the adjacent                                                                                                                           ⇐TRAINED
interface and is mapped from training_status variable. Define the states of
training_status to be as follows:

FAIL: Any lane_training_status is FAIL
OK: All lane_training_status are OK
READY: remote_rts is true AND all lanes have lane_training_status of
TRAINED or OK with at least one lane being TRAINED.
IN_PROGRESS: At least one lane has lane_training_status of IN_PROGRESS
and no lanes have lane_training_status of FAIL.
                                                                                                                      9

## Page 10

Make RTS update state diagram be just about the Tx



                                                                                                                                                                                                                    !adjacent_intf_rx_ready                                                                      Replacing adjacent_isl_ready
Remove adjacent_remote_rts and
adjacent_isl_ready variables definitions and add
adjacent_intf_rx_ready.


adjacent_intf_rx_ready

        Boolean variable that is derived from the
received SIGNAL_OK primitive on the service
interface.  It is set to TRUE when SIGNAL_OK is
either READY or OK and FALSE otherwise.




                                                                                                                      10

## Page 11

Operation without training
(mr_training_enable=false)





                                                                                              11

## Page 12

Slides to cover changes for local pattern
mode support are provided in the backup.

              Review of the proposed solution and
               feedback is appreciated.





                                                                                                                12

## Page 13

Modifications to D2.1

Following slides summarize the changes.





                                                                                                                      13

## Page 14

Update (1 / 3)

Changes to Figure 178B-10 highlighted in red.

Define the states of training_status in 178B.7.2.1 to be as
follows:

FAIL: Any lane_training_status is FAIL
OK: All lane_training_status are OK
READY: remote_rts is true AND all lanes have
lane_training_status of TRAINED or OK with at least one lane                                                                                                                                                                                            lane_training_status
                                                                                                                                                    <= TRAINEDbeing TRAINED.
IN_PROGRESS: At least one lane has lane_training_status of
IN_PROGRESS and no lanes have lane_training_status of FAIL.





                                                                                                                      14

## Page 15

Update (2 / 3)



                                                                                                                                                                                                                    !adjacent_intf_rx_ready
Changes to Figure 178B-9 indicated in red.

Remove adjacent_remote_rts and adjacent_isl_ready
variables definitions and add adjacent_intf_rx_ready as
follows:

adjacent_intf_rx_ready

         Boolean variable that is derived from the
received SIGNAL_OK primitive on the service interface.
It is set to TRUE when SIGNAL_OK is either READY or
OK and FALSE otherwise.




                                                                                                                      15

## Page 16

Update ( 3 / 3 )

Add the following definition into 178B.3:

Adjacent interface:

         Interface whose service interface is connected (directly or indirectly) with
this interface.  There may be multiple sub-layers between the two ILT interfaces.
For example, in Figure 178B-1 the first AUI component above (left) of the
PHY_XS and the first AUI component below (right) of the PCS (for the Physical
Layer on the left) are adjacent interfaces of each other.





                                                                                                                      16

## Page 17

Thank you





                                                                                 17

## Page 18

Back up





                                                                            18

## Page 19

Flow of the start-up process


                                                                                                                         medium                                                                                                                          fwd_clk
When using training frames, an interface has       RX            signal_ok   TX         RX
information about the peer interface state, the
adjacent interface and its own state.                                                              remote_rx_rdy             local_rx_rdy                                                                                  Intf 0                    Intf 1               Intf 2                                                                Device

                                                                                                                     When usingThis permits starting training with the peer
                                                                                                                                                                                          training
interface before the adjacent interface is supplying a data mode fwd_clk.                frames

When using local pattern, the flow of information is unidirectional across the medium;
so the interface must wait to send data until the TX is running on its data mode clock
as we only have two states “squelch” and “signal” (FAIL / OK).

Path start-up cascades the RTS indicator from RS end down the path. Training frames
use the Continue Training field; local pattern we unsquelch.

                                                                                                                      19

## Page 20

What about local pattern mode?


For mr_training_en = false:

In local pattern mode Tx and Rx are disjoint - one can be ready while other
is still “off”. The Tx needs to wait until it’s on mission clock (local_rts = true
[item 1,2,3]) to begin transmitting, prior to peer Rx running adaptation. The
Rx needs to adapt as soon as it sees data, and set lane_training_status to
TRAINED when ready, which indicates the adjacent interface Tx may now
swap to mission clock.

The following are the updates to Figure 178B-10 shown to right:

  ●   Ensure Tx is squelched for at least the quiet timer duration. Then
      support either Tx or Rx completing first.
  ●   Unsquelch Tx once its swapped to mission clock (local_rts = true)
  ●   Set lane_training_status to TRAINED when Rx is ready
  ●   Monitor if local_rts changes from true to false, go back to QUIET to
      squelch for a minimum period of time.
  ●   Monitor if local_rx_ready changes from true to false, go back to
     QUIET to squelch for a minimum period of time.

                                                                                                                      20

## Page 21

Modifications to D2.1

Following slides summarize the changes for both modes of training (training
frames and local pattern).





                                                                                                                      21

## Page 22

A
Update (1 / 3)



                                                                                                                                                                                                                                                  !mr_training_en *
                                                                                                                                                                                                                                        quiet_timer_done *
Changes to Figure 178B-10 highlighted in red.                                                                                                     local_rts
                                                                                                                 SEND_LOCAL
                                                                                                                                                                                                   tx_mode <= local_pattern
                                                                                                                                                                                                                                               tx_disable <= !local_rts

                                                                                                                                                                                                                                                       local_rx_readyDefine the states of training_status in 178B.7.2.1 to be as                                    !local_rts *
                                                                                                                                                                                                                                  tx_disable *
                                                                                                                                                                                                                                 !local_rx_ready
follows:                                                                                                                                                                                                                                                                   !local_rts *
                                                                                                                                                                                                                                               !tx_disable *
                                                                                                                                                                                                                                      !local_rx_ready
FAIL: Any lane_training_status is FAIL                                                      A
OK: All lane_training_status are OK
READY: remote_rts is true AND all lanes have

                                                                                                             RX_READYlane_training_status of TRAINED or OK with at least one lane                          tx_disable <= !local_rts
being TRAINED.                                                                                                                                                                                   lane_training_status <= TRAINED           lane_training_status <= TRAINED
                                                                                                                                                                                                                                                             !local_rts *                    local_rts *
                                                                                                                                                                                                                                  tx_disable *                  !tx_disable *
                                                                                                                                                                                                                                                        local_rx_readIN_PROGRESS: At least one lane has lane_training_status of               local_rx_ready                                                                                                                                                                                                                      y


                                                                                                                                                                                                                                                                     (!local_rts *IN_PROGRESS and no lanes have lane_training_status of FAIL.                                                                                                                                                                                                                                                   !tx_disable) +
                                                                                                                                                                                                                                     !local_rx_ready

                                                                                                                    A





                                                                                                                      22

## Page 23

Update (2 / 3)



                                                                                                                                                                                                                    !adjacent_intf_rx_ready
Changes to Figure 178B-9 indicated in red.

Remove adjacent_remote_rts and adjacent_isl_ready
variables definitions and add adjacent_intf_rx_ready as
follows:

adjacent_intf_rx_ready

         Boolean variable that is derived from the
received SIGNAL_OK primitive on the service interface.
It is set to TRUE when SIGNAL_OK is either READY or
OK and FALSE otherwise.




                                                                                                                      23

## Page 24

Update ( 3 / 3 )

Add the following definition into 178B.3:

Adjacent interface:

         Interface whose service interface is connected (directly or indirectly) with
this interface.  There may be multiple sub-layers between the two ILT interfaces.
For example, in Figure 178B-1 the first AUI component above (left) of the
PHY_XS and the first AUI component below (right) of the PCS (for the Physical
Layer on the left) are adjacent interfaces of each other.





                                                                                                                      24

## Page 25

S
A   StartUp       Adapt        RTS         DATA
          T                                                                                       A                                                                                Host 1
                                                                A
     StartUp     Adapt     WAIT_ADJ      CS    DATA                     UB
                                                                                                                                                           I
                 Swap immediately since link A-B is                                                                              Wait for link E-F to finish and for D to swap                      already done when link C finishes.                                                                 B  PMA                                                                               over as well.

                                                                                                C                                                   S                                PMDC          StartUp          Adapt   C  RTS     DATA
                                                   M
                                                                E
                                                           D
                                                            S
D     StartUp      ST      Adapt  W_A  C     DATA                               D                                                        PMD

                           Swap immediately since link A-B and                                                     E                                                          PMA
                             C-D are already done and swapped           Wait for link E-F to finish and then swap.
                                         to mission clk when link E finishes.                                    A
                                                           U
                                                            SE                                                                                                                                                          I          StartUp        ST    Adapt   C     DATA
                                                                                                                 F  Host B


F              StartUp             Adapt       DATA


                                                                                                                         25

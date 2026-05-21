# Updated suggested remedy for i-368

## Page 1

Updated suggested remedy
           for i-368

             Jeff Slavick – Broadcom Inc.





                                                                                                                    1

## Page 2

Supporters

Luz Osorio – Nokia

Leon Bruckman – Nvidia

Xuebo Wang – Huawei

Adee Ran – Cisco

Jose Galan -- Maxlinear





                                                                                                                      2

## Page 3

Comment i-368


                                                                               PATH_READY

                                                                                                                                                                      start propagation_timer

                                                                                                                     propagation_timer_done

                                                                                WAIT_DATAPATH

                                                                                                                     tx_mode <= fill_pattern

                                                                                                                        adjacent_signal_ok = OK

                                                                                 PATH_UP
                                                                                                                        tx_mode <= data
                                                                                                                                                                 training <= false
                                                                                                                                             lane_training_status <= OK





                                                      tx_mode
                                                               Enumerated variable that controls the content of the transmitter output of the lane when tx-disable is
                                                                                      false.   It is set by the training control state diagram (Figure 178B-10) to one of the values:
                                                                                      training: transmit training frames (see 178B.7.3)
                                                                               local_pattern: transmit a pattern specified by the clause or annex that defines the interface
                                                                                           fill_pattern: transmit either training frames or local_pattern
                                                                            data: transmit data from the PMA or Inner FEC


                                                                                                                      3

## Page 4

Issue

SIGNAL_OK will remain as READY while in this new state. But we’re waiting for
the Inner FEC or PMA logic to align to the data so that we have “good” data from
those layers to transmit.  However, the those layers need a value of OK to begin
to process the data.





                                                                                                                      4

## Page 5

So a retimer/gearbox gets stuck
                                                                              PCS encoded data    fill_pattern

The AUI component is receiving and                                                            AUI
providing PCS encoded data to the
                                                                           READY                    READY
PMA, however even if its
align_status_demux is true, it still tells                PMA

                                                                           READY                    READYthe Inner FEC READY.

Same is true of the Inner FEC telling                         Inner FEC
the AUI component and PMA that we’re                  READY                    READY
still in the READY state even though
                                             PMD
all_synced is true.

                                                                                                                                           fill_pattern         PCS encoded data


                                                                                                                      5

## Page 6

Comment i-368 updated remedy

                                                                               PATH_READY

                                                                                                                                                                      start propagation_timer Set the training status to OK in
                                                                                                                     propagation_timer_done
WAIT_DATAPATH so that the Rx indicates it’s
                                                                                WAIT_DATAPATH
done and the next layer can begin to parse the                                   tx_mode <= fill
                                                                                                                                             lane_training_status <= OK
 data, but we hold the Tx mode change up until                                                                                                                        adjacent_signal_ok = OK
we know the data coming in is good to transmit.                       PATH_UP
                                                                                                                        tx_mode <= data
                                                                                                                                                                 training <= false
                                                                                                                                             lane_training_status <= OK Also use fill instead of fill_pattern as we’re not
 defining a new pattern to use but rather options

                                                      tx_modeon what pattern to fill with.                                                               Enumerated variable that controls the content of the transmitter output of the lane when tx-disable is
                                                                                      false.   It is set by the training control state diagram (Figure 178B-10) to one of the values:
                                                                                      training: transmit training frames (see 178B.7.3)
                                                                               local_pattern: transmit a pattern specified by the clause or annex that defines the interface
                                                                                                                                             fill: transmit either training frames or local_pattern
                                                                            data: transmit data from the PMA or Inner FEC


                                                                                                                      6

## Page 7

Thank you.





                                                                            7

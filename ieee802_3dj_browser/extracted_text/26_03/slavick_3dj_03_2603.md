# Figure 178B-9 optimization

## Page 1

Figure 178B-9 optimization

              Jeff Slavick - Broadcom





                                                                                                                   1

## Page 2

Figure 178B-9 could use a little optimization in structure

The two highlighted conditions are the same.

After SWITCH_CLOCK the condition will still be
true, it won’t be modified by the clock swap.





                                                                                                                      2

## Page 3

reset +
                                                                                                                              mr_restart +Updated diagram                                                                                !adjacent_intf_rx_ready

                                                                      START
Shift the check on whether                                                                   local_rts <= false
                                                                                           USE_TX_CLOCK(local)
uses_recovered_clock to be after the
                                                                                                                                 isl_ready +
                                                                                                                           !mr_training_enableisl_ready + !mr_training_enable
then we reduce the number of states                        CLOCK_MODE
and simplify the diagram and make its                                                                                  uses_recovered_clock
                                                                                                                      !uses_recovered_clock
flow more intuitive.
                                                 SWITCH_CLOCK

                                                               USE_TX_CLOCK(recovered)
                                                                                            start forward_rts_timer


                                                                                 forward_rts_timer_done
                                                               FORWARD_RTS

                                                                                                                           local_rts <= true

                                                                                                                      3

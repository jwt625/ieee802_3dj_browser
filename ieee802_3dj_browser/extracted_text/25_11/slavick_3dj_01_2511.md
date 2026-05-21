# Support for comment 351

## Page 1

Support for comment 351

             Jeff Slavick - Broadcom





                                                                                                                1

## Page 2

reset +
                                               mr_restart +
                                               !adjacent_intf_rx_ready

                        START

                                    local_rts <= false
                           USE_TX_CLOCK(local)

                                                isl_ready +
                                              !mr_training_enable

                    CLOCK_MODE


          uses_recovered_clock
                                            !uses_recovered_clock

   SWITCH_CLOCK

USE_TX_CLOCK(recovered)
start forward_rts_timer



      forward_rts_timer_done
                   FORWARD_RTS

                                    local_rts <= true


                                                                                                         2  Figure 178B-9 – RTS update state diagram

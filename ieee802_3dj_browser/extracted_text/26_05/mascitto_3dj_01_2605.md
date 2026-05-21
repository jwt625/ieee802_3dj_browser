# Proposed Figure 178B-9 Optimization

## Page 1

Proposed Figure 178B-9
     Optimization
       Addresses comment #206 against D3.0

             Marco Mascitto, Nokia





                                    IEEE P802.3dj May 2026 Session                                                 1

## Page 2

Description

• Further to slavick_3dj_03_2603, presented at the IEEE 802
 February 2026 Plenary, an additional optimization is proposed
 here.
• “Empty” states (other than IDLE, WAIT, FAIL, END, etc.,) may
 cause the reader to wonder if there are variables set or functions
 called within the state that are not explicitly shown.
• The CLOCK_MODE state does not update variables, nor call
 functions, so it can be removed.





                                                        IEEE P802.3dj May 2026 Session                                                 2

## Page 3

reset +
                                                                                                mr_restart +
                                                                                                   !adjacent_intf_rx_readyProposed update to
                                                           STARTFigure 178B-9
                                                                       Local_rts <= false
                                                             USE_TX_CLOCK(local)

                                                    (isl_ready + !mr_training_enable) *
                                                        uses_recovered_clock

                                       SWITCH_CLOCK
                                                                                                                (isl_ready + !mr_training_enable) *
                                                USE_TX_CLOCK(recovered)          !uses_recovered_clock
                                                              start forward_rts_timer


                                                      Forward_rts_timer_done


                                               FORWARD_RTS

                                                                         local_rts <= true


                                                        IEEE P802.3dj May 2026 Session                                                 3

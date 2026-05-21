# Local Patten in ILT

## Page 1

Local Pattern in ILT (in
support comment #463)

           Jeff Slavick (Broadcom)





                                                                                                            1

## Page 2

2

## Page 3

The passing of the state of “isl_ready & remote_rts” is lost

With the update to using a formal service interface of the state of the adjacent interface
using signal_ok we’ve lost the details of the state of the partner interface. Which
affects the setting of local_rts to true.

In the original implementation (D1.1) adjacent_remote_rts and adjacent_isl_ready were
copies of remote_rts and isl_ready from the partner interface. So when the “Continue
Training” bit went low and the local interface was done adapting it’d swap over to
forwarded clock mode.  Which requires 3 states of information (we only have 2):

       IN_PROGRESS: Adapting the link on local clock

       TRAINED: Done Adapting the link, can swap to mission clock

       READY: Done Adapting link, on mission clock



                                                                                                                      3

## Page 4

Issue with RTS FSM

We can’t identify when to swap to mission clock and has caused some dead-locks
in the path-startup process.

RTS FSM controls of the local_rts variable which prevents the transition from the
QUIET state to SEND_LOCAL in Figure 178B-10





                                                                                                                      4

## Page 5

Figure 178B-9 – RTS update state diagram

                                                                                                        5

## Page 6

ILT started on all ISLs with mr_training_enable = false





                                        local_rts = true                                                                                                                                                                                                                                                                                    local_rts = FALSE
                                  uses_recovered_clock = false                                                                                  local_rts = FALSE                                                                                                                                               adjacent_isl_ready = false
                                                                                                                                          adjacent_isl_ready = false                                                                                                                                 adjaceent_remote_rts = false
                                                                                                                                    adjaceent_remote_rts = false

          1          2               3          4               5          6
                                                                                                        local_rx_rdy = false                                                                                             local_rx_rdy = false                                                                                             local_rx_rdy = false
                                                                           SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG
               Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)



                                                                                                                          local_rx_rdy = false                                                                                            local_rx_rdy = false
     local_rx_rdy = false                                                                       SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG
    SIG_OK = IN_PROG    Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)




                                                                                          local_rts = FALSE
                                                                                 adjacent_isl_ready = false                                                                                             local_rts = FALSE                                                                                                      local_rts = true
                                                                              adjaceent_remote_rts = false                                                                                 adjacent_isl_ready = false                                                                              uses_recovered_clock = false
                                                                                                                                                                                     adjaceent_remote_rts = false
                                                                                                                                                                                                                                           Data being sent
                                       No data


Interface 1 turns on Tx with local pattern.
Interface 6 turns on Tx with local pattern.
uses_recovered_clock = true for ALL interfaces except 1 & 6



                                                                                                                      6

## Page 7

ILT started on all ISLs with mr_training_enable = false





                                        local_rts = true                                                                                                                                                                                                                                                                                    local_rts = FALSE
                                  uses_recovered_clock = false                                                                                  local_rts = FALSE                                                                                                                                               adjacent_isl_ready = false
                                                                                                                                          adjacent_isl_ready = true                                                                                                                                   adjacent_remote_rts = false
                                                                                                                                     adjacent_remote_rts = false

          1          2               3          4               5          6
                                                                                                        local_rx_rdy = true                                                                                              local_rx_rdy = false                                                                                             local_rx_rdy = false
                                                                           SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG
               Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)



                                                                                                                          local_rx_rdy = false                                                                                            local_rx_rdy = false
     local_rx_rdy = false                                                                       SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG
    SIG_OK = IN_PROG    Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)




                                                                                          local_rts = FALSE
                                                                                 adjacent_isl_ready = false                                                                                             local_rts = FALSE                                                                                                      local_rts = true
                                                                              adjacent_remote_rts = false                                                                                  adjacent_isl_ready = false                                                                              uses_recovered_clock = false
                                                                                                                                                                                       adjacent_remote_rts = false


Interface 2 Rx is now happy
Interface 3 adjacent_isl_ready is now true
Interface 3 adjacent_remote_rts is false since SIG_OK != OK
Interface 2 SIG_OK towards Interface 3 is still IN_PROG (local_rts is false)
Interface 3 Tx still disabled.                                                                                                                      7

## Page 8

What about in Training mode

 Similar issue exists for training frame mode





                                                                                                                      8

## Page 9

ILT: ALL interfaces with mr_training_enable = true





                                        local_rts = false                                                                                                                                                                                                                                                                                   local_rts = FALSE
                                  uses_recovered_clock = false                                                                                  local_rts = FALSE                                                                                                                                               adjacent_isl_ready = false
                                                                                                                                          adjacent_isl_ready = false                                                                                                                                  adjacent_remote_rts = false
                                                                                                                                     adjacent_remote_rts = false

          1          2           local_rx_rdy = false       3          4            local_rx_rdy = false       5          6
                                                                                              remote_rx_rdy = false                                                                                  remote_rx_rdy = false                                                                                           local_rx_rdy = false
                                                                           SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG                                                                                   remote_rx_rdy = false
               Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)     SIG_OK = IN_PROG


                                                                                                                          local_rx_rdy = false                                                                                            local_rx_rdy = false
                                                                                                               remote_rx_rdy = false                                                                                 remote_rx_rdy = false
     local_rx_rdy = false                                                                       SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG
     remote_rx_rdy = false    Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)
    SIG_OK = IN_PROG




                                                                                          local_rts = FALSE
                                                                                 adjacent_isl_ready = false                                                                                             local_rts = FALSE                                                                                                      local_rts = false
                                                                              adjacent_remote_rts = false                                                                                  adjacent_isl_ready = false                                                                              uses_recovered_clock = false
                                                                                                                                                                      Training Frames          adjacent_remote_rts = false


All begin to send frames upon reset removal





                                                                                                                      9

## Page 10

ILT: ALL interfaces with mr_training_enable = true





                                        local_rts = false                                                                                                                                                                                                                                                                                   local_rts = FALSE
                                  uses_recovered_clock = false                                                                                  local_rts = FALSE                                                                                                                                               adjacent_isl_ready = false
                                                                                                                                          adjacent_isl_ready = false                                                                                                                                  adjacent_remote_rts = false
                                                                                                                                     adjacent_remote_rts = false

          1          2           local_rx_rdy = true        3          4            local_rx_rdy = false       5          6
                                                                                              remote_rx_rdy = false                                                                                  remote_rx_rdy = false                                                                                           local_rx_rdy = false
                                                                           SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG                                                                                   remote_rx_rdy = false
               Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)     SIG_OK = IN_PROG


                                                                                                                          local_rx_rdy = false                                                                                            local_rx_rdy = false
                                                                                                               remote_rx_rdy = false                                                                                 remote_rx_rdy = false
     local_rx_rdy = false                                                                       SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG
     remote_rx_rdy = true    Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)
    SIG_OK = IN_PROG




                                                                                          local_rts = FALSE
                                                                                 adjacent_isl_ready = false                                                                                             local_rts = FALSE                                                                                                      local_rts = false
                                                                              adjacent_remote_rts = false                                                                                  adjacent_isl_ready = false                                                                              uses_recovered_clock = false
                                                                                                                                                                      Training Frames          adjacent_remote_rts = false


Rx2 finishes up
         local_rx_rdy = true for Intf2
    remote_rx_rdy = true for Intf1
         adjacent_isl_ready = false for Intf3 since Intf2 remote_rx_rdy is false

                                                                                                                      10

## Page 11

ILT: ALL interfaces with mr_training_enable = true





                                        local_rts = true                                                                                                                                                                                                                                                                                    local_rts = FALSE
                                  uses_recovered_clock = false                                                                                  local_rts = FALSE                                                                                                                                               adjacent_isl_ready = false
                                                                                                                                          adjacent_isl_ready = true                                                                                                                                   adjacent_remote_rts = false
                                                                                                                                     adjacent_remote_rts = false

          1          2           local_rx_rdy = true        3          4            local_rx_rdy = false       5          6
                                                                                              remote_rx_rdy = true                                                                                   remote_rx_rdy = false                                                                                           local_rx_rdy = false
                                                                           SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG                                                                                   remote_rx_rdy = false
               Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)                     Tx (LP)            Rx (LP)     SIG_OK = IN_PROG


                                                                                                                          local_rx_rdy = false                                                                                            local_rx_rdy = false
                                                                                                               remote_rx_rdy = false                                                                                 remote_rx_rdy = false
     local_rx_rdy = true                                                                       SIG_OK = IN_PROG                                                                  SIG_OK = IN_PROG
     remote_rx_rdy = true    Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)                   Rx (LP)             Tx (LP)
    SIG_OK = READY




                                                                                          local_rts = FALSE
                                                                                 adjacent_isl_ready = false                                                                                             local_rts = FALSE                                                                                                      local_rts = false
                                                                              adjacent_remote_rts = false                                                                                  adjacent_isl_ready = false                                                                              uses_recovered_clock = false
                                                                                                                                                                      Training Frames          adjacent_remote_rts = false


Rx1 finishes up
         local_rx_rdy = true for Intf1
    remote_rx_rdy = true for Intf1
          local_rts = true for Intf1
         adjacent_isl_ready = false for Intf3 since SIG_OK is still IN_PROG                                                                                                                      11

## Page 12

A band-aid fix to address local pattern issue.





                              (!mr_training_enable + isl_ready) *
                              adjacent_isl_ready *
                              (!mr_training_enable + adjacent_remote_rts)





                                                                                                                      12

## Page 13

Larger update; add TRAINED state





                                     Adjacent_isl_ready is signal_ok

                         isl_ready *                             = (TRAINED | READY | OK)
                        adjacent_isl_ready

                                        local_pattern_lost is a loose
                                       pattern/signal_detect





                                                                                                                      13

## Page 14

Conclusion

Band-aid will cover the local pattern issue.

Still an issue with training frame format bring-up getting stuck.

The Larger update attempts to align the local pattern mode of bring-up with
training frame mode. Along with providing method to distinguish between the
various states of the link state. Which would break the training frame bring up
issue.

Since the start-up process will get dead-locked we need to address it.





                                                                                                                      14

# rts_forward_timer duration concern

## Page 1

rts_forward_timer
duration concern

        Jeff Slavick – Broadcom
      Xuebo Wang – Huawei





                                                                                                1

## Page 2

The concern is with rts_forward_timer min duration

One side could go to FAIL while the other
goes to PATH_UP due to RTS asserting
before recovery_timer expires.





                                                               (10-90ms)





                                                                                                                                                                       (20-30ms)

                                                                                                                                     (100-200ms)



                                                                                                                      2

## Page 3

A scenario

Peer interfaces A and B are in ISL_READY
and TRAIN_REMOTE states in Fig. 178B-10
and WAIT_ADJACENT in Figure 178B-9.


             A B                                        B


                                       A





                                                                                                                      3

## Page 4

A scenario

Interface B transitions to ISL_READY.




            A B                                        B


                                       A B





                                                                                                                      4

## Page 5

A scenario

isl_ready goes true once both interfaces are in ISL_READY state.
Both interfaces transition to SWITCH_CLOCK state
where the transmit clock reference is updated to a
forwarded clock source
            A B

            A B                                       A B





                                                                                                                      5

## Page 6

A scenario

Both interfaces lose local_tf_lock with the
change in the peer transmit clock
reference




            A B                                       A B

                                             A B




                                                                                                                      6

## Page 7

A scenario

Interface A regains local_tf_lock

Interface B does not regain local_tf_lock





            A B                                       A

                                             A B




                                                                                                                      7

## Page 8

A scenario

forward_rts_timer expires for both
interfaces A and B after 10ms.

Both interfaces set local_rts <= TRUE




            A B                                       A

                                              B

                      A B
                                                                                                                      8

## Page 9

A scenario

local_rts and remote_rts are both TRUE.
Interface A moves to PATH_READY

Interface B is still in RECOVERY.




                                       A

                                              B
                                   A
                      A B
                                                                                                                      9

## Page 10

A scenario

Interface B moves to FAIL as its
recovery_timer expires without regaining
local_tf_lock





                                              B
                                   A
                      A B
                                              B                10

## Page 11

A scenario


Interface A moves to PATH_UP after
propagation_timer expires.

The peer interfaces did not end up in the same place!
(both should be in FAIL or PATH_UP)





                                   A
                      A B                                   A                                              B                11

## Page 12

Solution

Change the minimum duration for forward_rts_timer to be 40ms
           Which is larger than the maximum duration of the recovery_timer.
                     If one sides enters FAIL, other follows due to squelch.





                                                               (40-90ms)





                                                                                                                                                                       (20-30ms)

                                                                                                                                     (100-200ms)



                                                                                                                      12

## Page 13

Thank you





                                                                           13

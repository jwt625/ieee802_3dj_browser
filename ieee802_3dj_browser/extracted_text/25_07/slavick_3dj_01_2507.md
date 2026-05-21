# Supporting Materials for 802.3dj D2.0 comment #460

## Page 1

Supporting materials for
802.3dj D2.0 comment #460

                Jeff Slavick - Broadcom





                                                                                                                     1

## Page 2

Time limit requirement exists from AN data -> full rate data





NOTE: this is from 802.3dj and is identical to 73.6.10 in 2022 IEEE Std 802.3, DJ has renumbered the clause.

                                                                                                                     2

## Page 3

Why is there a time limit

The time limit was added in 802.3bj when 25G NRZ data rates were added and
SerDes began to potentially need to change VCO configurations to swap between
AN mode and HCD rates.  Depending upon the design this could be quick or
very slow.  So a time limit was established to bound implementations and provide
interop expectations.





                                                                                                                     3

## Page 4

Flow of AN process


           AN driving MDI                       PHY driving MDI

               AN                       LinkTrain             MISSION





Break_link_timer                       Transmit Switch
                                                   HCD rate signalling begins
60-75ms                     AN -> HCD rate change
                                                             when LinkTrain FSM starts
(startup squelch)                  20ms limit
                                                                                       to send Training Frames
                                             (rate swap squelch)



           AN Messages transferred
              (BasePage & optional NPs)
                                                     NOTE: If LinkTraining is not used by the
                                                        PHY, then MISSION data begins
                                                                   immediately
                                                                                                                     4

## Page 5

Link Training startup for signalling rates of 10G -> 100G

   Figure 72-5 exert (10/25Gbps NRZ)                   Figure 136-7 exert (50/100Gbps PAM4)





                     Frames begin transmission upon reset
                       removal when mr_training_enable = 1

                                                                                                                     5

## Page 6

Link Training startup for signalling rates of 200G

            Figure 178B-8 exert (200Gbps PAM4)





                                                   Frames begin transmission after reset
                                                         removal when mr_training_enable = 1 and
                                                                quiet_timer expires (100-200ms)





                                                                                                                     6

## Page 7

Flow of AN process with 178B LinkTrain


           AN driving MDI                       PHY driving MDI

               AN                          LinkTrain          MISSION



                                                                                  Training Frames begin
                               Transmit Switch
                     AN -> HCD rate changeBreak_link_timer
                                Limited to 20ms60-75ms
                                    (rate swap squelch)(startup squelch)                                                  ILT Quiet timer 100-200ms.
                                                                       (ILT startup squelch)



           AN Messages transferred
              (BasePage & optional NPs)




                                                                                                                     7

## Page 8

Outside world view with 178B LinkTrain


           AN driving MDI                       PHY driving MDI

               AN                          LinkTrain          MISSION





Break_link_timer
60-75ms
(startup squelch)
                                                   Transmit Switch
                                    AN -> HCD rate change
                                             Takes 100+ms
           AN Messages transferred
              (BasePage & optional NPs)




                                                                                                                     8

## Page 9

How to address this

Options

 1) Change the CL73 Transmit switch function check time to be much larger for
   PHYs that contain a 200Gbps or greater links.


 2) Change 178B quiet_timer duration when using AN.





                                                                                                                     9

## Page 10

Option 1

Change 73.4.3 to read as follows:

When a PHY is connected to the MDI through the Transmit Switch function, the signals at the MDI
shall conform to all of the PHY specifications within 20 ms unless the PHY is using the Clause 178B
Inter-sublayer link training, then it shall conform within 250ms.





                                                                                                                      10

## Page 11

Option 2

Update the duration of the 178B quiet_timer so that during AN startups ILT doesn’t do
an extremely long squelch at startup.

Add this variable to 178B.43.3.1:

an_in_use
     Boolean variable that is set to TRUE if the PHY is using Clause 73 Auto-Negotiation, otherwise it is
FALSE.

In 178B.14.3.3 change the definition of the quiet timer to be:

quiet_timer
     This timer is started when the training control state diagram on a lane enters the QUIET state (see
Figure 178B–8). The terminal count of this timer is between 100 ms and 200 ms except when an_in_use is
TRUE, then the terminal count is between 1ms and 10ms.



                                                                                                                      11

## Page 12

Recommendation

Option 2 is the better approach in my opinion.

The quiet_timer at the start of ILT is there to facilitate non-AN link startup methods.
AN already includes a long squelch during its startup process to communicate a
(re)start of the startup process and transition from the AN data to HCD data is aligned
by the AN FSM. So a long delay to transition from AN data to LinkTrain data is not
necessary and just artificially slows down the link-up process.

Option 1 requires knowledge of the components in the PHYs to determine which
duration to use. Since you don’t know the link partners composition all PHYs using
200Gbps Ethernet or faster would need to start using the new value. So this change
could affect deployed devices.




                                                                                                                      12

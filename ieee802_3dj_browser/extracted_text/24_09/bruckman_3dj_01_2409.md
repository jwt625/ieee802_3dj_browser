# Propagation timer for ILSs with ILT disabled

## Page 1

Propagation timer for ILSs with ILT disabled
            In support of comment #64
                  Leon Bruckman, Nvidia

## Page 2

1

## Page 3

adjacent_isl_ready
                                      Squelch
      Host                        Retimer   Retimer                                          Retimer   Retimer               Host1                Training        A        A                                       B       B        Training
      A                            HIF         LIF                    Squelch      LIF       HIF               B




                                                                     adjacent_isl_ready



                                                                     adjacent_isl_ready                                                                             adjacent_isl_ready
                                      Squelch
      Host                        Retimer   Retimer                                          Retimer   Retimer               Host2             Training done     A        A                                       B       B        Training
      A                            HIF         LIF                    Squelch      LIF       HIF               B




                                                                    adjacent_isl_ready


                                                                adjacent_remote_rts                                                                         adjacent_remote_rts
                                                                   adjacent_isl_ready                                                                               adjacent_isl_ready

                                      RTS                       local_pattern
      Host                        Retimer   Retimer                                          Retimer   Retimer               Host               Training done     A        A                                       B       B        Training3      A                            HIF         LIF                    Squelch      LIF       HIF               B




                                                                   adjacent_isl_ready

                                                                                                                                            2

## Page 4

adjacent_remote_rts                                                                         adjacent_remote_rts
                                                                   adjacent_isl_ready                                                                               adjacent_isl_ready

                                      RTS                       local_pattern                                                                       RTS
     Host                        Retimer   Retimer                                          Retimer   Retimer               Host               Training done     A        A                                       B       B     Training done4      A                            HIF         LIF                    Squelch      LIF       HIF               B




                                                                   adjacent_isl_ready                                                                                adjacent_isl_ready





                                                                adjacent_remote_rts                                                                         adjacent_remote_rts
                                                                   adjacent_isl_ready                                                                               adjacent_isl_ready

                                       RTS                       local_pattern                                                                       RTS
      Host                        Retimer   Retimer                                           Retimer   Retimer               Host               Training done     A        A                                       B       B     Training done5      A                            HIF         LIF                    Squelch      LIF       HIF               B


                                                                                                                                                                                          RTS


                                                                    adjacent_isl_ready                                                                                adjacent_isl_ready
                                                                                                                                                             adjacent_remote_rts




                                                                                                                                            3

## Page 5

adjacent_remote_rts                                                                         adjacent_remote_rts
                                                                          adjacent_isl_ready                                                                               adjacent_isl_ready
D1.1
                                             RTS                       local_pattern                                                                       RTS
        Host                        Retimer   Retimer                                           Retimer   Retimer               Host                  Training done     A        A                                       B       B     Training done   6         A                            HIF         LIF                Passthrough      LIF       HIF               B


                                                                                                                                                                                                RTS

                                                                          adjacent_isl_ready        LT frames from                                                       adjacent_isl_ready
                                                                      adjacent_remote_rts       host B received                                                   adjacent_remote_rts



                                                                       adjacent_remote_rts                                                                         adjacent_remote_rts
                                                                          adjacent_isl_ready                                                                               adjacent_isl_ready                                                                                                                        LT frames from
                                                                                                                           host A received
                                             RTS                     Passthrough                                                                         RTS
        Host                        Retimer   Retimer                                           Retimer   Retimer               Host                  Training done     A        A                                       B       B     Training done   7         A                            HIF         LIF                Passthrough      LIF       HIF               B


                                                                                                                                                                                                RTS                                            RTS

                                                                          adjacent_isl_ready        LT frames from                                                       adjacent_isl_ready
                                                                      adjacent_remote_rts       host B received                                                   adjacent_remote_rts


                                                                            Propagartion_timer done                                                                       adjacent_remote_rts
                                                                          adjacent_isl_ready

                                           Passthrough
        Host                        Retimer   Retimer                                           Retimer   Retimer               Host                Mission data     A        A                                       B       B    Mission data   8         A                            HIF         LIF                Passthrough      LIF       HIF               B

                                                                                                                                                4

## Page 6

adjacent_remote_rts                                                                         adjacent_remote_rts
                                                                          adjacent_isl_ready                                                                               adjacent_isl_ready
Proposal
                                             RTS                       local_pattern                                                                       RTS
        Host                        Retimer   Retimer                                           Retimer   Retimer               Host                  Training done     A        A                                       B       B     Training done   6         A                            HIF         LIF                 local_pattern       LIF       HIF               B


                                                                                                                                                                                                RTS


                                                                          adjacent_isl_ready                                                                                adjacent_isl_ready
                                                                      adjacent_remote_rts                                                                          adjacent_remote_rts



                                                                       adjacent_remote_rts                                                                         adjacent_remote_rts
                                                                          adjacent_isl_ready                                                                               adjacent_isl_ready

                                             RTS                                                                                                                                              RTS                                                local_pattern
        Host                        Retimer   Retimer                                           Retimer   Retimer               Host                  Training done     A        A                                       B       B     Training done   7                                                             local_pattern         A                            HIF         LIF                                                     LIF       HIF               B


                                                                                                                                                                                                RTS                                            RTS

                                                                          adjacent_isl_ready                                                                                adjacent_isl_ready
                                                                      adjacent_remote_rts                                                                          adjacent_remote_rts


                                                                            Propagartion_timer done

                                           Passthrough
        Host                        Retimer   Retimer                                           Retimer   Retimer               Host                Mission data     A        A                                       B       B    Mission data   8         A                            HIF         LIF                Passthrough      LIF       HIF               B

                                                                                                                                                5

## Page 7

6

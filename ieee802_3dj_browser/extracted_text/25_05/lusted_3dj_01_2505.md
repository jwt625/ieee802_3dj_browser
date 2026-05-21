# AN and ILT Timers, and Timeout Topic

## Page 1

AN and ILT Timers, and
Timeout Topic Update
               Kent Lusted, Synopsys





                                    IEEE P802.3dj Task Force, May 2025                                                    1

## Page 2

Agenda

• Auto-Negotiation (AN) & PMD Control Function – 3ck/3df Era
• Inter-sublayer Link Training (ILT) – 3dj Era
• Use Cases without Retimers
• Use Cases with Retimers
• Summary





                                                              IEEE P802.3dj Task Force, May 2025                                                    2

## Page 3

Auto-negotiation and PMD Control Function

• AN is used only with electrical PMDs (“CR” and “KR”)
• AN has always been defined such that it restarts if PCS lock is not achieved
  after a specified time (link_fail_inhibit_timer)
• As training became more important (and adaptation more complicated),
  the time allocated to the PMD control function (max_wait_timer)
  increased, and link_fail_inhibit_timer increased with it
     • 10G/25G per lane: max_wait_timer=0.5 s (±1%), link_fail_inhibit_timer=0.5-0.51 s
     • 50G per lane: max_wait_timer=3 s (±2%), link_fail_inhibit_timer=3.1-3.2 s
     • 100G per lane: max_wait_timer=12 s (no range), link_fail_inhibit_timer=12.3-12.4 s





                                                              IEEE P802.3dj Task Force, May 2025                                                    3

## Page 4

AN arbitration state diagram

• Note that this diagram has no “reset”
  condition; once “AN GOOD CHECK” is
 entered (training starts), there is no way
  to restart AN until the
  link_fail_inhibit_timer expires
• If AN is enabled, the timer duration
  dictates the time to retry
• CRG adopted a 60 second duration for
 D1.4
    • This is likely going to require some change


                                                              IEEE P802.3dj Task Force, May 2025                                                    4

## Page 5

ILT Added in 3dj

• ILT added in 802.3dj to facilitate training and well-defined startup
 procedures for 200 Gb/s per lane AUIs
    • And quickly extended to IM-DD PMDs





                                                              IEEE P802.3dj Task Force, May 2025                                                    5

## Page 6

3dj Era Use Cases at High-level
                                               Copper



                                         AN73 (Maybe)
                                                       ILT

   Note: AN73 may be retimer-to-retimer, end-to-end, or a variation             Copper
                                     Retimer                                                                                           Retimer

                                        AN73 (Maybe)
                      ILT                                                ILT                                       ILT


   Note: Onboard retimers can be used in this case too
                                                         Fiber

                                         No AN
                                ILT                                     ILT                                       ILT
                                                                       IEEE P802.3dj Task Force, May 2025                                                    6
Note: This is simplified list of use cases. Many more exist

## Page 7

Case 1P – AN73 + LT (Plug)
                                          Copper


• Start with Link is unplugged
• Then cable is plugged in
• Flow:
    • AN73 starts
    • ILT runs
    • PCS locks



                                                                                                           ILT
                                                              IEEE P802.3dj Task Force, May 2025                                                    7

## Page 8

Case 1U – AN73 + LT (Unplug)
                                          Copper


• Start with Link is up
• Then cable is unplugged
• Flow:
    • PCS fails
    • Line is squelched
    • AN73 is restarted after some time



                                                                                                           ILT
                                                              IEEE P802.3dj Task Force, May 2025                                                    8

## Page 9

Case 2P – LT only (Plug)
                                          Copper


• Start with Link is unplugged
• Then cable is plugged in
• Flow:
    • ILT runs
    • PCS locks




                                                                                                           ILT
                                                              IEEE P802.3dj Task Force, May 2025                                                    9

## Page 10

Case 2U – LT only (Unplug)
                                          Copper


• Start with Link is up
• Then cable is unplugged
• Flow:
    • PCS fails
    • ILT restarts by mgmt
    • Line is squelched



                                                                                                           ILT
                                                              IEEE P802.3dj Task Force, May 2025                                                  10

## Page 11

Adding Retimers w/ ILT

• The no-retimer cases were “easy”
• What happens when retimers are added into the link?





                                                              IEEE P802.3dj Task Force, May 2025                                                  11

## Page 12

Case 3P-h – AN73 + LT (Plug)

                            Retimer                                                                                           Retimer
                                             Copper


• The retimer is a AN73 transparent, the “host-to-retimer segment”
  contains AN73 pages





                                                              IEEE P802.3dj Task Force, May 2025                                                  12

## Page 13

Case 3P-r – AN73 + LT (Plug)

                            Retimer                                                                                           Retimer
                                             Copper


• The retimer handles AN73, the “host-to-retimer segment” could be
  either squelched or in ILT





                                                              IEEE P802.3dj Task Force, May 2025                                                  13

## Page 14

Case 4P-r – LT only (Plug)

                            Retimer                                                                                           Retimer
                                             Copper


• Provided for completeness





                                                              IEEE P802.3dj Task Force, May 2025                                                  14

## Page 15

Case 4P-r – LT only (Plug)

                            Retimer                                                                                           Retimer
                                             Copper


• Provided for completeness





                                                              IEEE P802.3dj Task Force, May 2025                                                  15

## Page 16

Unplug events with Retimers

• The unplug scenarios would be the same





                                                              IEEE P802.3dj Task Force, May 2025                                                  16

## Page 17

Summary

• Provided pictorial reference diagrams to use during the discussion of
 AN timers, etc.
• Following cases were shown:
    • Case 1P – AN73 + LT (Plug)
    • Case 1U – AN73 + LT (Unplug)
    • Case 2P – LT only (Plug)
    • Case 2U – LT only (Unplug)
    • Case 3P-h – AN73 + LT (Plug)
    • Case 3P-r – AN73 + LT (Plug)
    • Case 4P-r – LT only (Plug)
    • Case 4P-r – LT only (Plug)



                                                              IEEE P802.3dj Task Force, May 2025                                                  17

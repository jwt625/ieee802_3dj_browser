# 802.3dj D1.2 Comment Resolution Logic Track

## Page 1

802.3dj D1.2
        Comment Resolution
              Logic Track

                Gary Nicholl (Cisco), Logic Track Lead Editor
                Eugene Opsasnick (Broadcom), Logic Editor
                   Tom Huber (Nokia), Logic Editor
                       Xiang He (Huawei), Logic Editor
               Matt Brown (Alphawave Semi), 802.3dj Chief Editor





September 2024                                                  IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the logic track comments





September 2024                                                  IEEE P802.3dj Task Force                                                                2

## Page 3

Time Sync


             Comments: 364, 365, 366, 367, 368, 369, 370





September 2024                                                  IEEE P802.3dj Task Force                                                                3

## Page 4

TimeSync
 Comments 364, 365





September 2024                                                  IEEE P802.3dj Task Force                                                                4

## Page 5

TimeSync
 Comments 366, 367





September 2024                                                  IEEE P802.3dj Task Force                                                                5

## Page 6

TimeSync
 Comments 368, 369, 370





September 2024                                                  IEEE P802.3dj Task Force                                                                6

## Page 7

TimeSync
 Subclause 177.10              Comment 364 - Suggest Remedy





  Suggested remedy:
   1.  Change to the subclause title - emphasis on optional
   2.  Move the last paragraph to the beginning and add one sentence with reference to Clause 90.
   3.   Next paragraph adds cross-references to 177.4.7 and 90.7




September 2024                                                  IEEE P802.3dj Task Force                                                                7

## Page 8

Comment # 364
   Suggested Changes to 177.10
                                                        Suggested changes:177.10 Path data delay for time synchronization
                                                   ●  Keep title the same
The InnerFEC sublayer optionally provides path data delay information for time synchronization (see       ○   Path data delay is only used for
Clause 90).
                                                                          time sync.
InnerFEC path data delays are available when the variables Inner_FEC_delay_ns_TX_ability,      ●  Add an introductory sentence
Inner_FEC_delay_subns_TX_ability, Inner_FEC_delay_ns_RX_ability, and                   ○  Emphasize time sync support is
Inner_FEC_delay_subns_RX_ability are asserted as defined in 45.2.1.175.                                 optional, and link to CL 90.
                                                   ●  Move last paragraph with ability bits up
The transmit and receive path data delay values are reported as if the DDMP (data delay measurement
                                                                              to beginning of subclause and add link topoint) occurs on the first symbol on FEC flow 0 after the 1024-bit pad insertion (see 177.4.7),
corresponding to the longest delay for transmit and the shortest delay for receive (see 90.7)              the the definition of ability bits.
                                                   ●  Clean up some wording and add
Four separate delays are reported in the following eight path data delay status variables:                 informative cross-refs (from suggested
 — Inner_FEC_delay_ns_TX_max and Inner_FEC_delay_subns_TX_max
                                                           remedy and new ones) — Inner_FEC_delay_ns_TX_min and Inner_FEC_delay_subns_TX_min
 — Inner_FEC_delay_ns_RX_max and Inner_FEC_delay_subns_RX_max
 — Inner_FEC_delay_ns_RX_min and Inner_FEC_delay_subns_RX_min





    September 2024                                                  IEEE P802.3dj Task Force                                                                8

## Page 9

Comment # 365
 Suggested Changes to 184.8



    184.8 Path data delay for time synchronization

    The InnerFEC sublayer optionally provides path data delay information for time synchronization (see
    Clause 90).


    InnerFEC path data delays are available when the variables Inner_FEC_delay_ns_TX_ability,
    Inner_FEC_delay_subns_TX_ability, Inner_FEC_delay_ns_RX_ability, and
    Inner_FEC_delay_subns_RX_ability are asserted as defined in 45.2.1.175.


    The transmit and receive path data delay values are reported as if the DDMP (data delay measurement
     point) occurs on dspfo[3,1894] (see 184.4.10), corresponding to the longest delay for transmit and the
     shortest delay for receive (see 90.7).


    Four separate delays are reported in the following eight path data delay status variables:
   — Inner_FEC_delay_ns_TX_max and Inner_FEC_delay_subns_TX_max
   — Inner_FEC_delay_ns_TX_min and Inner_FEC_delay_subns_TX_min
   — Inner_FEC_delay_ns_RX_max and Inner_FEC_delay_subns_RX_max
   — Inner_FEC_delay_ns_RX_min and Inner_FEC_delay_subns_RX_min





September 2024                                                  IEEE P802.3dj Task Force                                                                9

## Page 10

Comment # 366
 Suggested Changes to 186.6.1



    186.6.1 PCS path data delay for time synchronization

    The PCS sublayer optionally provides path data delay information for time synchronization (see Clause 90).


   PCS path data delays are available when the variables PCS_delay_ns_TX_ability, PCS_delay_subns_TX_ability,
    PCS_delay_ns_RX_ability, and PCS_delay_subns_RX_ability are asserted as defined in 45.2.3.67.


    The transmit and receive path data delay values are reported as if the data delay measurement point (DDMP) occurs
    on the start of the first non-fixed-stuff 257-bit GMP word of the tributary 0 multi-frame, where the start of the
   800GBASEER1 tributary frame is also the start of a FEC frame, taking into account the maximum (transmit) and
    minimum (receive) data delay through the GMP mechanism. This corresponds to the longest delay through the
     transmit PCS and shortest delay through the receive PCS (see 90.7).


    Four separate delays are reported in the following eight path data delay status variables:
   — PCS_delay_ns_TX_max and PCS_delay_subns_TX_max
   — PCS_delay_ns_TX_min and PCS_delay_subns_TX_min
   — PCS_delay_ns_RX_max and PCS_delay_subns_RX_max
   — PCS_delay_ns_RX_min and PCS_delay_subns_RX_min





September 2024                                                  IEEE P802.3dj Task Force                                                               10

## Page 11

Comment # 367
 Suggested Changes to 186.6.2



    186.6.2 PMA path data delay for time synchronization

    The PMA sublayer optionally provides path data delay information for time synchronization (see Clause 90).


   PMA path data delays are available when the variables PMA_delay_ns_TX_ability, PMA_delay_subns_TX_ability,
    PMA_delay_ns_RX_ability, and PMA_delay_subns_RX_ability are asserted as defined in 45.2.1.175.


    The transmit and receive path data delay values are reported as if the DDMP occurs on the first data symbol of the
   PMA frame S<0>, corresponding to the maximum delay for transmit and minimum delay for receive (See 90.7).


    Four separate delays are reported in the following eight path data delay status variables:
   — PMA_delay_ns_TX_max and PMA_delay_subns_TX_max
   — PMA_delay_ns_TX_min and PMA_delay_subns_TX_min
   — PMA_delay_ns_RX_max and PMA_delay_subns_RX_max
   — PMA_delay_ns_RX_min and PMA_delay_subns_RX_min





September 2024                                                  IEEE P802.3dj Task Force                                                                    11

## Page 12

Comment # 368
 Suggested Changes to 171.6b



   171.6b Path data delay for time synchronization

    The PHY XS sublayer optionally provides path data delay information for time synchronization (see Clause 90).


   PHY XS path data delays are available when the variables PHY_XS_delay_ns_TX_ability,
    PHY_XS_delay_subns_TX_ability, PHY_XS_delay_ns_RX_ability, and PHY_XS_delay_subns_RX_ability are
     asserted as defined in 45.2.4.28.


    The PHY XS transmit and receive path data delay values are reported as if the DDMP (data delay measurement point)
      is at the start of the set of interleaved RS-FEC codewords (see 90.7).


    Four separate delays are reported in the following eight path data delay status variables:
   — PHY_XS_delay_ns_TX_max and PHY_XS_delay_subns_TX_max
   — PHY_XS_delay_ns_TX_min and PHY_XS_delay_subns_TX_min
   — PHY_XS_delay_ns_RX_max and PHY_XS_delay_subns_RX_max
   — PHY_XS_delay_ns_RX_min and PHY_XS_delay_subns_RX_min





September 2024                                                  IEEE P802.3dj Task Force                                                               12

## Page 13

Comment # 368
 Suggested Changes to 171.6b (continued)




    The DTE XS sublayer optionally provides path data delay information for time synchronization (see Clause 90).


   DTE XS path data delays are available when the variables DTE_XS_delay_ns_TX_ability,
    DTE_XS_delay_subns_TX_ability, DTE_XS_delay_ns_RX_ability, and DTE_XS_delay_subns_RX_ability are
     asserted as defined in 45.2.5.28.


    The DTE XS transmit and receive path data delay values are reported as if the DDMP (data delay measurement point)
      is at the start of the set of interleaved RS-FEC codewords (see 90.7).


    Four separate delays are reported in the following eight path data delay status variables:
   — DTE_XS_delay_ns_TX_max and DTE_XS_delay_subns_TX_max
   — DTE_XS_delay_ns_TX_min and DTE_XS_delay_subns_TX_min
   — DTE_XS_delay_ns_RX_max and DTE_XS_delay_subns_RX_max
   — DTE_XS_delay_ns_RX_min and DTE_XS_delay_subns_RX_min





September 2024                                                  IEEE P802.3dj Task Force                                                               13

## Page 14

Comment # 369
 Suggested Changes to 175.6



    175.6 Path data delay for time synchronization

    The PCS sublayer optionally provides path data delay information for time synchronization (see Clause 90).


   PCS path data delays are available when the variables PCS_delay_ns_TX_ability, PCS_delay_subns_TX_ability,
    PCS_delay_ns_RX_ability, and PCS_delay_subns_RX_ability are asserted as defined in 45.2.3.67.


    The transmit and receive path data delay values are reported as if the DDMP (data delay measurement point) is at the
      start of the set of four interleaved RS-FEC codewords (see 90.7), and the PCS_timesync_mutlilane_ability
     variable is asserted.


    Four separate delays are reported in the following eight path data delay status variables:
   — PCS_delay_ns_TX_max and PCS_delay_subns_TX_max
   — PCS_delay_ns_TX_min and PCS_delay_subns_TX_min
   — PCS_delay_ns_RX_max and PCS_delay_subns_RX_max
   — PCS_delay_ns_RX_min and PCS_delay_subns_RX_min





September 2024                                                  IEEE P802.3dj Task Force                                                               14

## Page 15

Comment # 370
 Suggested Changes to 176.10



    176.10 Path data delay for time synchronization

    The SM-PMA sublayer optionally provides path data delay information for time synchronization (see Clause 90).


   SM-PMA path data delays are available when the variables PMA_delay_ns_TX_ability,
    PMA_delay_subns_TX_ability, PMA_delay_ns_RX_ability, and PMA_delay_subns_RX_ability are asserted as
     defined in 45.2.1.175.


    The transmit and receive path data delay values are reported as if the DDMP (data delay measurement point) occurs
    on an odd PCS lane (see 90.7).


    Four separate delays are reported in the following eight path data delay status variables:
   — PMA_delay_ns_TX_max and PMA_delay_subns_TX_max
   — PMA_delay_ns_TX_min and PMA_delay_subns_TX_min
   — PMA_delay_ns_RX_max and PMA_delay_subns_RX_max
   — PMA_delay_ns_RX_min and PMA_delay_subns_RX_min





September 2024                                                  IEEE P802.3dj Task Force                                                               15

## Page 16

PTP Accuracy


                    Comments: 12, 167, 382





September 2024                                                  IEEE P802.3dj Task Force                                                               16

## Page 17

Enhanced PTP accuracy AML field
 Comment 12





Editor’s view:

The example text in the suggested remedy is misunderstanding the intended behavior. The intent is that the
PCS maintains a counter that counts 66b blocks between AMs. The TAML signal (indicating where AMs were)
resets that counter. The AML overhead in each GMP frame contains the value of the counter corresponding to
the first non-stuff block in the payload area of the frame (indicating how far it is from the last AM/until the next
AM), as the highlighted text from 186.2.3.6.10 says:

… the TAML signal in the PCS service interface indicates that 800GBASE-R PCS alignment markers were
removed by an adjacent PHY 800G XS sublayer immediately before the MII transaction for which TAML is
asserted. The 800GBASE-ER1 PCS uses this indication to reset a counter of 66B blocks between consecutive
sets of 800GBASE-R PCS alignment markers, with the first 66B block after the 800GBASE-R PCS alignment
markers in flow 0 being block 1. The value of this counter corresponding to the first 66B block that is mapped
into the payload area of the 800GBASE-ER1 tributary multi-frame is encoded into the AML field.
  September 2024                                                  IEEE P802.3dj Task Force                                                               17

## Page 18

Enhanced PTP accuracy AML field
  Comment 12 - Proposal

Editor’s proposal:

Add a sentence with an example to the end of the text in 186.2.3.6.10, as shown in the highlighted text:

… the TAML signal in the PCS service interface indicates that 800GBASE-R PCS alignment markers were
removed by an adjacent PHY 800G XS sublayer immediately before the MII transaction for which TAML is
asserted. The 800GBASE-ER1 PCS uses this indication to reset a counter of 66B blocks between consecutive
sets of 800GBASE-R PCS alignment markers, with the first 66B block after the 800GBASE-R PCS alignment
markers in flow 0 being block 1. The value of this counter corresponding to the first 66B block that is mapped
into the payload area of the 800GBASE-ER1 tributary multi-frame is encoded into the AML field. For example,
if the first non-stuff block in the GMP frame happens to be the tenth block after AMs were removed, the AML
field would contain the value 10.





   September 2024                                                  IEEE P802.3dj Task Force                                                               18

## Page 19

Delay constraints


                       Comment: #165





September 2024                                                  IEEE P802.3dj Task Force                                                               19

## Page 20

Delay Constraints for Inner FEC


Inner FEC delay estimation:                                    ●  Adding them together:
 ●   Convolutional interleaver:

                                                       Rate     Est.     In pause_quanta,  Proposed value
                                                                 Delay   rounding up       (pause_quanta)

                                                         1.6TE    83.3         261              270


                                                800GE   110.4         173              190


                                                400GE   164.6         129              150

               ieee802.org/3/dj/public/23_07/he_3dj_01_2307.pdf
                                                200GE    273         107              130
 ●  SD decoder: 51.2ns as a conservative
      estimation.
 ●   Misc.: 5ns
      ○   120-b distribution, circular shift, 8:1 interleaving…




 September 2024                                                  IEEE P802.3dj Task Force                                                               20

## Page 21

Proposed changes to draft





              Remove the editor’s note


     Update TBDs in Table 177-5 as below:





                     Maximum     Maximum     Maximum
         Sublayer
                                     (bit time)     (pause_quanta)        (ns)

  200GBASE-R Inner FEC      66560           130             332.8


  400GBASE-R Inner FEC      76800           150            192


  800GBASE-R Inner FEC      97280           190             121.6


  1.6TBASE-R Inner FEC      138240           270             86.4



September 2024                                                  IEEE P802.3dj Task Force                                                               21

## Page 22

Inner FEC sync


                    Comments: #363, #389





September 2024                                                  IEEE P802.3dj Task Force                                                               22

## Page 23

Frame Sequence Checking: Optional or Mandatory?
 Comments #363


                                             The dotted box continuously checks for valid
                                                  frame sequence payloads at the correct location
                                                                after the initial fs_lock is set in state 3_GOOD.

                                       Why optional? Why not make it mandatory?





                                                                         Editors recommendation: ACCEPT IN PRINCIPLE.
                                                              Pending task force discussion.





September 2024                                                  IEEE P802.3dj Task Force                                                               23

## Page 24

CL 177 Inner FEC state diagram restart condition reset
 Comments #389



                                                        restart_inner_fec_sync is set
                                                            true in FS_LOCK_BAD state

                                                                                             It forces Fig. 177-9 to restart.
                                                 Note there are 8 of these, one
                                                      per inner fec flow.

                                                        restart_inner_fec_sync is reset
                                                                   in two (actually 9) places.

                                                 Suggested remedy is to remove
                                                        the reset (set to false) in
                                             INNER_FEC_SYNC_INIT.

                                                  Reset of fs_lock in
                                           INNER_FEC_SYNC_INIT
                                                     should cause Fig.177-10 go to
                                               FS_LOCK_INIT, but only after all
                                               8 flows again achieve sync and
                                                       all_synced is true. However, this
                                                       won’t happen immediately and
                                                              Fig. 177-9 gets stuck in
                                                                                                   Editors recommendation: ACCEPT IN PRINCIPLE.
                                           INNER_FEC_SYNC_INIT state.
                                                                                     Implement suggested remedy with editorial license

September 2024                                                  IEEE P802.3dj Task Force                                                               24

## Page 25

CL 177 Inner FEC state machine interaction
 Comments #389 - full fix.

                                                                                                                                               reset + !signal_ok +
                                                                                                                                           restart_inner_fec_sync


                                          Remove restart_inner_fec_sync                          all_synced
                                               and fs_lock from
                                           INNER_FEC_SYNC_INIT state

                                             Change entry to FS_LOCK_INIT
                                                    from (all_synced *!fs_lock) to:
                                                  Reset + !signal_ok +
                                    restart_inner_fec_sync <= true           restart_inner_fec_sync

                                                               In FS_LOCK_INIT, add:
                                                             “fs_lock <= false”

                                             Change transition out of
                                             FS_LOCK_INIT from UCT to:
                                                            “all_synced”.

                                            Add a new state out of
                                      CW_CHECK_3 to set:
                                                          restart_inner_fec_sync <= true
                                                               to restart both state diagrams.




September 2024                                                  IEEE P802.3dj Task Force                                                               25

## Page 26

800GBASE-ER1 PCS/PMA


                      Comments: #10, 17





September 2024                                                  IEEE P802.3dj Task Force                                                               26

## Page 27

Alignment Mechanism field
 Comment 10





 Editor’s proposal:
The PCS frame format is reusing a frame structure that is defined in Recommendation ITU-T G.709.1 and
reused in OIF 800ZR, both of which call the field “AM”, which G.709.1 defines as “Alignment Mechanism”
 to differentiate it from “Alignment Marker” as 802.3 uses. For consistency with the base documents, it is
 better to retain the field name as is. However, it would be beneficial to spell out the name of the field in
 the text:

 In 186.2.3.5: Change the title to “Alignment Mechanism and Pad”, change the text to “This clause
 specifies the Alignment Mechanism (AM) and Pad fields…”

 In 186.2.3.5.1: “The Alignment Mechanism (AM) field is used to provide…”

Note that in 186.2.3.6.10, where Ethernet AMs are mentioned, the existing text uses “800GBASE-R PCS
alignment markers” to refer to the actual Ethernet AMs to avoid ambiguity.

September 2024                                                  IEEE P802.3dj Task Force                                                               27

## Page 28

Handling overhead when the FEC frame CRC check fails
 Comment 17





  Editor’s view:
  The intended behavior is indeed not clear, and the existing text stating that all payload blocks in the
 GMP frame should be replaced with /E/ blocks is not correct. The GMP overhead has to be processed
  whether or not there are CRC32 errors, since that is what differentiates stuff blocks from payload
  blocks. The GMP encoding of the GMP overhead takes advantage of the fact that the number of data
  blocks changes in small increments to provide additional resilience against transmission errors. The
   intent of the CRC-32 in the OFEC frame is to enable error marking of the Ethernet data, not the entire
 GMP frame.

  Proposal: Revise 186.2.4.4 to state that the blocks that correspond to payload blocks in the GMP frame
  are replaced with /E/ blocks when the CRC32 is failed.




September 2024                                                  IEEE P802.3dj Task Force                                                               28

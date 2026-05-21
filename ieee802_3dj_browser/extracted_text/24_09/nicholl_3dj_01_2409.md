# Editorial Team Comment Resolution Background - Logic Topics

## Page 1

802.3dj D1.1
        Comment Resolution
               Logic Topics

                  Gary Nicholl (Cisco), Logic Track Lead Editor
                   Eugene Opsasnick (Broadcom), Logic Editor
                 Matt Brown (Alphawave Semi), 802.3dj Chief Editor





-    September 2024                                                 IEEE P802.3dj Task Force                                                               1

## Page 2

Introduction


    ●  This slide package was assembled by the 802.3dj editorial team to provide
       background and detailed resolutions to aid in comment resolution.
    ●  Specifically, these slides are for the logic track comments





-    September 2024                                                 IEEE P802.3dj Task Force                                                               2

## Page 3

<Time Sync>


   (Comments: 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279,
    281, 282, 283, 284, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294)





-    September 2024                                                 IEEE P802.3dj Task Force                                                               3

## Page 4

Time Sync - Introduction


    ●  The following slides capture proposed updates to many clauses throughout the draft
         to better reference the optional support for time synchronization protocols “Clause 90:
        Ethernet support for time synchronization protocols”

    ●  This presentation is in support of the following comments:

        268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 281, 282, 283, 284, 285,
        286, 287, 288, 289, 290, 291, 292, 293, 294





-    September 2024                                                 IEEE P802.3dj Task Force                                                               4

## Page 5

Time Sync - Overview of proposed changes


    The changes fall into the several categories:

     Within the Rate introductory clauses:

       1. Add a new sub-clause that explains TimeSync support
       2. Add Clause 90 to the PHY type and clause correlation tables

     Within PCS/PMA/InnerFEC clauses:

       3. Add instructions on how to calculate the path data delay and mention the related
          status variables
       4. Add the status variables to the MDIO mapping table

     Within the PMD clauses:

       5. Add Clause 90 to the Physical Layer clauses tables





-    September 2024                                                 IEEE P802.3dj Task Force                                                               5

## Page 6

Time Sync - Clause 116


       Change Table 116-3 to add a column for Clause 90 as follows (blue font indicates added text):





       Make similar changes to Table 116-3aa, Table 116-3a, Table 116-3b, Table 116-4, Table 116-4a, Table 116-5 and Table 116-5a.


-    September 2024                                                 IEEE P802.3dj Task Force                                                               6

## Page 7

Time Sync - Clause 116


          Insert new subclause 116.2.9 after 116.2.8 as follows (blue font indicates added text):


         116.2.9 Time Synchronization
      A 200 Gb/s or 400 Gb/s Physical Layer may optionally support time synchronization protocols that require knowledge of packet
        egress and ingress time. Ethernet support for time synchronization protocols is defined in Clause 90.

               If time synchronization is supported:
            - the 200Gb/s and 400Gb/s Reconciliation Sublayer (RS) provides a Time Synchronization Service Interface (TSSI) that connects to
       a TimeSync client (see 90.4).
            - the path data delay values of each PHY sublayer are reported as status variables and mapped to MDIO status registers (see
          90.6).

               .


         Note: In 802.3df D1.1, “116.2.9 Inter-sublayer link training (ILT)” should be “116.2.8 Inter-sublayer link training (ILT)”,
        according to the associated editing instruction.





-    September 2024                                                 IEEE P802.3dj Task Force                                                               7

## Page 8

Time Sync - Clause 169


       Change Table 169-2 to add a column for Clause 90 as follows (blue font indicates added text):





       Make similar changes to Table 169-3 and Table 169-3a.


-    September 2024                                                 IEEE P802.3dj Task Force                                                               8

## Page 9

Time Sync - Clause 169


          Insert new subclause 169.2.10 after 169.2.9 as follows (blue font indicates added text):


        169.2.10 Time Synchronization
      A 800 Gb/s Physical Layer may optionally support time synchronization protocols that require knowledge of packet egress and
         ingress time. Ethernet support for time synchronization protocols is defined in Clause 90.

               If time synchronization is supported:
            - the 800Gb/s Reconciliation Sublayer (RS) provides a Time Synchronization Service Interface (TSSI) that connects to a TimeSync
           client (see 90.4).
            - the path data delay values of each PHY sublayer are reported as status variables and mapped to MDIO status registers (see
          90.6).





-    September 2024                                                 IEEE P802.3dj Task Force                                                               9

## Page 10

Time Sync - Clause 174


       Change Table 174-2 to add a column for Clause 90 as follows (blue font indicates added text):





       Make similar changes to Table 174-3


-    September 2024                                                 IEEE P802.3dj Task Force                                                               10

## Page 11

Time Sync - Clause 174


          Insert new subclause 174.2.12 after 174.2.11, and renumber all the subsequent subclauses, as follows (blue font
         indicates added text):

         174.2.12 Time Synchronization
       A 1.6 Tb/s Physical Layer may optionally support time synchronization protocols that require knowledge of packet egress and
          ingress time. Ethernet support for time synchronization protocols is defined in Clause 90.

                If time synchronization is supported:
             - the 1.6 Tb/s Reconciliation Sublayer (RS) provides a Time Synchronization Service Interface (TSSI) that connects to a TimeSync
           client (see 90.4).
             - the path data delay values of each PHY sublayer are reported as status variables and mapped to MDIO status registers (see
          90.6).

         174.2.1213 FEC Degrade
        The FEC degrade feature provides the ability to detect and indicate a degrade condition at the RS-FEC decoder using FEC degrade
          detection, and to propagate the FEC degrade indication using FEC degrade signaling. The propagation of FEC degrade indications
         across PCS and XS is described in 116.6.

       FEC degrade detection and signaling specifications for the 1.6TXS and 1.6TBASE-R PCS are summarized
            in 171.6 and 175.3, respectively.





-    September 2024                                                 IEEE P802.3dj Task Force                                                               11

## Page 12

Time Sync - Clause 175


          Insert new subclause 175.6 after 175.5, and renumber all the subsequent subclauses, as follows (blue font indicates
       added text):

        175.6 Path data delay for time synchronization
      When the 1.6TBASE-R PCS is part of a Physical Layer that supports Time Synchronization, transmit and receive path data delays
        (see 90.7) are reported as if the DDMP (data delay measurement point) is at the start of the set of four interleaved FEC codewords.

        Four separate data delay values are reported, each with nanosecond and (if supported) sub-nanosecond portions, in the following
         eight status variables:
            - PCS_delay_ns_TX_max, PCS_delay_subns_TX_max
            - PCS_delay_ns_TX_min, PCS_delay_subns_TX_min
            - PCS_delay_ns_RX_max, PCS_delay_subns_RX_max
            - PCS_delay_ns_RX_min, PCS_delay_subns_RX_min





-    September 2024                                                 IEEE P802.3dj Task Force                                                               12

## Page 13

Time Sync - Clause 175


       Change Table 175-4 as follows (most unchanged rows not shown and blue font indicates added
           text):





-    September 2024                                                 IEEE P802.3dj Task Force                                                               13

## Page 14

Time Sync - Clause 176


          Insert new subclause 176.10 after 176.9, and renumber all the subsequent subclauses, as follows (blue font
         indicates added text):

        176.10 Path data delay for time synchronization
      When the SM-PMA is part of a Physical Layer that supports Time Synchronization (see Clause 90), transmit and receive path data
         delays (see 90.7) are reported as if the DDMP (data delay measurement point) occurs on an odd PCS lane.

        Four separate data delay values are reported, each with nanosecond and (if supported) sub-nanosecond portions, in the following
         eight status variables:
            - PMA_delay_ns_TX_max, PMA_delay_subns_TX_max
            - PMA_delay_ns_TX_min, PMA_delay_subns_TX_min
            - PMA_delay_ns_RX_max, PMA_delay_subns_RX_max
            - PMA_delay_ns_RX_min, PMA_delay_subns_RX_min

        176.1011 Management variables
      PMA control and status variables intended to be accessible via a management system are listed in Table 176–6 and Table 176–7.





-    September 2024                                                 IEEE P802.3dj Task Force                                                               14

## Page 15

Time Sync - Clause 176


       Change Table 176-7 as follows (most unchanged rows not shown and blue font indicates added
           text):





-    September 2024                                                 IEEE P802.3dj Task Force                                                               15

## Page 16

Time Sync - Clause 177


          Insert new subclause 177.10 after 177.9, and renumber all the subsequent subclauses, as follows (blue font
         indicates added text):

        177.10 Path data delay for time synchronization
      When the InnerFEC is part of a Physical Layer that supports Time Synchronization transmit and receive path data delays (see 90.7)
        are reported as if the DDMP (data delay measurement point) occurs on the first symbol on FEC flow 0 after the 1024-bit pad
          insertion. This symbol corresponds to the largest delay for transmit and the shortest delay for receive.

        Four separate data delay values are reported, each with nanosecond and (if supported) sub-nanosecond portions, in the following
         eight status variables:
            - Inner_FEC_delay_ns_TX_max, Inner_FEC_delay_subns_TX_max
            - Inner_FEC_delay_ns_TX_min, Inner_FEC_delay_subns_TX_min
            - Inner_FEC_delay_ns_RX_max, Inner_FEC_delay_subns_RX_max
            - Inner_FEC_delay_ns_RX_min, Inner_FEC_delay_subns_RX_min

        177.1011 Management variables
      PMA control and status variables intended to be accessible via a management system are listed in Table 176–6 and Table 176–7.





-    September 2024                                                 IEEE P802.3dj Task Force                                                               16

## Page 17

Time Sync - Clause 177


       Change Table 177-5 as follows (most unchanged rows not shown and blue font indicates added
           text):





-    September 2024                                                 IEEE P802.3dj Task Force                                                               17

## Page 18

Time Sync - Clause 184


          Insert new subclause 184.8 after 184.7, and renumber all the subsequent subclauses, as follows (blue font indicates
       added text):

        184.8 Path data delay for time synchronization
      When the InnerFEC is part of a Physical Layer that supports Time Synchronization transmit and receive path data delays (see 90.7)
        are reported as if the DDMP (data delay measurement point) occurs on <TBD>, corresponding to the largest delay for transmit and
         the shortest delay for receive.

        Four separate data delay values are reported, each with nanosecond and (if supported) sub-nanosecond portions, in the following
         eight status variables:
            - Inner_FEC_delay_ns_TX_max, Inner_FEC_delay_subns_TX_max
            - Inner_FEC_delay_ns_TX_min, Inner_FEC_delay_subns_TX_min
            - Inner_FEC_delay_ns_RX_max, Inner_FEC_delay_subns_RX_max
            - Inner_FEC_delay_ns_RX_min, Inner_FEC_delay_subns_RX_min

        184.89 Management variables
      PMA control and status variables intended to be accessible via a management system are listed in Table 176–6 and Table 176–7.





-    September 2024                                                 IEEE P802.3dj Task Force                                                               18

## Page 19

Time Sync - Clause 184


       Change Table 184-7 as follows (most unchanged rows not shown and blue font indicates added
           text):





-    September 2024                                                 IEEE P802.3dj Task Force                                                               19

## Page 20

Time Sync - Clause 186


          Insert new subclause 186.6 after 186.5, and renumber all the subsequent subclauses, as follows (blue font indicates
       added text):

        186.6 Path data delay for time synchronization

         186.6.1 PCS path data delay for time synchronization
      When the PCS is part of a Physical Layer that supports Time Synchronization transmit and receive path data delays (see 90.7) are
         reported as if the DDMP (data delay measurement point) occurs on:

            - the start of the first non-fixed-stuff 257-bit GMP word of the tributary 0 multiframe (word 1 is always fixed stuff, so this is word 2)
            - where the start of the PCS frame is also the start of an FEC frame (the start of the PCS frame and the start of the FEC frame are
        guaranteed to coincide every 128 FEC frames = 29 PCS frames)
            - taking into account the maximum (transmit) and minimum (receive) data delay through the stuff-words mechanism

         This corresponds to the absolute longest delay on transmit, and the absolute shortest delay on receive.

        Four separate data delay values are reported, each with nanosecond and (if supported) sub-nanosecond portions, in the following
         eight status variables:
            - PCS_delay_ns_TX_max, PCS_delay_subns_TX_max
            - PCS_delay_ns_TX_min, PCS_delay_subns_TX_min
            - PCS_delay_ns_RX_max, PCS_delay_subns_RX_max
            - PCS_delay_ns_RX_min, PCS_delay_subns_RX_min





-    September 2024                                                 IEEE P802.3dj Task Force                                                               20

## Page 21

Time Sync - Clause 186





         186.6.2 PMA path data delay for time synchronization
      When the PCS is part of a Physical Layer that supports Time Synchronization transmit and receive path data delays (see 90.7) are
         reported as if the DDMP (data delay measurement point) occurs on <TBD>, corresponding to the maximum delay for transmit, and
       minimum delay for receive.

        Four separate data delay values are reported, each with nanosecond and (if supported) sub-nanosecond portions, in the following
         eight status variables:
            - PMA_delay_ns_TX_max, PMA_delay_subns_TX_max
            - PMA_delay_ns_TX_min, PMA_delay_subns_TX_min
            - PMA_delay_ns_RX_max, PMA_delay_subns_RX_max
            - PMA_delay_ns_RX_min, PMA_delay_subns_RX_min





-    September 2024                                                 IEEE P802.3dj Task Force                                                               21

## Page 22

Time Sync - Clause 186


       Change Table 186-9 as follows (unchanged rows not shown and blue font indicates added text):





-    September 2024                                                 IEEE P802.3dj Task Force                                                               22

## Page 23

Time Sync - Clause 186


          Insert Table 186-10 after Table 186-9 as follows (contents to be filled in later):





           Insert Table 186-11 after Table 186-10 as follows (blue font indicates added text):





-    September 2024                                                 IEEE P802.3dj Task Force                                                               23

## Page 24

Time Sync - Clause 178, 179, 180, 181, 182, 183, 185, 187


       Change Table 178-1 to add a row for Clause 90 as follows (most unused rows not shown, blue
          font indicates added text):





       Make similar changes to:
             - Table 178-2, Table 178-3, Table 178-4
             - Table 179-1, Table 179-2, Table 179-3, Table 179-4
             - Table 180-1, Table 180-2, Table 180-3, Table 180-4
             - Table 181-1
             - Table 182-1, Table 182-2, Table 182-3, Table 182-4
             - Table 183-1
             - Table 185-1
             - Table 187-1

-    September 2024                                                 IEEE P802.3dj Task Force                                                               24

## Page 25

<major topic #2>





-    September 2024                                                 IEEE P802.3dj Task Force                                                               25

## Page 26

<topic>
   Comments <comment # list<





-    September 2024                                                 IEEE P802.3dj Task Force                                                               26

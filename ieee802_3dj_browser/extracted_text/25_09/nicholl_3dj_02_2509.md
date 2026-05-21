# Considerations related to ppm and interop

## Page 1

Considerations related to ppm and interop
 (Comments #188, #432 against D2.1)



                        Gary Nicholl - Cisco
                  Eugene Opsasnick - Broadcom
                  David Ofelt - Juniper Networks / HPE
                           Kapil Shrikhande - Marvell

                IEEE 802.3dj, Minnesota, September 2025

                                                                                                                1

## Page 2

Overview


        •   Comments #122 and #432 against 802.3dj D2.1 highlight a potential multi-generational interop issue
         between a legacy AUI/PMD (running at 25Gb/s, 50Gb/s or to a lesser extent100Gb/s) and a new
        AUI/PMD (running at 200Gb/s), due to ppm tolerance mismatch.
        •    This contribution reviews the issue and proposes some updates to the draft.
        •   Notes:
                •  The issue is limited to 200GbE and 400GbE solutions (as these can contain a mix of interfaces
               operating at 100ppm and 50ppm).
                •   There is no issue for 800GbE and 1.6TbE solutions (as all interfaces are required to be 50ppm).
                •     It is important to point out that the spec is not broken, but for 200GbE and 400GbE there is a
                subtle interoperability issue of a sort that we have never introduced previously and highlighting
                   this with an informative note seems appropriate.





                                                                                                                                             2




-

## Page 3

Comments #188 and #432





                                                                                                                                             3




-

## Page 4

Problem Statement (from comment #188)


          •      In 802.3dj we changed the ppm tolerance of the 200Gb/s serdes to be 50ppm in all cases
          •     This causes interoperability issues in two scenarios:
                    •    Plugging a legacy PMD (based on 25Gb/s, 50Gb/s or 100Gb/s lanes operating at 100ppm) into a new host with a 200Gb/s
                    receiver (that can only tolerate 50ppm), e.g. a 400GBASE-DR4 module with a 400GAUI-2 electrical interface
                    •    Plugging a new 802.3dj PMD (based on 200Gb/s)  into a legacy host (based on 25Gb/s, 50Gb/s or 100Gb/s lanes operating
                      at 100ppm), e.g. 400GBASE-DR2 module with a 400GAUI-8 electrical interface
                    •     In both these cases the issue is that one end of the link generates data at 100ppm, whereas the receive side can only
                   handle 50ppm
          •    The solution in both cases is to insert an XS to do the rate matching
                    •    But this will degrade PTP accuracy
          •    As it stands the spec is not technically broken (can always insert an XS), but this is a subtle interoperability issue of a sort that we
            have never introduced previously, and so multi-generational solutions are not as “plug’n’play” as they were in the past.
          •   A set of statements in 120.1.4 attempt to provide the full set of rules for managing ppm, but the details are incomplete for the two
            cases identified above
          •    Recommendation:
                    •   Add additional informative information to the ppm guidelines in 120.1.4 to clarify the subtle 100/50ppm interoperability cases
                      that need an XS, as well as a comment that this will degrade PTP accuracy





                                                                                                                                             4




-

## Page 5

Subclause 120.1.4



                                                                                                        •   Guidelines 7) and 9) in 120.1.4, state that for any 200GbE
                                                                                    or 400GbE PHY which include either a 200Gb/s per lane
                                                                         AUI or PMD (or both), then any associated 25Gb/s, 50Gb/s
                                                                                    or 100Gb/s per lane AUI in the same PHY (all the way to
                                                                                the PCS) are limited to outputting at 50ppm.
                                                                                                        •   This means that an 802.3dj based PHY cannot be directly
                                                                           supported in a legacy host with 25G, 50G or 100G per lane
                                                                          AUIs running at 100ppm. It is not allowed, period.
                                                                                                       •   This essentially places an indirect requirement that to
                                                                              support an 802.3dj PHY in a legacy platform with AUIs
                                                                                 running at 100ppm, the legacy AUIs must be part of an XS
                                                                               (cannot be part of the PHY), and the XS used to rate match
                                                                    between the 100ppm of the XS and the 50ppm of the PHY
                                                                             (see following slides).
                                                                                                        •   This addresses one of the use cases highlighted by
                                                               comment #188, but the message is somewhat subtle and
                                                                                              indirect and likely should be called out more explicitly.





                                                                                                                                             5




-

## Page 6

Note: Issue is in transmit direction
   Use Case 1a: ppm interop issue with 200G/lane PMD

               Legacy 100G/lane host (50 ppm)                                            Legacy 100/lane host (100 ppm)
                     Host                                                  Host                                     Host

                      MAC/RS                                      MAC/RS                          MAC/RS

          50 ppm        400G PCS                           100 ppm       400G PCS              100 ppm      400G DTE XS

                          16:4 BM-PMA                                             16:8 BM-PMA                              16:8 BM-PMA          50 ppm                                             100 ppm                               100 ppm

                                 400GAUI-4                                          400GAUI-8                            400GAUI-8
                                  (50ppm)                                              (100ppm)                                (100 ppm)                    Module

          50 ppm        4:16 BM-PMA                                                8:4 BM-PMA                                 8:4 BM-PMA

          50 ppm        16:2 SM-PMA                                                 400GAUI-4                            400GAUI-4
                                                                       Module        (100ppm)                Module        (100ppm)
          50 ppm        PMD
                                                             100 ppm       4:16 BM-PMA             100 ppm       4:16 BM-PMA                                                                                                                                                                                                                   •  Must use XS to convert from 100ppm to
                                                                                                                                       50 ppm
                                                            50 ppm         16:2 SM-PMA             100 ppm      400G PHY XS                •  Requires extra functionality in module                    400GBASE-DR2
                          (50ppm)                                                                                                                                                                •  A different optical module is required to
                                                             50 ppm         PMD                                                                                                       400G PCS                  interface to a legacy host with a 100ppm                                                                                                  50 ppm
                                                                                                                                       400GAUI-4 versus a legacy host with a
                                                                                                  50 ppm        16:2 SM-PMA           50ppm 400GAUI-4
                                                                   400GBASE-DR2
                                                                                         (50 ppm)              50 ppm        PMD


                                                                                                    400GBASE-DR2
           •  In this case the 400GAUI-4 is co-located with PCS                                                                           (50 ppm)                                                                                                   •  In this case the 400GAUI-4 is not co-located
          and required to be 50ppm (802.3ck)                                                                                  with the PCS and therefore allowed to run at
           •  This likely accounts for the majority of 400GAUI-4                                                           100pm (802.3ck)
          based hosts in the field                                                                                                    •  This stack up is not compliant with guideline
           •  This is stack up is compliant with guideline 9) in                                                                                  9) in 120.1.4 and is disallowed
            120.1.4, and is allowed.

                                                                                                                                             6




-

## Page 7

Note: Issue is in transmit direction
   Use Case 1b: ppm interop issue with 200G/lane PMD

                                             Legacy 50G/lane host (100 ppm)                          Legacy host 50G/lane (100 ppm)
                                                   Host                                                          Host

                                              MAC/RS                                            MAC/RS

                                      100 ppm       400G PCS                                   100 ppm      400G DTE XS

                                                          16:8 BM-PMA                                                     16:8 BM-PMA                                      100 ppm                                                   100 ppm

                                                             400GAUI-8                                                400GAUI-8
                                                                (100ppm)                                                                                                           Module         (100 ppm)                                                Module

                                      100 ppm       8:16 BM-PMA                                 100 ppm       8:16 BM-PMA

                                      50 ppm        16:2 SM-PMA                                 100 ppm      400G PHY XS               •  Must use XS to convert from 100ppm to
                                                                                                                                    50 ppm
                                      50 ppm        PMD                                     50 ppm        400G PCS                 •  Requires extra functionality in module

                                                                                               50 ppm        16:2 SM-PMA

                                             400GBASE-DR2
                                                                                    PMD                                                              (50 ppm)                                  50 ppm



                                                                                                  400GBASE-DR2
                                                                                                                                 (50 ppm)


                                                                                                                                                        •  In this case the 400GAUI-8 is always 100ppm
                                                             •  In this case the 400GAUI-8 is always 100ppm                                                                                                                                                        •  This stack up is compliant with guideline 9) in
                                                             •  This stack up is not compliant with guideline 9) in                                                                                                                   120.1.4 and is allowed, but requires an XS in the
                                                120.1.4 and is disallowed                                                                                                   module
                                                                                                                                                        •  At least this time only a single variant of module
                                                                                                                                  (with XS) is required


                                                                                                                                             7




-

## Page 8

Note: Issue is in receive direction
   Use Case 2: ppm interop issue with 200G/lane AUI

                                                     New 200G/lane host (50 ppm)
                                      Host                                                                      Host

                                   MAC/RS                                                     MAC/RS

                          50 ppm        400G PCS                                             50 ppm       400G DTE XS

                                             16:2 SM-PMA                                                                  16:2 SM-PMA                        50ppm                                                               50 ppm

                                                  400GAUI-2                                                          400GAUI-2
                                                         (50 ppm)                                    Module                                                                                                          Module        (50 ppm)

                          100 ppm       2:16 SM-PMA                                            50 ppm        2:16 SM-PMA

                          100 ppm       4:16 BM-PMA                                            50 ppm       400G PHY XS
                                                                                                                                                                                                           •  Must use XS to convert from 100ppm to 50 ppm
                          100 ppm       PMD                                                100 ppm       400G PCS                •  Requires extra functionality in module

                                                                                              100 ppm       16:4 BM-PMA

                                   400GBASE-DR4                                          100 ppm        PMD
                                              (100 ppm)


                                                                                                400GBASE-DR4
                                                                                                                          (100 ppm)

                         •  In this case the 400GBASE-DR4 PMD has to be assumed to be 100                      •  In this case the 400GBASE-DR4 PMD has to be assumed to be 100
                ppm worst case (it could be either 50ppm or 100ppm depending on               ppm worst case (it could be either 50ppm or 100ppm depending on
                          far end host)                                                                                      far end host)
                         •  This stack up does not work because of a ppm mismatch between                         •  This stack up is fine because ppm match is handled by the XS in the
                      the PMD (100ppm) and the 400GAUI-2 (only 50pm tolerant) - issue                 module
                            is in the receive direction only.                                                                      •  This stack up is supported in the current draft
                         •  Nothing in the current draft that explicitly excludes this stack up                             •  Only a single variant of module is needed





-

## Page 9

Potential solution for Use Case 1


        •   Update the text of guideline 7) in 120.1.4 as follows:

       For a PHY that includes a 200GAUI-1 interface or a 200GBASE-KR1, 200GBASE-CR1, 200GBASE-DR1, or
     200GBASE-DR1-2 PMD, the signaling rate range for a 200GAUI-8, 200GAUI-4, or 200GAUI-2 PMA output that is in the
     same package as the PCS shall be limited to +/- 50ppm, instead of +/-100ppm, otherwise the 200GAUI-8, 200GAUI-4,
       or 200GAUI-2 shall be implemented within a 200GMII Extender.

         •   Make a similar update to the text of guideline 9) in 120.1.4





                                                                                                                                             9




-

## Page 10

Potential solution for Use Case 2


        •   Needs further discussion





                                                                                                                                            10




-

## Page 11

Summary


        •   Comments #122 and #432 highlighted a potential, but subtle, multi-generation interoperability issue
            for 200GbE and 400GbE, between legacy interfaces (either AUI or PMD) based on 25Gb/s, 50Gb/s or
         100Gb/s per lane signaling and operating at 100ppm and new interfaces (either AUI or PMD) based on
         200Gb/s per lane signaling and operating at 50ppm.
        •   As it stands, the specification is not broken, but there is a subtle interoperability issue of a sort that we
         have never introduced previously, and highlighting this with an informative note/text seems to be
           appropriate.





                                                                                                                                                     11




-

## Page 12

Thanks





                                                                                                                                            12




-

# Aligning 800GBASE-ER1 logic to OIF 800ZR logic

## Page 1

Aligning 800GBASE-ER1 logic
     to OIF 800ZR logic
                   Tom Huber, Nokia





                                                                                                                          1

## Page 2

Supporters

• Mike Sluyski, Cisco
• Leon Bruckman, Huawei
• Ted Sprague, Infinera
• Eric Maniloff, Ciena
• Jeffery Maki, Juniper Networks





                                                                                                                                    2

## Page 3

800GBASE-ER1 logic baseline cf. other SDOs

• It is convenient to align 800GBASE-ER1 logic with 800ZR logic so the same
  framers/DSPs can be used for both applications
• The adopted logic baseline for 800GBASE-ER1 (nicholl_3dj_02a_2307) is based on
  asynchronous mapping (GMP) into a FEC frame and is architecturally similar to
  802.3cw
     • As a result, 800GBASE-ER1 will have a distinct PCS and PMA from other 800GBASE PHYs, and
        will rely on the XS in cases where pluggable modules are used to support 800GBASE-ER1 PHYs
• The FEC frame is the same one used in OIF 800ZR, which in turn is based on ITU-T
  G.709.6
• 800ZR and ITU-T G.709.6 do not strictly adhere to the definition of the XS to avoid
  having to process 66b blocks in the mapping of clients into the FEC frame
     • Idles are not inserted to compensate for AM removal (because this cannot be done based on
     257b blocks)
     • The 257b block streams from each flow of an 800GBASE-R client are interleaved to form the
     800G signal that is input to the GMP mapper


                                                                                                                                    3

## Page 4

Discrepancy #1: rate matching

• There are two reasons that rate matching is necessary in a PCS
     • Compensating for the insertion or removal of alignment markers by removing or inserting
       Idle blocks
     • Compensating for transitions between clock domains (again by inserting/removing Idles)
• In the 800GBASE-R PCS and XS, all rate matching is part of the 66b
  encoding/decoding process
     • The PHY_XS removes AMs, and the 66b decoding/rate matching process in the PHY_XS would
       insert Idles to compensate for that so that the nominal clock rate at the MII is preserved
• In 800GBASE-ER1, GMP provides another tool for rate matching
• In 800ZR, GMP is the only tool available for rate matching
     • The 800ZR data path disables rate matching – so it will remove AMs, but will not insert Idles
     • As such, a similar issue to what was described in bruckman_3cw_01a_2306 for 400GBASE-ZR
       exists between 800GBASE-ER1 and 800ZR


                                                                                                                                    4

## Page 5

Discrepancy #2: block interleaving

• The 800GBASE-R PCS distributes 66b blocks to two flows
    • Flow0 is blocks 1, 3, 5, 7, …
    • Flow1 is blocks 2, 4, 6, 8, …
    • 257b transcoding and subsequent PCS processes are done on each flow
• GMP requires a single 800G stream as input
    • The PHY_XS ‘unwinds’ the 800GBASE-R PCS all the way to the MII; the
    800GBASE-ER1 PCS would by default 66b-encode the MII and transcode it,
     producing the equivalent 66b block sequence 1, 2, 3, 4, 5, 6, 7, 8, …
    • OIF 800ZR creates the 800G stream that will be input to the GMP mapper by
      interleaving the 257b blocks from the two flows, so the equivalent 66b block
     order in 800ZR is 1, 3, 5, 7, 2, 4, 6, 8, 9, 11, 13, 15, 10, 12, 14, 16, …


                                                                                                                                    5

## Page 6

How to resolve the discrepancies

• To keep 800GBASE-ER1 and 800ZR the same, the input to the GMP mapper within
  the 800GBASE-ER1 PCS needs to have AMs removed, no Idles added to
  compensate, and the same equivalent block order as 800ZR
• However, the description of the 800GBASE-ER1 PCS must be compliant with the
 800G XS, which is already specified in 802.3df
     • The PHY_XS will insert Idles to compensate for removed Ams, reverse transcode to 66b,
     merge the two flows of 66b blocks, and decode to the MII
• The solution is for the 800GBASE-ER1 PCS to “undo” the operations that the
 PHY_XS does and create the same signal that 800ZR uses as input to the GMP
 mapper
     • The 800GBASE-ER1 PCS needs to remove Idles as if it will later insert AMs and insert Idles as
          if it has removed AMs
             •  This can be described explicitly in the 66b encode/rate matching process in the 800GBASE-ER1 PCS
     • The 800GBASE-ER1 PCS needs to shuffle 66b block order so that the 257b blocks that are
      presented to the GMP mapper are the same ones that would be presented by 800ZR
             •  This can be easily described as distributing to two flows, transcoding each flow, and then merging the two flows
• This produces the correct input to the GMP mapper whether or not the XS is
                                                                                                                                    6  present

## Page 7

Alignment lock, lane deskew
                                                            Lane reorder   Tx direction details
                                                         De-interleave         De-interleave
                                                  FEC decode         FEC decode   800GBASE-ER1                                                    Post-FEC interleave   Post-FEC interleave  257b blocks are reverse                                                          800G PHY_XS
                                  AM removal      AM removal   transcoded and 66b blocks
                                                   Descramble          Descramble   are re-interleaved
                                                   Reverse transcode    Reverse transcode
    Idles are inserted to compensate
                                                        66b collection   the removed AMs and restore
                                                    Decode and rate match   the MII clock rate
                                                                                                MII  To avoid processing
                                                                                                                   66 blocks, practical
Idles are removed as if to compensate for                   Encode and rate alignment                        implementations of
AM insertion later in the flow                                     Distribute to two flows                        modules won’t
“Rate alignment” is used instead of “rate                                                                              perform these
                                                                 Transcode                                  processesmatching” to call attention to the
                                              Merge the two flows of 257b blocksdifference in behavior from typical PCS
                                                                  Distribute to 100G lanesencoding/rate matching processes
                                           GMP mapping               800GBASE-ER1 PCS
       66b blocks are distributed to                     OH insertion
       two flows and transcoded                           128b interleaving
                                                          CRC32
                                                               Scramble
                                                OFEC encoding/interleaving                                7

## Page 8

Rx direction details
                                                                 Distribute/interleave     Distribute/interleave
                                                  FEC encode         FEC encode   800GBASE-ER1
 66b blocks are distributed                           Pre-FEC distribute     Pre-FEC distribute
 and transcoded                        AM insertion      AM insertion       800G PHY_XS
                                                     Scramble            Scramble
                                                      Transcode           Transcode
    Idles are removed to compensate
   the AMs that will be inserted and                          66b distribution
   restore the MII clock rate                               Encode and rate match                                                                                                                               To avoid processing                                                                                                MII                                                                                                                    66 blocks, practical
Idles are inserted as if to compensate for                  Decode and rate alignment                                                                                                                                implementations of
AM removal earlier in the flow                               66b collection                             modules won’t
“Rate alignment” is used instead of “rate                                                                               perform these
                                                             Reverse Transcode                              processesmatching” to call attention to the
                                                            Distribute 257b blocks to two flowsdifference in behavior from typical PCS
                                                             Collect 257b blocks from 100G lanesencoding/rate matching processes                                                                                    800GBASE-ER1 PCS                                          GMP de-mapping       257b blocks are reverse
                                        OH extraction and processing        transcoded and 66b blocks
                                                     128b de-interleaving         collected to a single flow
                                                CRC32 verify and error marking
                                                             Descramble
                                               OFEC decoding/de-interleaving                              8

## Page 9

Impacts to the 800GBASE-ER1 baseline

     • The proposed additional processes are details of how the rate matching and 257b
     transcoding are done in this PCS, so they don’t materially change the baseline
     • The bit rate of the input to the GMP mapper is different than what is shown in
     the baseline, but there is no difference to the symbol rate
                                            GMP
                                                           Async Boundry





                                                                                                                                                                                                               10773/10752                                          64/63

                                                                                 oFEC Coder       DP-16QAM: 1376256b
                                                                                                                                                                                                                                             118   000                                                                                                               3552   ENC0     4096                                                                                                                                                oFEC Interleaver                                                     172 032          Insert        172 368                   175 104
                                                               800G                                                                                  Information                                                                                                                                                                                                                            FAW/TS/RES                                                                                                                                                                                                                                                                                                                                Insert                                                                                                                                                                                                                                                                                                                                                       Pilots                                                                                                                                                                                            Size                                                                                                                                                      =                                                                                                                                                    172032b                                                                                                                                                                                  X   000                                                                                                                                                                                                                            Symbols                                                                                                                                                                                                                                                        Symbols                                                                                                                                                                                                                                                                                   Symbols                                             257b                                                                                                                      3552                                                                                                                     ENC1                                                                                                                                      4096                                                                                                                                                                                                 Gray                                                           AM/EOH/BOH                                                                                                                                                                                                                                          Symbols                                                                                                                                                         Map        Polarization                                                 Deinterleave/                                                                                                          Scrambler       14208          bit/sGMII                                                                                                                                                          Scrambler                                                                                                                                                                                       and                                                                            +Payload                                                                                                                                                                            16384                                                                                                                                                                                                                                                         Distribution                                                     Interleave   000                                                                                                                 Transcode                                                                                                                      3552                                                                                                                     ENC0                                                                                                                                      4096                                                                                                                                                                                                                                 Interleave                                                                     +CRC32                                                                                                                                                                                                                                                                                                    Insert                                                                                                                                                                                                                            pol     Sym/Sec161819                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      InterblockInterleaver                                                                                                                                                oFEC                                                                                                                                                                                        Interleaver                                                                                                                                                                                                                  172 032                                                                                                                                                                                                                                            172 368                                                                                                                                                                                                                                                                      175 104                                                                                                                                                Encode/Decode                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                DP-16QAM                                                                                                                                                                                                                                                                                                                                Insert                                                                                                                                                                                                                                                                                                                                                       Pilots                                                                        +pad                                                                                                                                                                                                                            FAW/TS/RES                                                                                                                                                                                              Y pol                                                                                                                                                                                            Size                                                                                                                                                      =                                                                                                                                                    172032b                                                                                                                                                                                                                            Symbols                                                                                                                                                                                                                                                        Symbols                                                                                                                                                                                                                                                                                   Symbols                                                                                                                      3552                                                                                                                     ENC1                                                                                                                                      4096   800                                                                                                                                                                                                                                          Symbols                                                                                                                                                                                                                                             677
                                                                      506 619     805 649                825 000                        000 000                                             803                                                  125                                                     000 000   804 979                                                                                        152 794                               84x DP-16QAM                              803 085 784                                           912.109375                                                                                           bit/s                                                                                                                     bit/s                             bit/s                                                                     bit/s                                                                                                                                                                                                                                                                 804 824                                                                                                                                                                              929 036                                                                                                                                                                                         860 880                                                          945 626                                                    bit/s                                                                                                                                                                                                                                                                                               b/sec                                                                                                                                                                                                           b/sec




    800GMII          64/66             Rate alignment                 Transcode              800ER Container          CRC32+ PAD            OFEC           FAW + TS + RES                PS         16QAM symbol rate

 800 000 000 000  825 000 000 000    824 959 716 796.875       803 085 784 912.109375         804 979 506 619        805 649 152 794      929 036 860 880          930 851 385 999          945 626 804 824        118 203 350 603

                                                                                                                                         9

## Page 10

Comparing to P802.3cw

• The same rate matching discrepancy existed between OIF 400ZR and
 400GBASE-ZR, but was noticed later in the process
• The solution in P802.3cw was to include rate matching in the description of
  the GMP mapper/demapper in order to minimize text changes
     • The process for the GMP mapper (155.2.5.3) removed Idle blocks to align the bit rate
     with the 400ZR bit rate
     • The process for the GMP demapper (155.2.6.8) added Idle blocks to align the bit rate
     with the MII
• The approach proposed here is simpler
     • The GMP mapping process is exactly the same as it is in OIF and ITU documents
     • Describing the “extra” processes separately will make it easier for implementers to
     omit the processes that are not strictly necessary (i.e., there won’t be a need to
       partially implement any processes specified in 802.3)


                                                                                                                                   10

## Page 11

800GBASE-LR1 is not impacted

• 800GBASE-LR1 aligns to OIF 800LR
• The 800LR IA is based on the full XS and uses synchronous mapping
  into the inner FEC frame





                                                                                                                                   11

## Page 12

Proposal

• Adopt the PCS processes on slides 6-7 for the 800GBASE-ER1 PCS
 (without the notation about which ones will be skipped in
 implementations that use the XS)





                                                                                                                                   12

## Page 13

Thank you!





                                                                                                                                   13

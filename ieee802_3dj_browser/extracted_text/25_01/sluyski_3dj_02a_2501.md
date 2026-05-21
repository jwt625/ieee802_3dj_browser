# oFEC Codeword Error Marking

## Page 1

oFEC Codeword Error Marking

           Mike Sluyski – Cisco
          Matt Brown – Alphawave
         Tom Huber - Nokia

P802.3dj meeting, Phoenix, January 22, 2025

                                                                                                         1

## Page 2

FlexO-xe to OFEC adaptation


      The fundamental block size of oFEC is 3552bits. At
     800G there are actually 256 blocks that constitute
      116 x 10280b of FlexO-xe -like framed data. The
      payload of the FlexO-xe frame contains GMP
     mapped Ethernet (mapped as 257b blocks which
      are 128b interleaved to the FlexO-xe. A CRC32 is
     added to every 4 x 10280b rows. This CRC protects
       against false negative errors passing through the
      FEC decoder. If the FEC indicates a UCB the block is
      corrupted and the CRC would fail. If the FEC
      unknowingly passes a bad block the CRC32 is meant
       to catch that. The PCS block is responsible to
      generate the \\E block errors to the host based on
      CRC32.





-                                                                                                                                             2

## Page 3

Summary



        •  CRC size is 41 120 bits.
        •   On average 40 832 bits are MAC data bits
        •    Target FLR is 6E-11.

        •   Based on numbers above CRC block error ratio is expected to be less than 5.903E-11.
        •   The CRC block is deinterleaved across 84 FEC codewords the oFEC codeword error ratio is 84x smaller or
      7.027E-13.

        •   Conversion between FLR to block error ratio is:
        •   FLR = BlockErrorRatio * (1 + NumberOfBitsPerEthernetFrame/NumberofDataBitsPerBlock)





-                                                                                                                                             3

## Page 4

Backup

     •  From nicholl_3dj_01a_230630





-                                                                                                                                             4

## Page 5

PCS - oFEC encoder/interleaver/merge

                                                               OFEC Codec


                                                                                                                   3552b   ENC_DEC_0   4096b                                                                                                                                                                                                 Intra block                                                                                                                                            Container 10280b                                                                                                                                 Interleaver_0    8192b                          PMA
                 ×                                                    1192480b                                                                                                                   3552b   ENC_DEC_1               Size = 172032b                                                                                                                                                 992b                                                                              1193472b                                                                                                                                                                                             Padding                                                                                                                                                                                                              x 16,384b                                                                                                    84 x 14208b                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              interleaver   84                                    –                                                      2056b rows)                           +                                                                                                                                                                                                                                                                                                                              Scrambler  bit-wise                                                                                                                                                                                                       (1,376256b)                                                                                                                       (1,193,472b)                                                                   rows          (580 ×                                                                                                                   3552b   ENC_DEC_2   4096b       Intra block                                    block                                                                                                                                                 800G
                                                  512                                                                                                                                                                                          800GBASE-ER                                                        and   De-interleaver                                                          Interleaver_1    8192b                                                                                                                                                                                 Codec                                                                                                                                                                           800GBASE-ER                                                              CRC32                                                                                                                   3552b   ENC_DEC_3   4096b    Size = 172032b                               Inter                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 800GBASE-ER


                                                                                                                 84 x DP-16QAM

        •  The oFEC block includes a scrambler which is reset at the beginning every 580 x 2056b rows of information bits.
        •  The oFEC block is organized as 4 oFEC encode/decoders (ENC_DEC_[0..3]) followed by two Intra block interleavers
         (Intra_block [0..1]) and an inter-block interleaver. These functions operate in parallel to produce an oFEC codeword.
        •  A codeword is a semi-infinite set of bits organized in a matrix with a semi-infinite number of rows and N columns
        (N=128).
        •  84 oFEC codec blocks are ratio locked and aligned to the media-side DSP super frame.
        •  The interleaver structure is organized as an (84,8) array of 16b x 16b square blocks and contains two mechanisms:
        •  An intra-block interleaver (170,032b) reorders the bits in each 16b x 16b square block to ensure that the bits in each row
       and column of a square block at the encoder output are remapped uniformly in the square block for transmission.
        •  An inter-block interleaver ensures that nearby symbols on the link contain bits that are widely separated from the encoder
         output.
        •  The oFEC codec block consumes 1,193,472b and produces 1,376,256b of data and parity, (128/111) expansion ratio


-                                                                                                                                             5

## Page 6

800GBASE-ER1 PHY Overview


                                                               •   Builds upon the efforts in 802.3cw to define an
                                            802.3 PHY documentation structure to support a
                                                coherent optical interface
                                                                      •   Split of functionality between PCS, PMA and
                                    PMD
                                                                      •   Definition of PMA and PMD services
                                                           interfaces
                                                               •  PCS
                                                                      •  256/257b data encoding/decoding
                                                                      •  GMP mapping/demapping
                                                                      •  FEC encoding/decoding
                                                                            •  based on oFEC defined for 800ZR/ZR+
                                                               •  PMA
                                                                      •  DP-16QAM generation/recovery
-                                                                                                                                             6

## Page 7

PCS - 257b distribution & GMP mapping
                                                                         1  Columns                                                                             5140
                                                             4.2     257b
                                                                                                                                                                                                                              480          480        320       5b Pad                                                •  257b stream is distributed and GMP    rows
                                                             3.2                                                                                                                                                                                                                                                                             15 x 257b                                                                                                                     AM     EOH    BOH

                                                             2.2     257b                                                                                                                                                                                                                                                           20 x 257b                                                         257b          mapped into the payload area of 8 x     12
                                                             1.2     257b                                                                                       3                            100G Synchronous and aligned lanes
                                                             8.1     257b                                                                                                                                                                               .                                                                                            PCS
                                                                                                                                                                                                                                                                   .                                                             7.1     257b              •  Alignment Markers and OH                                                                                                                                                                                  Lane
                                                                                                                                                                                                                                                                   .                 Payload Area 2,555 x 257b          0
                                                             6.1     257b                                                                                                                                                                                                                    800GAUI-n                               (AM/EOH/BOH) is added to each lane                                   blocks
                                                             5.1     257b
                                                                                                                             128                                   20 x 257b                                                             4.1     257b                for monitoring and signaling purposes                                                                                                                                1    AM     EOH    BOH
                                                             3.1     257b                                                                                       2                                between link endpoints.
                                                             2.1     257b                                                                                       3
                                                             1.1     257b                                                                                                                                                                               .                                                                                                                                                                                                                                                                                                                                           PCS                                                                                                                                                                                                                                                                   .
                                                                                                                                                                                                                                                                   .                 Payload Area 2555 x 257b                                         Lane
                                                                                                                                                                                                     blocks               1


                                                                                                                             128

                                                                        1.4     2.4     3.4     4.4     5.4     6.4      7.4     8.4

                                                                        1.3     2.3     3.3     4.3     5.3     6.3      7.3     8.3

                                                                        1.2     2.2     3.2     4.2     5.2     6.2      7.2     8.2

                                                                        1.1     2.1     3.1     4.1     5.1     6.1     7.1     8.1


                                                                                                                                1    AM     EOH    BOH
                                                                                                                                2
          1           480481           960 961   1280128112851286                                               5140                                1           480 481           960961   1280 128112851286                                               5140                           3
                     Columns                                                                                                                                                 Columns            rows                                                                                                                             rows
                  AM        EOH      BOH       Payload (3855 bits) or 15 x 257b              1                                                                                                                              1                                                                                                                    AM        EOH      BOH       PayloadPayload (3855(3855 bits)bits) oror 1515 xx 257b257b                                                          .                                                                                            PCS
              2                          480b           320b          5b Pad                                                                          2                       Payload (5140 bits) or 20 x 257b
                                            Payload                                                  (5140 bits) or                                                                                                                                                                                                     Payload                                                                                                                                                                                                          (5140 bits) or                                                                                                                                                                                                                                                                   .              3                                                                                                                              3                                                                                                                                                                                                                                                                                                                                                                                                                                                          Lane                                                        20 x 257b                                                               Lane                                                                                                                                                                                               20 x 257b                                                               Lane                                                                                                                                                                        2555 x 257b                                                                                                              7                              .                                                                                                                                                                                                                                                              .                                                                                                                                                                                                                                                                   .                 Payload Area                                                                                                                                                PCS                                                                                                                                                                                                                                                                                                                                                                PCS                                                                                                                                                                                                                                                       IID_0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                IID_7                              .                                                                                                                                                                                                                                                              .                                                                                                                                                                                                     blocks                                     Payload                                             area                                                                                                                                                     Payload                                                                                                                                                             area                              .                                                                                                                                                                                                                                                              .                                                                                                                                                                                                 100G                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     100G

            128                       Payload (5140 bits) or 20 x 257b                                                                       128                       Payload (5140 bits) or 20 x 257b                                   128
-                                                                                                                                             7

## Page 8

PCS – 128b Interleaving



                             100G100GLR/ERPCSinstancelane IID=0IID=1                                    100G100GLR/ERPCSInstancelane IID=1IID=2                                                              100G100GLR/ERPCSInstanceLane IID=7IID=8
                              5140×128b5140×128b (128(128 rowsrows ×× 5140b)5140b)                                   5140×128b5140×128b (128(128 rowsrows ×× 5140b)5140b)                                                               5140×128b5140×128b (128(128 rowsrows ×× 5140b)5140b)

                                                      5b5b PADPAD ++                                                   5b5b PADPAD ++                                                                              5b5b PADPAD ++
                            10x128b10x128b OHOH               2555×257b2555×257b payloadpayload                     10x128b10x128b OHOH               2555×257b2555×257b payloadpayload                                                 10x128b10x128b OHOH                 3555b3555b payloadpayload


                                                             PADPAD                                                                     PADPAD                                                                                                                 EOHEOH          PADPAD                                                             EOHEOH                                                                                        EOHEOH                                                                        AMAM
                AMAM  AMAM  AMAM  AMAM  EOHEOH  EOHEOH  EOHEOH        BOHBOH  BOHBOH                          AMAM  AMAM  AMAM  AMAM  EOHEOH  EOHEOH  EOHEOH        BOHBOH  BOHBOH                                                      AMAM  AMAM  AMAM        EOHEOH  EOHEOH  EOHEOH        BOHBOH  BOHBOH                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          PayloadPayload                                    PayloadPayload                                                                                                                                                                                                                                                                                             BOHBOH                               PayloadPayload                                                             BOHBOH                                                                                        BOHBOH                                        EOHEOH                                                                                        EOHEOH                                                                                                                                  EOHEOH





                                                                                                                                                                                                                                    128b128b




                                                                            8080 ×× 128b128b OHOH                                  40b40b PADPAD ++ 1022010220 ×× 257b257b payloadpayload

                                                                                                800G800GASE-LR/ERInformationcontainerstructure
                                                                                                     4112041120 ×× 128b128b (256(256 rowsrows ×× 10280b)10280b)


                  8 x 100G lanes are 128b interleaved to an 800G structure

-                                                                                                                                             8

## Page 9

PCS - 800G structure adapted to oFEC


                                                                                    •  The 800G structure at the output of the 128b
                                                                         interleaver can be redrawn as 2560 rows x
                                                    2056b (5,263,360b) total.
                                                                                    •  580 x 2056b rows + 29 x CR32 + 64-bits of
                                                       pad align to 84 oFEC blocks (1,193,472b)
                                                                                    • A CRC32 is generated covering every 20 x
                                                    2056b rows to ensure MTTFPA.
                                                                                    •  84 oFEC blocks correspond to a symbol based
                                                                           optical frame (DSP Superframe).
                                                                                    •  The oFEC block includes a scrambler which is
                                                                    reset at the beginning every 580 x 2056b rows
                                                                        of information bits.
                                                                                    •  The oFEC blocks produce 1,376,256b of data
                                                   + parity to the PMA.




-                                                                                                                                             9

## Page 10

Data rates overview



                                                  GMP
                                                                  Async Boundry





                                                                                                                                                                                                                      10773/10752                                          64/63

                                                                                     oFEC Coder       DP-16QAM: 1376256b
                                                                                                                                                                                                                                                                                                        118           000                                                                                                                3552   ENC0     4096
                                                                                                                                                        oFEC Interleaver                                                     172 032          Insert        172 368                   175 104
                                                                                                                                                                                                                                  FAW/TS/RES                                                                                                                                                                                                                                                                                                                                         Insert                                                                                                                                                                                                                                                                                                                                                                  Pilots                                                                     800G                                                                                          Information                                                                                                                                                                                                   Size                                                                                                                                                             =                                                                                                                                                                                      X                                                                                                                                                                                                                                   Symbols                                                                                                                                                                                                                                                               Symbols                                                                                                                                                                                                                                                                                          Symbols           000                                                    257b                                                                                                                             3552                                                                                                                            ENC1                                                                                                                                              4096                                                                                                                                                                                                          Gray                                                                                                                                                              Map                                                                                                                                                                                                                                                 Symbols                                                                 AM/EOH/BOH                                                                                                                                                                                                                                                                  Polarization                                                          Deinterleave/                                                                                                                 Scrambler       14208                         bit/s                                                                                                                                                                  Scrambler          GMII                                                                                                                                                                                                and                                                                                    +Payload                                                                                                                                                                                   16384                                                                                                                                                                                                                                                                  Distribution                                                              Interleave           000                                                                                                                                                                           Transcode                                                                                                                              3552                                                                                                                            ENC0                                                                                                                                              4096                                                                                                                                                                                                                                         Interleave                                                                           +CRC32                                                                                                                                                                                                                                                                                                           Insert                                                                                                                                                                                                                               pol      Sym/Sec 161819                                                                                                                                                           172032b                                     Interblock  Interleaver                                                                                                                                                        oFEC                                                                                                                                                                                                 Interleaver                                                                                                                                                                                                                       172 032                                                                                                                                                                                                                                                  172 368                                                                                                                                                                                                                                                                           175 104                                                                                                                                                                                                                               Encode/Decode                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               DP-16QAM                                                                                                                                                                                                                                                                                                                                         Insert                                                                                                                                                                                                                                                                                                                                                                  Pilots                                                                               +pad                                                                                                                                                                                                                                  FAW/TS/RES                                                                                                                                                                                                   Y pol                                                                                                                                                                                                   Size =                                                                                                                                                           172032b                                                                                                                                                                                                                                   Symbols                                                                                                                                                                                                                                                               Symbols                                                                                                                                                                                                                                                                                          Symbols                                                                                                                              3552                                                                                                                            ENC1                                                                                                                                              4096           800                                                                                                                                                                                                                                                 Symbols                                                                                                                                                                                                                                                                                                        677
                       825 000 000 000               803 125 000 000   804 979 506 619     805 649 152 794                               84x DP-16QAM
                                       bit/s                                  bit/s                 bit/s                    bit/s                                                                                     929 036 860 880                                                         945 626 804 824
                                                                                                                                                                                                                     b/sec                                                                            b/sec





                   GMII                   64/66               Transcode          800ER Container       CRC32+ PAD         OFEC          FAW + TS + RES            PS         16QAM symbol rate

              800 000 000 000        825 000 000 000        803 125 000 000       804 979 506 619      805 649 152 794      929 036 860 880          930 851 385 999          945 626 804 824        118 203 350 603

     800GBASE-ER1 = DP-16QAM @ 118.203350603
     GSym/Sec

     OIF 800ZR and ITU-T FlexO-8e = DP-16QAM @ 118.203350603 GSym/Sec (Interoperable).




-                                                                                                                                            10

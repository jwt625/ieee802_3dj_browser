# Logic baseline proposal (PCS and PMA) for a single Lambda coherent solution to address the 800GbE 10km and 40km SMF objectives

## Page 1

Logic baseline proposal (PCS and PMA) for a
single Lambda coherent solution to address the
   800GbE 10km and 40km SMF objectives


            Jim Duda, Gary Nicholl, Mike Sluyski - Cisco


         P802.3dj interim meeting, San Antonio, May 2023
                                                                                                                                             1

## Page 2

Introduction

•   williams_3dj_01a_2303 provided an overview of a logic baseline to address the
   800GbE 10km and 40km objective, based on a single lambda coherent solution using
   oFEC
•   nicholl_3dj_optx_01_230427 proposed a small modification to this proposal by
    replacing the asynchronous GMP mapping with a synchronous mapping, to address
   some concerns over PTP that were raised during the March plenary meeting in
    Atlanta
•   This contribution builds open the two previous contributions to provide a complete
    logic baseline proposal (PCS and PMA)





                                                                                                                                      2

## Page 3

Supporters


        •  Jörg-Peter Elbers, Adtran/Adva                         •  Frank Chang, Source Photonics*
        •  Ross Saunders, Adtran/Adva                             •  Dave Estes, Spirent
        •  Vasudevan Parthasarathy, Broadcom                   •  Paul Brooks, Viavi*
        •  Mark Gustlin, Cisco                                       •  Huijun Sha, Viavi
        •  Vipul Bhatt, Coherent                                    •  Haojie Wang, China Mobile
        •  Roberto Rhodes, Coherent                              •  Xue Wang, H3C
        •  Gert Sarlet, Coherent                                     •  Yu Zhu, Hengtong Group
        •  Ted Schmidt, Effect Photonics                           •  Yanjun Zhu, Hisense
        •  Tomoo Takahara, Fujitsu Labs                            •  Zhan Su, Ruijie Networks
        •  Ted Sprague, Infinera                                     •  Rangchen Yu, SiFotonics
        •  Greg D Le. Cheminant, Keysight                         •  ChiYuan Chen, Spirent
        •  Jerry Pepper, Keysight                                    •  Aihua Liu, ZTE
        •  Tom Palkert, Macom                                      •  Chengbin Wu, ZTE
        •  Kumi Omori, NEC
                                                                        *Supports proposal for 40km only


                                                                                                                                     3

## Page 4

Logic Architecture Goals

• Leverage broad industry investment in adjacent applications (800ZR/ZR+), to provide
  a common logic baseline based on oFEC to support a single lambda coherent solution
  for 800GBASE-LR1 and 800GBASE-ER1 (and a potential future 800GBASE-ZR1).
• Build upon the ongoing work in 802.cw (400GBASE-ZR) to define an 802.3 PHY
  documentation structure for a coherent interface
• Support both 800GAUI-8 (100G/lane) and 800GAUI-4 (200G/lane)
• Separate FEC for electrical and optical interfaces (“segmented FEC”)
    • Decouples the AUI and PMD developments (simpler and lower risk)





                                                                                                                                      4

## Page 5

800 Gb/s PHYs Descriptions


    Name                  Description
    800GBASE-LR1        800 Gb/s Coherent C-band PHY capable of
                               transmission up to at least 10 km of SMF
    800GBASE-ER1        800 Gb/s Coherent C-band PHY capable of
                               transmission up to at least 40 km of SMF





                                                                                                                                        5

## Page 6

Adopted logic architecture for reference

This proposal fits within the adopted 802.3dj logic architecture





                                                      Focus of this proposal





   From: gustlin_3df_01a_220517
                                                                                                                                     6

## Page 7

IEEE 802.3dj Architecture Overview



                                                      •  Based on a Type 3 FEC/PHY scheme (“segmented FEC”) as
                                             described in brown_3dj_optx_adhoc_01a_230222
                                                           • Same architecture as 400GBASE-ZR (802.3cw)
    800G MII Extender                                                      •  The 800GBASE-LR1/ER1 PHYs only cover the optical links
                                                           • No optional AUIs are supported within the PHY
                                                      •  AUIs (if required) are supported using the 800GMII Extender
                                                           •  800GAUI-8 defined in 802.3df (already done)800GBASE-LR1/ER1 PHY
                                                           •  800GAUI-4 will be defined in 802.3dj



        This baseline proposal only addresses the 800GBASE-LR1/ER1 PHY

                                                                                                                                        7

## Page 8

800GBASE-LR1/ER1 PHY Overview


                                                        •    Builds upon the efforts in 802.3cw to define an 802.3
                                       PHY documentation structure to support a coherent
                                                      optical interface
                                                               •   Split of functionality between PCS, PMA and PMD
                                                               •   Definition of PMA and PMD services interfaces
                                                        •   PCS
                                                               •  256/257b data encoding/decoding
                                                               •  Synchronous mapping
                                                               •  FEC encoding/decoding
                                                                     •  based on oFEC defined for 800ZR/ZR+
                                                        •  PMA
                                                               •  DP-16QAM generation/recovery




                                                                                                                                      8

## Page 9

PCS - Functional Block Diagram


                                                       •  Leverages efforts from IEEE 802.3cw, OIF 400ZR, OIF
                                            800ZR, Open ROADM, and ITU-T SG15.
                                                       •  Based on oFEC
                                                       •  PCS functions:
                                                            •  64B/66B encode, 256B/257B transcode
                                                            •  257b de-interleave/interleave and synchronously
                                      map/demamp to/from 8 x 100G lanes
                                                            •  AM/OH (EOH/BOH) Insert/Remove
                                                            •  128b interleave/de-interleave 100G lanes to/from
                                         800G structure
                                                            •  CRC32 generate/check
                                                            •  oFEC Encode/decode





                                                                                                                                      9

## Page 10

PMA - Functional Block Diagram


                                                       •  DP-16QAM PMA
                                                       •  Leverages heavily from the DP-16QAM PMA defined for
                                         400GBASE-ZR (802.3cw, Clause 155)
                                                       •  PMA functions:
                                                            •  16QAM symbol generation and polarization
                                                        distribution (X and Y)
                                                            •  DSP frame – 175,104 DP-16QAM symbols per X/Y
                                                         polarization. Organized as 24 DSP sub-frames @
                                                7296:
                                                                 •   Pilot Symbol (PS) spacing every 64 symbols -
                                               2736 symbols
                                   ×                                                                 •  Training Symbols (TS) – 24   11 Symbols (first
                                                  symbol shared as PS).
                                                                 •  Frame Alignment Word (FAW) - 22 symbols
                                                                 •  Reserved/User Defined (RES) - 74 symbols


                                                                                                                                     10

## Page 11

PCS - 257b distribution & synchronous mapping




                                                    1                                                                                                                                              Columns                                                        5140
                                                  4.2     257b
                                                                                                                                                                                                                    480          480        320       5b Pad                                          •  257b stream is distributed and                 rows
                                                  3.2

                                                  2.2     257b                                                257b              synchronously mapped into the payload      12    AM     EOH    BOH 20 x 257b          15 x 257b
                                                  1.2     257b                                                                                       3                                    area of 8 x 100G lanes
                                                  8.1     257b                                                                                                                                                                                .                                                                     PCS
                                                                                                                                                                                                                                                      .                                                  7.1     257b              •  Alignment Markers and OH                                                                                                                                           Lane
                                                                                                                                                                                                                                                      .                 Payload Area 2,555 x 257b       0                                                                                                                             800GAUI-n  6.1     257b                              (AM/EOH/BOH) is added to each lane for                                   blocks
                                                  5.1     257b
                                                                                                                       128                                   20 x 257b                                                  4.1     257b              monitoring and signaling purposes                                                                                                                          1    AM     EOH    BOH
                                                  3.1     257b                                                                                       2                               between link endpoints.
                                                  2.1     257b                                                                                       3
                                                  1.1     257b                                                                                                                                                                                .                                                                                                                                                                                                                                               PCS                                                                                                                                                                                                                                                      .
                                                                                                                                                                                                                                                      .                 Payload Area 2555 x 257b                              Lane                                                                                                                                                                                             blocks           1

                                                                                                                       128
                                                            1.4     2.4     3.4     4.4     5.4     6.4      7.4      8.4

                                                            1.3     2.3     3.3     4.3     5.3     6.3      7.3      8.3

                                                            1.2     2.2     3.2      4.2     5.2     6.2      7.2      8.2

                                                            1.1     2.1     3.1      4.1      5.1      6.1      7.1      8.1

                                                                                                                          1    AM     EOH    BOH
                                                                                                                          2
  1        480481        960961 1280128112851286                                  5140                        1        480481        960961 1280128112851286                                  5140                           3
        Columns                                                                                                                                    Columnsrows                                                                                                                 rows
        AM        EOH      BOH       Payload (3855 bits) or 15 x 257b   1                                                                                                                  1                                                                                                          AM        EOH      BOH       PayloadPayload (3855(3855 bits)bits) oror 1515 xx 257b257b                                                          .                                                                    PCS
   2                          480b           320b          5b Pad                                                                          2                       Payload (5140 bits) or 20 x 257b
                            Payload (5140 bits) or 20 x 257b                                                                                                                                                                                     Payload (5140 bits) or 20 x 257b                                                                                                                                                                                                                                                      .   3                                                                                                                  3                                                                                                                                                                                                                                                                                                                               Lane                                                                                                                         Lane                                                                                                                                                                                                                                                                                                                                        Lane
                                                                                7      .                                                                                                                                                                                                                                       .                                                                                                                                                                                                                                                      .                 Payload Area 2555 x 257b                                                                                           PCSIID_0                                                                                                                                                                                                                                                      PCSIID_7      .                                                                                                                                                                                                                                       .                                                                                                                                                                                             blocks
      .                      Payload area                                                     100G                                                                                              .                      Payload area                                                     100G

 128                       Payload (5140 bits) or 20 x 257b                                                                       128                       Payload (5140 bits) or 20 x 257b                                   128
                                                                                                                                                 11

## Page 12

PCS – 100G lane format and overhead
         Columns  1                                                                                  5140
                                  480b           320b          5b Pad                                 •  100G lane is 128 rows x 5140b rows
    1     AM        EOH      BOH      1  2  3  4  5  6  7  8  1  2  3  4  5  6  7                                                                         •   1st row contains 480b AM; 480b EOH and 480b
           8    2                             Payload (5140 bits) or 20 x 257b                               of BOH    3
                                                                                                                           Lane
        .                                                                         •  The 1st 5-bits of payload area is an all-zero pad                                                                                            PCSIID_0        .                          Payload area                                 to align to 257b.        .                                                                                                                   100G
                                                                         •   1st row carries 15 x 257b payload
  128                       Payload (5140 bits) or 20 x 257b                                •  Rows 2-128 carry 20 x 257b payload


          128b                                         224b
                                                                         •  480b Alignment Marker (AM) Field   FA1FA1FA1FA1FA1FA1FA1FA1FA1FA1FA1FA1FA1FA1FA1FA1FA2FA2FA2FA2FA2FA2FA2FA2FA2FA2FA1FA2FA2FA2FA2FA2                      RES
                                                                              •  16 Octet FA1= 0x09   1 2 3 4                   161 2 3 4                    16
                                                                              •  16 Octet FA2=0xD7       FA1 = 0x09            FA2 = 0xD7                    RES = 0x00

   1            Columns                                                        5140                                    •  28 Octet RES = 0x00
  rows       480          480        320       5b Pad                                                                         •  480b Extended Overhead (EOH) – Not used by
     1    AM     EOH    BOH                  15 x 257b
     2                                    20 x 257b                                    800GBASE-LR1/ER1
     3                                                                    •  320b Basic Overhead – Mostly not used for 800GBASE-           .                                                                     PCS
           .                                                                                                      Lane                      LR1/ER1 (except for link degrade signaling)
           .                 Payload Area 2,555 x 257b       0
                                    blocks                                               •  5b of pad for 257b alignment
   128                                   20 x 257b
                                                                                                                                     12

## Page 13

= not used (set to “0”)PCS – BOH Overhead


                       MFAS:      Multi-Frame Alignment
                           STAT:       Status
                           GID:       Group Identification
                                   IID:       PHY member Identification
Frame  MFAS        1 Byte 2      3     4     5      6     7     8     9     10     11   12   13                  26  27   28  29                   40
                        MFAS    STAT          GID            RES     IID            MAP                 CRC                  FCC            OSMC  1    xxxxx000
                        MFAS    STAT       Avail               JC4      JC1           MAP                 CRC                  FCC            OSMC  2    xxxxx001
                        MFAS    STAT                       JC5      JC2           MAP                 CRC                  FCC            OSMC  3    xxxxx010
                        MFAS    STAT                       JC6      JC3           MAP                 CRC                  FCC            OSMC  4    xxxxx011                                                                                                                                                                            RES
                        MFAS    STAT        RES       MSI     PT            MAP                 CRC                  FCC            OSMC  5    xxxxx100
                        MFAS    STAT                       JC4      JC1           MAP                 CRC                  FCC            OSMC  6    xxxxx101
                        MFAS    STAT                       JC5      JC2           MAP                 CRC                  FCC            OSMC  7    xxxxx110
                        MFAS    STAT     CSTAT              JC6      JC3           MAP                 CRC                  FCC            OSMC  8    xxxxx111





               12345678
                                                                            •  Mostly unused for 800GBASE-LR1/ER1 (set to “0”)
       12345678      CSF       RES LDRD                •  STAT field is used to support Link Degrade signaling                                                  MNT
                       LDRD                    RPF       RES                         MNT                             Host status overhead



                                                                                                                                      13

## Page 14

PCS – 128b Interleaving


                  100G100GLR/ERPCSinstancelane IID=0IID=1                                    100G100GLR/ERPCSInstancelane IID=1IID=2                                                              100G100GLR/ERPCSInstanceLane IID=7IID=8
                 5140×128b5140×128b (128(128 rowsrows ×× 5140b)5140b)                                   5140×128b5140×128b (128(128 rowsrows ×× 5140b)5140b)                                                               5140×128b5140×128b (128(128 rowsrows ×× 5140b)5140b)

                                           5b5b PADPAD ++                                                   5b5b PADPAD ++                                                                              5b5b PADPAD ++
                10x128b10x128b OHOH               2555×257b2555×257b payloadpayload                    10x128b10x128b OHOH               2555×257b2555×257b payloadpayload                                                10x128b10x128b OHOH                 3555b3555b payloadpayload



                                              PADPAD                                                                     PADPAD                                                                                                     PADPAD
                                                                                                                                                                                                       EOHEOH                               EOHEOH                                                                 EOHEOH                                                     AMAM
  AMAM AMAM AMAM AMAM EOHEOH EOHEOH EOHEOH     BOHBOH BOHBOH        ……          AMAM AMAM AMAM AMAM EOHEOH EOHEOH EOHEOH     BOHBOH BOHBOH        ……                               AMAM AMAM AMAM     EOHEOH EOHEOH EOHEOH     BOHBOH BOHBOH        ……                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      PayloadPayload                         PayloadPayload                                                                                                                                                                                                       BOHBOH                     PayloadPayload                               BOHBOH                                                                 BOHBOH               EOHEOH                                                                 EOHEOH                                                                                                EOHEOH





                                                                                                                                                             128b128b



                                                                8080 ×× 128b128b OHOH                                  40b40b PADPAD ++ 1022010220 ×× 257b257b payloadpayload

                                                                                     800G800GASE-LR/ERInformationcontainerstructure
                                                                                        4112041120 ×× 128b128b (256(256 rowsrows ×× 10280b)10280b)

                 8 x 100G lanes are 128b interleaved to an 800G structure

                                                                                                                                     14

## Page 15

PCS - 800G structure adapted to oFEC


                                                                            •  The 800G structure at the output of the 128b
                                                                      interleaver can be redrawn as 2560 rows x 2056b
                                                                 (5,263,360b) total.
                                                                            •  580 x 2056b rows + 29 x CR32 + 64-bits of pad align
                                                                  to 84 oFEC blocks (1,193,472b)
                                                                            •  A CRC32 is generated covering every 20 x 2056b
                                                          rows to ensure MTTFPA.
                                                                            •  84 oFEC blocks correspond to a symbol based
                                                                        optical frame (DSP Superframe).
                                                                            •  The oFEC block includes a scrambler which is reset
                                                                      at the beginning every 580 x 2056b rows of
                                                                 information bits.
                                                                            •  The oFEC blocks produce 1,376,256b of data +
                                                                       parity to the PMA.





                                                                                                                                     15

## Page 16

PCS - oFEC overview


                                                            OFEC Codec

                                                                                                             3552b   ENC_DEC_0   4096b                                                                                   Container                                                             10280b                                                                                                                                 Interleaver_0Intra block     8192b                   PMA          ×             1192480b              Padding 992b     1193472b                             3552b   ENC_DEC_1               Size = 172032b                                                                                                                                                                                                       x 16,384b                                                                                              84 x 14208b                                                                                                                                                                                                                                                  interleaver   84                  + –                                        Scramblerbit-wise                                                                                                                                                                                               (1,376256b)                                                                                                               (1,193,472b)                                         rows          (580 × 2056b rows)                                                                                                  800G                                          3552b   ENC_DEC_2   4096b       Intra block                          block                                                                            and                              512                                                                                                                                                                                                                                                                                                                                                                              De-interleaver                                                          Interleaver_1    8192b                                                                                                                                                    800GBASE-LR/ER                                                                                          CRC32                          Codec                        3552b   ENC_DEC_3   4096b    Size = 172032b                      Inter                                                                                                                                  800GBASE-LR/ER                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             800GBASE-LR/ER

                                                                                                           84 x DP-16QAM



 •  The proposed oFEC is detailed in ITU-T G.709.3 Appendix III, IV, and V, Open ROADM MSA 5.0 W-Port Digital
    Specifications, and OpenZRplus v2.0.
 •  Suggested to reference to one of these documents in the specification
 •  The oFEC engine is a block-based encoder and iterative Soft-Decision (SD) decoder.
 •  With 3 SD iterations the Net Coding Gain is 11.6 dB @ 10-15 (DP-16QAM), with pre-FEC BER threshold of 2.0×10-
    2.
 •  The latency of the oFEC encoder/decoder pair, including interleaving and deinterleaving, is 800,000 bits. 800,000
    bits. For this 800GBASE-LR1/ER1 implementation this equates to ~1.5µs.

                                                                                                                                     16

## Page 17

PCS - oFEC encoder/interleaver/merge

                                                      OFEC Codec
                                                                                                   3552b   ENC_DEC_0   4096b       Intra block                            PMA
                                                                                                                                                             Interleaver_0    8192b
                                                                                                   3552b   ENC_DEC_1               Size = 172032b                                                                                                                                                                                                Scramblerbit-wise      84 x 14208b                                                                                                                                                                                                                                                  interleaver   84 x 16,384b                                                                                                   (1,193,472b)                                                                        (1,376256b)
                                                                                                   3552b   ENC_DEC_2   4096b       Intra block                          block                                                                   andDe-interleaver                                                          Interleaver_1    8192b                                                                                                           Codec                        3552b   ENC_DEC_3   4096b    Size = 172032b                      Inter                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  800GBASE-LR/ER

                                                                                                84 x DP-16QAM


•  The oFEC block includes a scrambler which is reset at the beginning every 580 x 2056b rows of information bits.
•  The oFEC block is organized as 4 oFEC encode/decoders (ENC_DEC_[0..3]) followed by two Intra block interleavers
   (Intra_block [0..1]) and an inter-block interleaver. These functions operate in parallel to produce an oFEC codeword.
•  A codeword is a semi-infinite set of bits organized in a matrix with a semi-infinite number of rows and N columns
   (N=128).
•  84 oFEC codec blocks are ratio locked and aligned to the media-side DSP super frame.
•  The interleaver structure is organized as an (84,8) array of 16b x 16b square blocks and contains two mechanisms:
•  An intra-block interleaver (170,032b) reorders the bits in each 16b x 16b square block to ensure that the bits in each
  row and column of a square block at the encoder output are remapped uniformly in the square block for transmission.
•  An inter-block interleaver ensures that nearby symbols on the link contain bits that are widely separated from the
   encoder output.
•  The oFEC codec block consumes 1,193,472b and produces 1,376,256b of data and parity, (128/111) expansion ratio
                                                                                                                                      17

## Page 18

PMA – 16QAM Symbol Mapping

The input bits of the symbol mapper are denoted by 𝑐𝑐𝑘𝑘
(k=0…1376255). The symbol mapper shall receive 8-bit blocks
                                                                                                                                                              (𝑐𝑐8𝑖𝑖,𝑐𝑐8𝑖𝑖+2, 𝑐𝑐8𝑖𝑖+4, 𝑐𝑐8𝑖𝑖+6) or (𝑐𝑐8𝑖𝑖+1,𝑐𝑐8𝑖𝑖+3, 𝑐𝑐8𝑖𝑖+5, 𝑐𝑐8𝑖𝑖+7)               I     Qfrom each interleaver in time order in a round-robin fashion.
                                                                                                                                           (0,0,0,0)                              -3        -3
                                                                                                                                           (0,0,0,1)                              -3        -1The symbol mapper shall map the input bits 𝑐𝑐𝑘𝑘(k=0…1376255)
to DP-16QAM symbols denoted 𝑠𝑠𝑖𝑖(i=0…172031), where,                                               (0,0,1,0)                              -3      +3                                                                                                                                           (0,0,1,1)                              -3      +1
•    (𝑐𝑐8𝑖𝑖,𝑐𝑐8𝑖𝑖+2) shall map to the in-phase (I) component of the X-                                   (0,1,0,0)                              -1        -3                                                                                                                                           (0,1,0,1)                              -1        -1
    polarization of 𝑠𝑠𝑖𝑖                                                                                                         (0,1,1,0)                              -1      +3
•   (𝑐𝑐8𝑖𝑖+4,𝑐𝑐8𝑖𝑖+6) shall map to the quadrature-phase (Q)                                                (0,1,1,1)                              -1      +1                                                                                                                                           (1,0,0,0)                        +3        -3
   component of the X-polarization of 𝑠𝑠𝑖𝑖                                                                        (1,0,0,1)                        +3        -1
•   (𝑐𝑐8𝑖𝑖+1,𝑐𝑐8𝑖𝑖+3) shall map to the in-phase (I) component of the                                   (1,0,1,0)                        +3      +3                                                                                                                                           (1,0,1,1)                        +3      +1
    Y-polarization of 𝑠𝑠𝑖𝑖                                                                                                      (1,1,0,0)                        +1        -3
•   (𝑐𝑐8𝑖𝑖+5,𝑐𝑐8𝑖𝑖+7) shall map to the quadrature-phase (Q)                                                (1,1,0,1)                        +1        -1                                                                                                                                           (1,1,1,0)                        +1      +3
   component of the Y-polarization of 𝑠𝑠𝑖𝑖                                                                        (1,1,1,1)                        +1      +1
In each signaling dimension (XI/XQ/YI/YQ), the mapping from
binary label to relative symbol amplitude shall be:
         0,0 →−3,     0,1 →−1,     1,1 →+1,
         1,0 →+3


                                                                                                                                       18

## Page 19

PMA – DSP frame format

                                           DSP Super-Frame (175,104 symbols)

                                                                                                           • DSP frame format:
                            …           …                     …                     …                 • 175,104 DP-16QAM symbols
                                                                                                           • 24 x DSP sub-frames
                                                                                                           • Each sub-frame is 7296 symbols
                      DSP sub-frame #0      DSP sub-frame #1                                           DSP sub-frame #23
                         7296 symbols          7296 symbols                                                7296 symbols

                                    FAW: Super-Frame Alignment Word (22 symbols)
                                     RES: Reserved for future use (74 symbols)
                                       PS: Pilot symbol (every 64 symbols, 2736 symbols per super-frame)
                                         TS: Training symbol (24*11 symbols, the first TS is shared as a PS)
                                       Information, parity and padding symbols

Pilot symbols shall be inserted every 64 symbols, starting with the first symbol of each DSP super-frame. The first 11 symbols of each DSP
sub-frame can also be used for training (e.g, frame acquisition). The first symbol of the Training Sequence (TS) is a Pilot Symbol (PS).
•  Every DSP subframe has the same structure based on a fixed TS with the first symbol processed as a pilot.
•  The TS includes 11 QPSK symbols in each polarization. The TS is different between X and Y polarizations.
•  The PS sequence includes (1+113) QPSK symbols based on PRBS. The first TS symbol is also the first symbol of the PS sequence
The first DSP sub-frame includes a 22 symbol Frame Alignment Word (FAW) used to align the 84 OFEC Code block frame.
•  22 symbols used as the Super Frame Alignment Word (FAW). The FAW is different between X and Y polarizations
•  74 symbols are reserved for future use. The symbols should be randomized to avoid strong tones
                                                                                                                                       19

## Page 20

PMA – FAW/Training Sequence (TS)

•  The FAW sequence at the beginning of each DSP super-frame shall match the sequence in the table
   below.
•  The TS sequence shall match the sequence in the table below:


                    Index  FAW X  FAW Y   Index  FAW X  FAW Y                                         Index  Training  Training
                                                                                                  X       Y                  1        3-3j      3+3j     12       3-3j      -3+3j
                                                                                                     1*     -3+3j      -3-3j                  2       3+3j      -3+3j    13       -3-3j      -3+3j
                                                                                                    2      3+3j       -3-3j                  3       3+3j       -3-3j     14       -3-3j     3+3j
                                                                                                    3       -3+3j      3-3j                  4       3+3j      -3+3j    15      -3+3j      -3-3j
                                                                                                    4      3+3j      -3+3j                  5        3-3j       3-3j     16      3+3j      3+3j
                                                                                                    5       -3-3j      -3+3j                  6        3-3j      3+3j     17       -3-3j      -3-3j
                                                                                                    6      3+3j      3+3j                  7         -3-3j      3-3j     18       3-3j      -3+3j
                                                                                                    7       -3-3j       -3-3j                  8       3+3j      3-3j     19      -3+3j     3-3j
                                                                                                    8       -3-3j      -3+3j                  9         -3-3j      -3-3j     20      3+3j       -3-3j
                                                                                                    9      3+3j       3-3j                  10       -3+3j     3-3j     21       -3-3j      3-3j
                                                                                                    10      3-3j      3+3j                  11       -3+3j     3+3j     22      -3+3j     -3+3j
                                                                                                    11      3-3j       3-3j
              FAW sequence                               TS sequence

                                                                                                                                     20

## Page 21

PMA - Pilot Sequence (PS)
                                                                                                                                                Index    Pilot X    Pilot Y  Index    Pilot X    Pilot Y  Index    Pilot X    Pilot Y  Index    Pilot X    Pilot Y
                                                                                                                               1       -3+3j     -3-3j   30      3-3j      -3+3j   59      3-3j      -3+3j   88      -3+3j     -3-3jA pilot sequence, formed from the outer symbols of the DP-16QAM
constellation,  is inserted every 64 symbols in each DSP frame. The pilot             23       3+3j-3-3j      3-3j-3-3j   3132      3+3j3-3j      3+3j3+3j   6061      3-3j-3-3j     -3+3j-3-3j   8990      3+3j3-3j      3+3j3+3j
sequence is a fixed 114 symbol sequence formed from a PRBS10                         4        3-3j      -3+3j   33      -3+3j     -3-3j   62      3+3j      -3-3j   91      3-3j      3-3j
                                                                                                                               5       3+3j      -3-3j   34       -3-3j     -3+3j   63      3-3j      3+3j   92       -3-3j     3+3jsequence mapped to DP-QPSK with different seeds for the X/Y
polarizations                                                                                                           6       -3+3j    3+3j   35      3-3j      -3+3j   64       -3-3j      -3-3j   93      -3+3j    3+3j                                                                                                                               7        3-3j      3+3j   36      -3+3j     -3-3j   65      3+3j      -3+3j   94      -3+3j     -3-3j
                                                                                                                               8       3+3j      -3+3j   37       -3-3j     3+3j   66      3+3j      -3+3j   95      -3+3j    3+3j     •   Seeds are selected so that the pilot and training sequence
        combined are DC balanced                                                                     910       -3-3j-3-3j      -3-3j-3-3j   3839       -3-3j-3+3j     3+3j3-3j    6768      3+3j-3-3j     -3+3j3+3j   9697       -3-3j-3-3j     -3+3j-3-3j
     •   Seeds are selected so that the first symbol in the training                     11      3+3j      3-3j    40       -3-3j     -3+3j   69       -3-3j     -3+3j   98      -3+3j     3-3j
                                                                                                                              12       -3-3j      3-3j    41      -3+3j     3-3j    70      3+3j     3+3j   99      -3+3j     3-3j        sequence is also the first symbol in the pilot sequence
     •  The seed is reset at the start of every DSP sub-frame                            1314      3+3j-3-3j      3-3j-3-3j   4243       -3-3j-3-3j      -3-3j-3-3j   7172      3+3j3-3j      3+3j3+3j    100101     -3+3j3-3j      3-3j3+3j
                                                                                                                              15      -3+3j     -3-3j   44      3+3j      -3+3j   73      3-3j      -3+3j   102     -3+3j     -3+3j
                                                                                                                              16       -3-3j      3-3j    45      3+3j      3-3j    74      3+3j     3+3j    103     -3+3j     -3-3j
                                      2x114=228 bits are                                                     17      -3+3j     3-3j    46       -3-3j     -3+3j   75      3-3j       -3-3j   104     3-3j       -3-3j           PRBS10                                                                                                       18      -3+3j    3+3j   47      3+3j      -3-3j   76      3-3j       -3-3j   105     -3+3j     -3+3j                                  mapped to outer
       with seed = 0x34E                                                                                                 19       -3-3j      -3-3j   48      3+3j      -3+3j   77      3+3j      3-3j    106     -3-3j     3+3j                                              constellation points
                                                                                                                              20      -3+3j     3-3j    49      -3+3j     3-3j    78      -3+3j     -3+3j   107     3-3j       -3-3j
                                                                                                                              21      3-3j      3+3j   50      3-3j      3+3j   79      3+3j      -3+3j   108     3+3j      3-3j
                                      2x114=228 bits are                                                     22      3-3j       -3-3j   51      -3+3j     3-3j    80      -3+3j    3+3j    109     -3+3j     3-3j
           PRBS10                                                                                                       23      3-3j      3-3j    52      3-3j       -3-3j   81      3+3j      3-3j    110     -3-3j     -3+3j                                  mapped to outer       with seed = 0x084                                              constellation points                                                    24      3-3j      -3+3j   53      -3+3j     3+3j   82      -3+3j    3+3j    111     3-3j       -3-3j
                                                                                                                              25      3-3j      -3+3j   54      3-3j      -3+3j   83      3-3j      -3+3j   112     -3-3j      3-3j
                                                                                                                              26      3+3j      3-3j    55      3-3j      3-3j    84      -3+3j    3+3j    113     3+3j      3-3j
    Generator polynomial          Seed X                       Seed Y                                                  27      3+3j      3-3j    56      3+3j      -3-3j   85       -3-3j      3-3j    114     3+3j      -3+3j
                                                                                                                              28      -3+3j     -3+3j   57       -3-3j     3+3j   86       -3-3j      3-3j
          𝑥𝑥10 + 𝑥𝑥7 + 𝑥𝑥3 + 𝑥𝑥+ 1      0x34E                        0x084                                                  29       -3-3j      -3-3j   58      -3+3j     3+3j   87      3-3j      3+3j
                                                                                                                                      21

## Page 22

PMA – 16QAM Symbol mapping to physical lanes


  X and Y indicate a pair of mutually orthogonal
  polarizations of any orientation and I and Q are
  mutually orthogonal phase channels in each                 Mapping      X:Y          I,Q           Notes
  polarization. The four data path channels are                                                                                   [0,x]        X:Y  therefore labeled XI, XQ, YI, and YQ.                                                                        Polarization cannot
                                                                                   [1,x]        Y:X                 be interleaved
  All coherent channel mappings are allowed for the                   [x,0]                     I,Q:I,Q                                                                                    Same across
  TX signal. The Rx should work in all cases because                                                                                                                       Polarizations                                                                                   [x,1]                    Q,I:Q,I
  the Rx can unambiguously identify the signals                                                                                   [x,2]                    I,Q:Q,I          Flip across
  polarization and phase, based on the FAW.                                                                                   [x,3]                     Q,I:I,Q        Polarizations

  The Tx mapping is specified by two designations:
  [X:Y ; I,Q] where a “:” is used to separate X &Y, a “,”
   is used to separate I & Q.





                                                                                                                                     22

## Page 23

Data rates overview





                                                                                                                                                                                          10773/10752                                          64/63

                                                                   oFEC Coder       DP-16QAM: 1376256b
   000                                                                                                                                                                                                         118                                                                                                   3552   ENC0     4096                                                                                                                             oFEC Interleaver                                                     172 032          Insert        172 368                   175 104                                                                                                                                                                                                       FAW/TS/RES                                                                                                                                                                                                                                                                                                       Insert Pilots                                                           Information                                                                                                                                                                Size = 172032b   000                                    800G                                                                                                                                                                                                       Symbols                                                                                                                                                                                                                                   Symbols                                                                                                   3552   ENC1     4096                                                                                                                                                                                                                                                             Symbols   X pol    161                                                                                                                                                                              Gray Map                                                                                                                                                                                                                     Symbols                                          AM/EOH/BOH                                                                                                                                                                                                                               Polarization                                                                                   Scrambler       14208         bit/sGMII                                                                                                                                    Scrambler                                                                                                                                                                     and                                                       +Payload                                                                                                                                                        16384                                                                                                                                                                                                                               Distribution   000                                                                                                       Transcode                                                                                                   3552                                                                                                   ENC0                                                                                                                   4096                                                                                                                                                                                                        Interleave                                                 +CRC32                                                                                                                                                                                                                                                                                                                                                                                                                                                                              Sym/Sec819                                                                                                                                                                                                                                                                        Insert                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             InterblockInterleaver                                                                                                                             oFEC                                                                                                                                                               Interleaver                                                                                                                                                                                             172 032                                                                                                                                                                                                                       172 368                                                                                                                                   Encode/Decode                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               DP-16QAM                                                                                                                                                                                                                                                                                                       Insert Pilots                                                    +pad                                                                                                                                                                                                       FAW/TS/RES                                                                                                                                                                                                                                                175 104   Y pol                                                                                                                                                                                                                                                             Symbols                                                                                                                                                                Size =                                                                                                                                172032b                                                                                                                                                                                                       Symbols                                                                                                                                                                                                                                   Symbols   800                                                                                                   ENC1                                                                                                   3552                                                                                                                   4096                                                                                                                                                                                                                     Symbols                                                                                                                                                                                                         677
                 825 000 000 000   803 125 000 000             805 366 084 081                               84x DP-16QAM
                              bit/s                 bit/s                               bit/s                                                                                     928 710 439 301                                                         945 294 557 415
                                                                                                                                                                                     b/sec                                                                            b/sec



          GMII                    64/66               Transcode         AM/EOH/BOH       CRC32+ PAD         OFEC          FAW + TS + RES            PS          16QAM symbol rate

    800 000 000 000        825 000 000 000        803 125 000 000       804 696 673 190      805 366 084 081      928 710 439 301          930 524 329 956          945 294 557 415        118 161 819 677


 800GBASE-LR1/ER1 = DP-16QAM @ 118.161819677 GSym/Sec
 For reference, 800ZR = DP-16QAM @ 118.203350603 GSym/Sec with the difference attributed to synchronously
 mapped datapath vs. GMP mapped datapath





                                                                                                                                      23

## Page 24

Summary

• A complete PCS and PMA baseline proposal is provided for a single lambda coherent
  solution based on oFEC , that supports both 800GBASE-LR1 and 800GBASE-ER1 PHYs.
• The proposal provides a common and interoperable oFEC based solution for
  800GBASE-LR1 and 800GBASE-ER1 (and a potential future 800GBASE-ZR1)
• This proposal leverages well-understood technology (oFEC), broad industry
  investment (800ZR/ZR+) and meets all the requirements for 800GBASE-LR1 and
  800GBASE-ER1
• The proposal also builds upon the ongoing efforts in 802.3cw to define an 802.3 PHY
  documentation structure to support a coherent optical interface
• Recommend adopt as logic baseline for 800GBASE-LR1 and 800GBASE-ER1





                                                                                                                                     24

## Page 25

Thanks





                                                                                     25

# FEC baseline proposal for 200Gb/s per Lane IM-DD Optical PMD

## Page 1

FEC baseline proposal for 200Gb/s per Lane IM-DD
                  Optical PMDs

                  Co-Authors:

               Lenin Patra, Marvell
            Arash Farhood, Marvell
           Rajesh Radhamohan, Cisco
                Will Bliss, Broadcom
            Sridhar Ramesh, Maxlinear
           Dave Cassan, Alphawave

## Page 2

Supporters list:
                                                            Kohichi Tamura, Cig   Ali A. (Reza) Eftekhar, Amazon
                                                            Chris Cole, Quintessent Inc.
  Alex Levin, Microsoft
                                                            Atul Srivastava, NEL
  Rob Stone, Meta
                                                            Chris Doerr, Aloe Semiconductor  Gary Nicholl, Cisco
                                                             Ali Ghiasi, Ghiasi Quantum  Brian Welch, Cisco
                                                            Vasu Parthasarathy, Broadcom
  Scott Schube, Intel
                                                            Tony Chan Carusone, Alphawave
  Maxim Kuschnerov, Huawei
                                                            Jamal Riani, Marvell  Masoud Barakatain, Huawei
                                                            Chungjue Chen, Broadcom  Kechao Huang, Huawei
                                                            Henry Wong, Alphawave  Dirk Lutz, Eoptolink
                                                            Drew Guckenberger, Maxlinear
   K.T. Tsai, Molex
                                                            Kishore Kota, Marvell
  Vipul Bhatt, Coherent
                                                            Kapil Shrikhande, Marvell  Roberto Rodes, Coherent
                                                            Rich Melitz, Samtec  Frank Chang, Source Photonics
                                                            Samuel Kocsis, Amphenol
  Marek Tlalka, Macom
                                                            Mark Kimber, Semtech





                                                                                                                                            2

## Page 3

Introduction

 This presentation consists of a proposal for the FEC scheme for the
 following PMDs:


       FEC Approach                      PMDs

        RS( 544,514) based                      800GBASE-DR4, 800GBASE-DR4-2
                                             400GBASE-DR2, 400GBASE-DR2-2*
                                             200GBASE-DR1, 200GBASE-FR1



        RS(544,514) + Hamming (128,120) based    800GBASE-FR4


   Proposal is consistent with the adopted P802.3dj architecture: gustlin_3df_01a_220517.pdf



                                                                                 * If objective adopted

                                                                   IEEE P802.3dj Task Force, March 2023                                                   3

## Page 4

Culmination of past contributions for DR & FR link segments



•  January 2023 baseline proposal for Inner FEC for FR4: https://www.ieee802.org/3/dj/public/23_01/23_0206/farhood_3dj_01a_230206.pdf

•  AUI BER trade off for Inner code FEC study: https://www.ieee802.org/3/df/public/22_11/farhood_3df_01_2211.pdf

•  January Proposal for DR4 mode: https://www.ieee802.org/3/dj/public/23_01/23_0206/welch_3dj_01a_230206.pdf

• A case for Concatenated code :https://www.ieee802.org/3/dj/public/23_03/parthasarathy_3dj_01_2303.pdf

Other supporting presentation:
•  https://www.ieee802.org/3/df/public/22_07/patra_3df_01a_2207.pdf
•  https://www.ieee802.org/3/df/public/22_05/22_0517/bliss_3df_01a_220517.pdf
•  https://www.ieee802.org/3/df/public/22_02/welch_3df_02a_220222.pdf
•  https://www.ieee802.org/3/df/public/22_03/welch_3df_01a_220315.pdf
•  https://www.ieee802.org/3/df/public/22_05/22_0602/welch_3df_01b_220602.pdf
•  https://www.ieee802.org/3/df/public/22_07/bernier_3df_01_2207.pdf
•  https://www.ieee802.org/3/df/public/22_10/22_1005/simms_3df_01_221005.pdf
•  https://www.ieee802.org/3/df/public/22_10/22_1011/welch_3df_01a_221011.pdf
•  https://www.ieee802.org/3/df/public/22_10/22_1011/ingham_3df_01_221011.pdf
•  https://www.ieee802.org/3/df/public/22_11/lu_3df_01a_2211.pdf
•  https://www.ieee802.org/3/dj/public/23_01/23_0206/li_3dj_01a_230206.pdf
•  https://www.ieee802.org/3/dj/public/23_01/23_0206/li_3dj_01a_23020 6.pdf
•  https://www.ieee802.org/3/df/public/22_10/22_1005/bliss_3df_01_220929.pdf
•  https://www.ieee802.org/3/df/public/22_11/huang_3df_01a_2211.pdf
•  https://www.ieee802.org/3/df/public/22_11/he_3df_01_2211.pdf





                                                                        IEEE P802.3dj Task Force, March 2023                                                   4

## Page 5

Adopted logic architecture for reference





                                                                gustlin_3df_01a_220517.pdf


                                                                    IEEE P802.3dj Task Force, March 2023                                                   5

## Page 6

This proposal:                                                            Per:
                                                                        brown_3dj_optx_adhoc_01a_230222.pdf
                                                                            gustlin_3dj_optx_adhoc_01a_230222.

                                                                         Both approaches support segmentation
                                                                                     of the KP4 FEC using extender sublayer, if
                                                                          needed.




                                                      RS544                                               RS544                  Existing Clause 172


                                                                              200G/lane: Based on New symbol mux
                                                                                                                         Inner code(128,120)         PMA as proposed by :
                                                                                 https://www.ieee802.org/3/dj/public/2
                                                                            3_03/ran_3dj_01_2303.pdf



gustlin_3df_01a_220517.pdf                                          RS(544,514) +
                               RS(544,514)                                           This presentation provides a
                                                                  Inner code
                               based                                             baseline proposal for these two                                                               (128,120) based
                                                               new sublayers
                                                     IEEE P802.3dj Task Force, March 2023                                                                   6

## Page 7

Adopted architecture for inner code FEC


                     MAC                                   • The following presentation describes
                       RS
                                                 a new FEC sublayer to be used in conjunction with
                                                            MII
                                               800GBASE-FR4 PMDs        PCS                        DTE XS
        PMA                        PMA                   •  It is compatible with the Type 2 FEC schemes as
                 AUI                                     AUI                                                                                                                                                                                                                                                                      extender        described in brown_3dj_optx_adhoc_01a_230222
                                   PMA                 MII
                                                                 •  It is compatible with the PCS and PMA defined for                                   PHY XS
        PMA                                                            MII            800 Gb/s Ethernet
                                    PCS                   • Although, the diagram shows only one AUI per
         FEC                          FEC                   direction, it is understood there may be up to two
                                                   AUIs per direction.
        PMA                        PMA


        PMD                       PMD

              MDI                              MDI
         MEDIUM                      MEDIUM

     Type 2 scheme                  Type 2 + MII extender



                                                                    IEEE P802.3dj Task Force, March 2023                                                   7

## Page 8

Functionality of FEC sublayer block diagram

                                                     BASE-R PMA

      FEC:IS_UNITDATA_0.request    ...   FEC:IS_UNITDATA_(p−1).request     FEC:IS_SIGNAL.indication  FEC:IS_UNITDATA_0.indication  ...     FEC:IS_UNITDATA_(p−1).indication

            Convolutional             ...          Convolutional                                    Convolutional             ...          Convolutional
               interleaver                             interleaver       FEC service                       de-interleaver                         de-interleaver
                                                                                                 interface

             Circular shift             ...            Circular shift                                           Inv. circular shift           ...           Inv. circular shift


          Hamming                    Hamming                              Hamming                    Hamming sublayer                                        ...                                                                                                      ...             encoder                         encoder                                     decoder                         decoder
FEC

               Hamming interleaver, pad insertion                                        Pad removal, Hamming de-interleaver


                                                                             Signal                   Frame                Frame                                                                                                                                                    ...                                                                                indication logic               synchronization           synchronization


         PMA:IS_UNITDATA_0.request          PMA:IS_UNITDATA_(p−1).request      PMA:IS_SIGNAL_0.indication        PMA:IS_UNITDATA_0.indication      PMA:IS_UNITDATA_(p−1).indication


                                                          PMA service
            PAM4 encode      ...    PAM4 encode                interface                    PAM4 decode         PAM4 decode                                                                                                                                                    ...
PMA
                  Signal driver       ...      Signal driver          PMDinterfaceservice                           Equalizer, CDR     ...    Equalizer, CDR

      PMD:IS_UNITDATA_0.request       ...   PMD:IS_UNITDATA_(q−1).request      PMD:IS_SIGNAL.indication    PMD:IS_UNITDATA_0.indication      ...     PMD:IS_UNITDATA_(q−1).indication

                                                PMD

                                                                    IEEE P802.3dj Task Force, March 2023                                                   8

## Page 9

Transmit path

                                                                        • Encode p PCS lanes into q physical
                  BASE-R PMA                                     lanes
                                                                        •  All the encoding is done per PCS lane
FEC:IS_UNITDATA_0.request      ...    FEC:IS_UNITDATA_(p-1).request                      • Circular Shift block maximizes the
                                                              distance in Bauds between
       Convolutional             ...          Convolutional                         transmitted PAM4 symbols from two
         interleaver                             interleaver
                                                                   different RS symbols in the same
                                                           RS(544,514) FEC
        Circular shift             ...            Circular shift
                                                                        • Circular shift, Hamming Encoder,
                                               Hamming Interleaver and padding
      Hamming                    Hamming                             functionality are provided in details in        encoder                          encoder
                                                          the subsequent slides

           Hamming interleaver, pad insertion

PMA:IS_UNITDATA_0.request       ...    PMA:IS_UNITDATA_(q-1).request

                   PMA


                  PMD
                                                                     IEEE P802.3dj Task Force, March 2023                                                   9

## Page 10

BASE-R PMA Receive path

                                                                                                      FEC:IS_UNITDATA_0.indication             FEC:IS_UNITDATA_(p-1).indication

• Decode q physical lanes into p PCS lanes                                      Convolutional                       Convolutional
                                                                                                           de-interleaver                        de-interleaver
•  All the decoding is done per PCS lane

                                                                                                  Inverse Circular            ...         Inverse Circular• Frame synchronization can be done based
                                                                                                                        Shift                                     Shift
  on the padding frames as described in the
  padding sections – in Appendix A
                                                                             Hamming                    Hamming
                                                                                                                                                        ...                                                                                            decoder                          decoder



                                                                                         Padding Frame removal & Hamming de-interleaver


                                                                                         Frame              Frame                                                                                                                                                        ...                                                                                                          synchronization        synchronization

                                                                                                      PMA:IS_UNITDATA_0.indication    ...    PMA:IS_UNITDATA_(q-1).indication

                                                                               PMA




                                                                             PMD


                                                                      IEEE P802.3dj Task Force, March 2023                                                  10

## Page 11

Detailed representation of Transmit Datapath with Inner code (128,120) and padding


                             Convolutional           Circular Shift          Inner
           PCSL 0
                                 Interleaver           of 10b symbols       Code                                                                                          DC balanced PAD
                                                                       Hamming                                                                                                               Generator
                             Convolutional           Circular Shift          Inner          Codeword     muxed       PCSL 1                                 Interleaver           of 10b symbols       Code            Interleaver                 Incoming
    host
       traffic symbol-                                                                                                             To Line                                                                               Round-Robin 2b                              Data rate
                                                                              from each PCSL                             226.875Gb/s
                             Convolutional           Circular Shift          Inner
           PCSL 7
                                 Interleaver           of 10b symbols       Code

  Convolutional Interleaving (CI): To form Hamming payload as 12x10b KP4 symbols
   Circular shift: To enable a simple 2-bit MUXing for the Hamming Interleaver
  Hamming Encoder: Appends 8b parity to 120b payload
  Hamming Codeword Interleaver: 8-ways Hamming Interleaving is proposed
   •  The 8 ENC outputs are aligned with respect to Hamming codeword boundaries
   •  The 8 ENC@25G codewords are round-robin inter-leaved, in units of 2b per FECL
  Padding bits:
   •  Padding Symbol: 384 bits ( 3x128bits) being inserted after every 3264 hamming codewords on TX
   • On RX: Padding bits needs to be removed before any processing happens
                                                                      IEEE P802.3dj Task Force, March 2023                     11                 1111

## Page 12

Detailed representation of Receiver Datapath with Inner code (128,120) and padding



                                                                  Inner Code (128,120)             Inverse            Convolutional
                                                                Decoder                  Circular Shift          De-Interleaver



                                                                  Inner Code (128,120)             Inverse            Convolutional
                                                                Decoder                  Circular Shift          De-Interleaver
                          3*128=384 pad
           FS Lock                             De interleave
                                     bits removal
                                              hamming
                                                 codewords
                                           among PCSL                                                                                                                                                 .
                                                                                                                                                 .
                                                                  Inner Code (128,120) .            Inverse            Convolutional
                                                                Decoder                  Circular Shift          De-Interleaver


    •  FS Lock: 6 bytes out of 384 pad bits can be used for frame synchronization ( i.e. similar to 400G PCS
    AM scheme which offers DC balance & hardware reusability)
    •  See Appendix A for an example





                                                                      IEEE P802.3dj Task Force, March 2023                     12                           12

## Page 13

Inner code (128,120) based on Hamming (68,60)





          •  60b Hamming payload is formed by XOR of bits in 2bx60 input
                •  As an example refer to scheme :
                  https://www.ieee802.org/3/df/public/22_10/22_1005/bliss_3df_01_220929.pdf
          •  Same rate as extended hamming code (128/120) and block length of 128b
          •   Input is aligned with incoming 12 x 10b RS symbols from Host
          •  1b per payload PAM4 UI, 2b per parity PAM4 UI
                 •   Benefits of smaller area due to reduction in logic for syndrome/parity calculation



                                                                   IEEE P802.3dj Task Force, March 2023                                                  13

## Page 14

Insertion of padding bits to make the line rate a multiple of 156.25MHz reference clock
 frequency


                  Interleaved   Interleaved
                                                            Interleaved
               Hamming    Hamming
                                              Hamming           Framing
               Codeword   Codeword
                                              Codeword #3264      Sequence
                   #1          #2


                  128b       128b                   128b     FS            128b       128b



                                                        PAD1 (128b)    PAD2      PAD3

                                          3264*128+384 = 418,176 bits

• Padding Symbol: 384 bits ( 3x128bits) being inserted after every 3264 hamming codewords on TX
       • Inner Code (128,120) baud rate without padding 113.3333GBaud
       • Inner code (128,120) baud rate with padding 113.4375GBaud – i.e., an integer multiple of 156.25M*726
• On RX: Padding bits needs to be removed before any processing happens
• The DC balanced pad bits includes Framing Sequence (FS) to help identifying the location of the pad bits as well as
  the boundary and the order of each inner code (128,120). For the rest of the contents of the 3*128=384 pad bits,
  please refer to appendix A of this presentation



                                                                      IEEE P802.3dj Task Force, March 2023                     14                           14

## Page 15

RS(544,514) +Inner Code (128,120): Convolutional Interleaver

•  Convolutional Interleaver (CI) implementation guarantees that the 12x10 bit payload of the Hamming
   encoder comes from 12 distinct RS codewords
     •   It also helps with randomly breaking up burst errors and make the concatenated code operates closer to
     AWGN limit





    8 parity bits are computed over 12 (10b) RS Symbols, each RS symbol from distinct codewords





                                                                      IEEE P802.3dj Task Force, March 2023                                                  15

## Page 16

Parameterized view of per-lane Convolutional Interleaver

•  Convolutional Interleaver is defined per FECL lane
•  Parameters for the per-lane Convolutional Interleaver
      • W: Number of KP4 RS codewords in each “word”
      •  P: Number of sub-lanes of interleaver
      •  D: Number of “word” delays
      •  k : Time index
      •  in[k]: Input “word” at time index k
      •  out[k]: Output “word” at time index k



                                                                in[P*k]                                                    out[P*k]=in[P*(k-(P-1)*D))]
                                      (P-1)*D                                                                                     W-symbol words from P sub-lanes
W-symbol words at interleaver input
                                                                                                    are round-robin multiplexed to
are round-robin distributed to P sub-                          ⋮                                         interleaver output
lanes
                                                                in[P*k+(P-3)]                                              out[P*k+(P-3)]=in[P*(k-2D)+(P-2)]
                                2*D


                                                                in[P*k+(P-2)]                                              out[P*k+(P-2)]=in[P*(k-D)+(P-2)]
                             D


                                                                in[P*k+(P-1)]                                             out[P*k+(P-1)] = in[P*k+(P-1)]

                                                                      IEEE P802.3dj Task Force, March 2023                     16                           16

## Page 17

Illustration : 800G/400G mode (2 way interleaved) Convolutional Interleaver

  •  20b (FEC_A,FEC_B) symbols represented by A[m]
        •  Delay lines operate on 20b symbols
  •  544/16=34
         •  A[m] and A[m-n] are guaranteed to come from distinct RS codewords if n>=34
  •  6 “branches” of CI due to 6-way interleaving of (FEC_A,FEC_B) symbols in Hamming payload
         •  Hamming payload is (A[6k-180],A[6k-143],A[6k-106],A[6k-69],A[6k-32],A[6k+5])





                    Translating this to Parametrized CI will result in W = 2, P = 6, D = 6


                                                                   IEEE P802.3dj Task Force, March 2023                                                  17

## Page 18

Illustration: 800G mode (4 way interleaved) Convolutional Interleaver

   • 40b (FEC_A,FEC_B, FEC_A,FEC_B) symbols represented by A[m]
         • Delay lines operate on 40b symbols
    •  Total Latency (CI+CDI): 36x40=1440b @ 25G





                  Translating this to Parametrized CI will result in W = 4, P = 3, D = 6



                                                                                                                                         18                                                                   IEEE P802.3dj Task Force, March 2023

## Page 19

Illustration: 200G (2 way interleaved) Convolutional Interleaver

    • 20b (FEC_A,FEC_B) symbols represented by A[m]
           • Delay line operates in 20b symbols
    • 544/8=68
           • A[m] and A[m-n] are guaranteed to come from distinct RS codewords if n>=68
    • 6 “branches” of CI due to 6-way interleaving of (FEC_A,FEC_B) symbols in Hamming payload
           • Hamming payload is (A[6k-360],A[6k-287],A[6k-214],A[6k-141],A[6k-68],A[6k+5])





                 Translating this to Parametrized CI will result in W = 2, P = 6, D = 12

                                                                                                                                         19                                                                   IEEE P802.3dj Task Force, March 2023

## Page 20

Functionality of the circular shift block

•   Circular Shift block can be
   simply   visualized   as  a      A  B  C D  E  F G H    I   J  K  L       Circular Shift                                    Inner                                                                                                                   of D[0]                                Code
   simple rewiring of the 10b                                                                                      Hamming
                                                   A  B  C D  E  F G H    I   J  K  L                                                                                                                            Circular Shift                                    Inner            Interl.                                                                                                                                                              2b   RS  symbols  (120b  input                                                                                                                   of D[1]                                Code        Round-               . . .                                                                                             .
                                                                                                                                                      .                            Robin 2b   bus)  to  the  Inner  code                             .                                                                                        D=[0,3,6,9,1,4,7,10]x10b                                   from each            dmin(D)                                                                                                                                                      .                                                                                                                                                                                     VL.   (128,120) block                                                      .
                                                                                                                                                      .
                                                   A  B  C D  E  F G H    I   J  K  L      Circular Shift                                    Inner
•   It maximizes the distance in                                                      of D[7]   A                           Code
   Bauds between transmitted                                                       A                                                                                                           A
                                                                                                                  A  PAM4 symbols from two
                                                                                               A
   different RS symbols in the                                                                                                      A
                                                                                                             A  same KP FEC codeword
                                                                                                                    A

•  Concept  is very similar to      See the Burst Error tolerance presentation : https://www.ieee802.org/3/dj/public/23_03/riani_3dj_01_2303.pdf
   the  200G  AUI  symbol
   muxing scheme to improve
   the burst error tolerance


                                                                          IEEE P802.3dj Task Force, March 2023                     20                           20

## Page 21

Illustration of bit-flows with 8 ways Hamming Interleaver and padding block towards line side





Visualization of bit-flows from
Hamming Encoder Hamming
Interleaver padding blocks in
200G mode





Corresponding bits flows in
800G mode towards line side





                                                                         IEEE P802.3dj Task Force, March 2023                                                  21
                                                                         IEEE P802.3dj Task Force, March 2023                                                            21

## Page 22

Hamming encoder generation matrix





                                                                                                                         •  Hamming                                             •   SFEC(128,120): P120 matrix
                                                                                                          (68,60)                                            •   This p120 matrix is simply
                                       twice the replication of P60                                                 •  P60 matrix
                                        matrix





                                                       IEEE P802.3dj Task Force, March 2023                                                               22

## Page 23

PMA functions

                                                  FEC


   PMA:IS_UNITDATA_0.request          PMA:IS_UNITDATA_(p−1).request      PMA:IS_SIGNAL_0.indication        PMA:IS_UNITDATA_0.indication      PMA:IS_UNITDATA_(p−1).indication

        PAM4 encode      ...    PAM4 encode                                PAM4 decode         PAM4 decode                                                                                                                                             ...

             Signal driver       ...      Signal driver                                                 Equalizer, CDR     ...    Equalizer, CDR

PMD:IS_UNITDATA_0.request       ...   PMD:IS_UNITDATA_(q−1).request      PMD:IS_SIGNAL.indication    PMD:IS_UNITDATA_0.indication      ...     PMD:IS_UNITDATA_(q−1).indication

                                            PMD

• PAM4 encode
       • Maps pairs of bits to Gray-coded PAM4 symbols as defined in 120.5.7.1.
•  Equalizer, CDR
       •  Generates an estimate of the Gray-coded PAM4 symbol received from the PMD service interface
       and a measure of the quality (or reliability) of the estimate.
       • The quality of the estimate is used by the Hamming decoder in the FEC sublayer
• PAM4 decode
       • Maps estimate of the Gray-coded PAM4 symbol to a pair of bits as defined in 120.5.7.1.
       • The bits, and the corresponding quality estimate, are communicated to the FEC sublayer via the
       PMA:IS_UNITDATA_i.indication primitive for physical lane i

                                                              IEEE P802.3dj Task Force, March 2023                                                  23

## Page 24

Refresh of Convolutional Interleaver + Inner Code (128,120) latency

Client Type                              Parameters for     FEC                              Decoder Input     Latency
                                              Interleaver                                      BER

800GBASE-R                                                        RS(544,514) + Inner code (128,120)       4.85E-3                                      W=2,P=6,D=6                                                                                                           ~140ns(2 way interleaved)

800GBASE-R
                                      W=4,P=3,D=6
(4 way interleaved)                                                                                           ~56ns

400GBASE-R
                     W =2,P =6,D =6                                                                                                           ~140ns(2 way interleaved)


•  Proposed 800G Latency is highlighted in dotted box

•  BER thresholds are simulated using AWGN model. The CI helps with randomly distributing equalizer burst
    errors which results in AWGN model BER estimate to be accurate. See:
      •  https://www.ieee802.org/3/df/public/22_05/22_0517/bliss_3df_01a_220517.pdf
      •   For channels with correlated errors, see:
      •  https://www.ieee802.org/3/df/public/22_10/22_1005/bliss_3df_01_220929.pdf




                                                                    IEEE P802.3dj Task Force, March 2023                     24                           24

## Page 25

Summary
We presented a FEC baseline proposal that enables the 200G/Lambda Optical IM-DD
   links for DR and FR reaches.

The Presented proposal is a result of consensus building by combining multiple past
   802.3df/dj presentations as well as recent work since the last task force meeting.

The proposed inner code is a low complexity solution that works in conjunction with
  the existing RS(544,514) FEC to act as a booster to the overall coding gain for FR4 Link

Leveraging the existing RS (544,514) FEC for 200G AUI will benefit the industry and will
  ease the backward compatibility issues.





                                                                   IEEE P802.3dj Task Force, March 2023                                                  25

## Page 26

Appendix A: Padding bits





                                                               26

## Page 27

Padding Specification
• 384 bits = 3 CW using 128, 120 code
    • Payload bits = 360 (=45 B), parity = 24 bits


• 45 data bytes composed as follows
    • 6 byte frame sync field (same as 200G/400G PCS AM, offers DC balance & hardware reuse):
       • 0x9A4A2665B5D9
    • Remaining 312 bits are scrambled with PRBS13, using generator polynomial X13 + X12 + X2 + X + 1, seed
     reset to 0xCCC for each pad fragment):
      • 38 byte Message field – Start of scrambling with PRBS
                   •  8 bit message index (8 bit counter 0 to 255)
                   •  8 bit message type (see slides 4 & 5)
                   •  36 bytes message content
      • 1 byte CRC8 (calculated on previous 38 bytes) – polynomial is X8+X5+X4+1
• The 38-bytes message field (details to be specified) can be used to convey link and
  signal-related information, such as receiver state, channel pulse response, FEC stats, etc

                                                                              IEEE P802.3dj Task Force, March 2023

## Page 28

Padding Field Construction –                Padding Field Consumption – Reference
                                        Implementation (Informative)Reference Implementation


           Fetch message payload                                                                    Frame Sync Detect & Lock
                    (38B)                                                                                      (AutoCorr/Xcorr)


           Calculate & append CRC8                                         Codeword Fragments
                    (39B)                                                        FEC Decode
                                                                  Remove Frame Sync
               Init PRBS13 scrambling
           seed. Scramble message                                                                                                         Init descrambling seed.
             payload and CRC8.                                                                           Descramble decoder
             Prefix Frame Sync field.                                                                                         output.
         (39B+6B=45B = 360 bits)


                                                                   CRC Check on Decoded
              Split into 3 codewords                                                                           Codewords
             (3x120 = 360 bits)



                                                                                    Retrieve Message Blocks           Encode FEC 128, 120
             (3x128 = 384 bits)

                                                          IEEE P802.3dj Task Force, March 2023

## Page 29

Thanks !





IEEE P802.3dj Task Force, March 2023                                                  29

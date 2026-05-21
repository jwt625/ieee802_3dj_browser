# 25G PCSL & 100G PCSL based FEC sublayer Architecture for Inner Code

## Page 1

25G FECL & 100G FECL Based FEC Sublayer Architecture
                for Inner Code (128,120)


                    Co-Authors:
                 Lenin Patra, Marvell
              Arash Farhood, Marvell
           Vasu Parthasarathy, Broadcom
              Sridhar Ramesh, Maxlinear
             Henry Wong, Alphawave





                                                                IEEE P802.3dj taskforce

## Page 2

Goal of this Presentation


This presentation describes the detailed overview of 25G FECL & 100G FECL
based FEC sublayers Architecture for Inner Code (128,120).





                                                                             IEEE P802.3dj taskforce                                                        2

## Page 3

Recap of Type of PCSL already adopted for 200G/400G/800G/1.6TbE in IEEE


  200/400GbE (CL 119 PCS)          800GbE (CL 172 PCS)                                                                                    1.6TbE PCS/FEC





                                                                                                                          OTN
                                                                                                                                                                 reference
                                                                                                                                                                      Point





   8 & 16 – 25G PCSL                  32 – 25G PCSL
                                                                             16 – 100G PCSL


                                                                                Source: gustlin_3dj_01b_230206.pdf                                     Source: opsasnick_3dj_01a_2303.pdf
 400GAUI-4 or 400GAUI-8 or 400GAUI-16                                                                 800GAUI-8
 200GAUI-2 or 200GAUI-4 or 200GAUI-8
                                                                           IEEE P802.3dj taskforce, 2023                                                      3

## Page 4

Recap of Adopted FEC Sublayer Highlighted in Dotted Lines for 200G/400G/800G
                                                        BASE-R PMA

          FEC:IS_UNITDATA_0.request    ...   FEC:IS_UNITDATA_(p−1).request     FEC:IS_SIGNAL.indication  FEC:IS_UNITDATA_0.indication   ...     FEC:IS_UNITDATA_(p−1).indication

               Convolutional             ...          Convolutional                                    Convolutional             ...          Convolutional
                  Interleaver                             Interleaver       FEC service                      De-Interleaver                        De-Interleaver
                                                                                                      interface

                Circular Shift             ...           Circular Shift                                            Inv. Circular Shift           ...           Inv. Circular Shift


             Hamming                     Hamming                               Hamming                     Hamming           sublayer                                        ...                                                                                                       ...               Encoder                        Encoder                                    Decoder                        Decoder
    FEC

                 Hamming Interleaver, Pad insertion                                        Pad removal, Hamming De-Interleaver


                                                                               Signal                   Frame                Frame                                                                                                                                                         ...                                                                                   indication logic              Synchronization          Synchronization


             PMA:IS_UNITDATA_0.request           PMA:IS_UNITDATA_(p−1).request      PMA:IS_SIGNAL_0.indication         PMA:IS_UNITDATA_0.indication       PMA:IS_UNITDATA_(p−1).indication


                                                            PMA service
               PAM4 encode      ...    PAM4 encode                interface                     PAM4 decode         PAM4 decode                                                                                                                                                         ...
    PMA
                     Signal driver       ...      Signal driver          PMDinterfaceservice                           Equalizer, CDR     ...    Equalizer, CDR


                                                                                                                                                               PMD:IS_UNITDATA_(q−1).indication         PMD:IS_UNITDATA_0.request       ...   PMD:IS_UNITDATA_(q−1).request       PMD:IS_SIGNAL.indication     PMD:IS_UNITDATA_0.indication      ...

                                                   PMD

                                                                                                                                             4 Source: patra_3dj_01b_2303.pdf & parthasarathy_3dj_02a_2303.pdf   IEEE P802.3dj taskforce, April 2023

## Page 5

Status of Inner FEC Architecture & Work in Progress

                            200G, 400G, 800G, 1.6T PCS is adopted as
                                                                                          BASE-R PMA      MAC                  per CL-119, CL-172 PCS
       RS                         •  Up to 800G – This is 25G PCSL based
                                      •  For 1.6T - This is 100G PCSL based
       PCS                                                                                                     FEC:IS_UNITDATA_0.request       ...    FEC:IS_UNITDATA_(p-1).request
      PMA
               AUI                                                                                   Convolutional             ...          Convolutional
                      200G Symbol Muxing PMA Lane is                       Interleaver                             Interleaver
                         adopted: ran_3dj_01a_2303.pdf
      PMA
                                                                                                              Circular Shift             ...            Circular Shift
                     * Most of the Inner Code FEC sublayer is
       FEC            adopted except few blocks                           Hamming                     Hamming
                                                                                          Encoder                        Encoder
      PMA

      PMD                                                                         Hamming Interleaver, Pad insertion
                  Work in Progress:            MDI
                                                                                                     PMA:IS_UNITDATA_0.request     ...   PMA:IS_UNITDATA_(q-1).request                            •  Rate of Convolutional Interleaver for      MEDIUM
                     200G/400G/800GbE
                                                                                 PMA
   Type 2 scheme         •  Inner FEC sublayer for 1.6TbE



                                                                  IEEE P802.3dj taskforce, April 2023                            5                 5 5

## Page 6

Representation of 25G FECL Processing of TX Path with Inner Code (128,120) Based on 200G PMD



     For 200GbE, 400GbE:
                                                      FECL0          Convolutional           Circular Shift          Inner
                                                                                   Interleaver           of 10b symbols       Code                             DC balanced PAD                                                                                                                                                                     •   200G/400G – Building the CI ( Convolutional                                                                                                           Hamming                  Generator                             Round-Robin
           200G Symbol      20b symbol               FECL1          Convolutional           Circular Shift          Inner          Codeword                                         Interleaver) based on 25G FECL fits perfectly to
         Muxed PMA lane      distribution                                    Interleaver           of 10b symbols       Code            Interleaver                                   the PCSL already defined for 200G/400GbE in
                                   (Aligned to                                                                                                                                                           To Line        IEEE
            RS(544,514):        FEC symbol
           FEC_A, FEC_B        boundaries)
                                                                                                                         Round-Robin 2b                              Data rate    •   25G FECL based CI also fits well to the already
                                                                                                                       from each FECL                             226.875Gb/s
                                                                                                                        adopted 8-way Hamming Interleaver for better                                                      FECL7          Convolutional           Circular Shift          Inner
                                                                                   Interleaver           of 10b symbols       Code                                              System Performance with Inner Code
    * Adopted in IEEE March plenary                                                                        * Adopted in IEEE March plenary





   For 800GbE:                                                      FECL0          Convolutional           Circular Shift          Inner                                                           •   800G – Building the CI ( Convolutional
                                                                                   Interleaver           of 10b symbols       Code                             DC balanced PAD
                                                                                                                                                     Interleaver) based on 25G FECL also chimes                                                                                                            Hamming                  Generator                             Round-Robin
          200G symbol-      40b symbol               FECL1          Convolutional           Circular Shift          Inner          Codeword                                      well with 32 PCSL already defined for
         muxed PMA lane      distribution                                    Interleaver           of 10b symbols       Code            Interleaver                               800GbE
                                   (Aligned to                                                                                                                                                           To Line
            RS(544,514):            FEC symbol                                                                                                                                                                     •    Just like 200G/400G - 25G FECL based CI also    FEC_A, FEC_B FEC_C, FEC_D      boundaries)                                                                                                                         Round-Robin 2b                              Data rate
                                                                                                                                                                                            fits well to the already adopted 8-way                                                                                                                       from each FECL                             226.875Gb/s
                                                      FECL7          Convolutional           Circular Shift          Inner                                        Hamming Interleaver for better System
    * Adopted in IEEE March plenary                                     Interleaver           of 10b symbols       Code                                                Performance with Inner Code for 800GbE
                                                                                                  * Adopted in IEEE March plenary


                                                                        IEEE P802.3dj taskforce, April 2023                         6                 6 6

## Page 7

Representation of 100G FECL Processing TX Path with Inner Code (128,120) Based on 200G PMD

        For 1.6TbE:





        * For 1.6TbE: these blocks will be instantiated 8 times


    1.6Tbps PCS is based on 16 X 100G PCSL. A 200G PMA lane for such a scheme will consists of 2 X 100G PCS Lane.
    As adopted in IEEE - 200Gbps PMA Lane is already formed by de-skewing 2x 100G PCS lanes to 40b boundary, followed by
     multiplexing any 2 PCS lanes (among 16) into FEC A/B/C/D boundary aligned to 40 boundary.
    100G PCSL based 200G PMA can simply leverage the properties of 8-way Hamming Interleaver; which is already adopted for
    200G/400G/800G.
    Following blocks are needed to process it with 8 -way Hamming Interleaver
       a.  Convert 200G PMA lane to 100G FEC Lanes by distributing 40b blocks among 2 streams. The correct boundary of 40b blocks is
         already available from the PMA layer.
       b. Convolutional Interleaver operates at 100G FECL rate, followed by 1:4-120bit codeword distribution Demux to Circular shift
        and 8 way Hamming inter-leaver block.
        c. Hamming Interleaver and Padding processing is identical to 200G/400G/800GbE – as previously shown in slide # 6.
                                                                       IEEE P802.3dj taskforce, April 2023                         7                 7 7

## Page 8

Detailed Representation of 25G FECL Processing of RX Path with Inner Code (128,120)



                                                                  Inner Code (128,120)             Inverse            Convolutional
                                                                Decoder                  Circular Shift          De-Interleaver



                                                                  Inner Code (128,120)             Inverse            Convolutional
                                                                Decoder                  Circular Shift          De-Interleaver
                          3*128=384 pad
           FS Lock                             De interleave
                                     bits removal
                                              hamming
                                                 codewords
                                           among PCSL                                                                                                                                                  .
                                                                                                                                                  .
                                                                  Inner Code (128,120) .            Inverse            Convolutional
                                                                Decoder                  Circular Shift          De-Interleaver


   •   FS Lock, Padding Removal Scheme, Hamming de-interleaver, Inverse circular shift has been adopted in IEEE March
     plenary
   •   Convolutional De-interleaver scheme is going to follow Convolutional Interleaver scheme as shown in 25G FECL TX
      path.




                                                                    IEEE P802.3dj taskforce, April 2023                         8                            8

## Page 9

Detailed Representation of 100G FECL Processing of RX Path with Inner Code (128,120)


                                                      Inner Code            Inverse
                                                                                 Circular Shift                                                                                                                                                                                                                             4-to-1
                                                      Inner Code            Inverse
                                                                                Circular Shift                120b
                                                                                                                                            Convolutional
                                                                                                                                               Deinterleaver
                                                      Inner Code            Inverse
                                                                                 Circular Shift                                                                                                                                                                                                                                                                                                       codeword
                                                                                                           40b Round
                                                      Inner Code            Inverse               mux                                    Robin Mux
       FS Lock +                                                               Circular Shift
                       Hamming
      Padding bits                             Deinterleave                                                                             Combine to
       removal
                                                      Inner Code            Inverse                                           200G PMA   PMA lane
                                                                                 Circular Shift                                                    lane       (200Gbps)                                                                                                                                                                                                                              4-to-1
                                                      Inner Code            Inverse                                                            to PCS
                                                                                 Circular Shift                120b
                                                                                                                                             Convolutional
                                                                                                                                               Deinterleaver
                                                      Inner Code            Inverse
                                                                                 Circular Shift                                                                                                                                                                                                                                                                                                       codeword
                                                      Inner Code            Inverse               mux
                                                                                 Circular Shift                           * For 1.6TbE: these blocks will be instantiated 8 times

      •   FS Lock, Padding Removal, Hamming De-Interleaver , Inverse circular shift processing are identical to
       200G/400G/800G processing scheme.
      •   4:1 Mux 120bit codeword distribution is analogous to the 1:4 DeMux for 120-bit codeword distribution in the TX
        path.
      •   Convolutional De-Interleaver is going to follow the Convolutional Interleaver scheme in TX path; as shown in TX
        path slide to form 100G FECL for 1.6T.

                                                                      IEEE P802.3dj taskforce, April 2023                       9                            9

## Page 10

Summary


• We presented a 25G & 100G FECL processing proposal, which suits well to the PCS
  Lanes already adopted for 200G/400G/800G/1.6T MAC configurations.

•  The presented proposal also works well with adopted Inner code FEC Sub-layers and
  200G Symbol Muxing PMA sublayers.





                                                                IEEE P802.3dj taskforce, April 2023                                                       10

## Page 11

Proposed Straw poll:


I am supportive of the direction of patra_3dj_02_2305 as the baseline Convolutional
Interleaver proposal for Inner Code FEC (128,120) for 200GbE/400GbE/800GbE/1.6TbE PCS.

A: Yes
B: No
C: Need more information





                                                                   IEEE P802.3dj taskforce, April 2023                                                       11

## Page 12

Thanks !





IEEE P802.3dj taskforce, April 2023                                                   12

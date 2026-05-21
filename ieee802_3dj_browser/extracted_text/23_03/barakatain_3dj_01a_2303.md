# Consideration on Concatenated FEC Proposal for 200 Gbps per Lane IMDD Optical PMD

## Page 1

Considerations on Concatenated FEC Proposal
    for 200 Gbps per Lane IMDD Optical PMD

       Masoud Barakatain, Kechao Huang, Qinhui Huang, Xiaoling Yang,
                     Zengchao Yan, and Huixiao Ma

                         Huawei Technologies





IEEE 802.3df Task Force

## Page 2

Background


    In farhood_3dj_01a_230206, an updated SFEC(128,120) proposal with padding was proposed:

          SFEC(128,120) which acts on the XOR of LSB and MSB channels through a (68,60) Hamming Code

          Convolutionally interleaved RS symbols passed to the inner code

           Architecture mainly based on 25G/lane PCS

           Introducing 384-bit (3x128 bits) padding

          Padding bits removed at Rx before processing/decoding

          Straw poll received good support, but some attendees need more information on this proposal:

                                                                                                    From motions_3dfdj_a_2301



    In ran_3df_01b_230130, symbol-pair multiplexing constraint was proposed for 200G/lane PMAs:

          Ensures all RS codewords see LSB and MSB channels equally, avoiding performance degradation

          Straw poll received strong support:
                                                                                                     From motions_3dfdj_a_2301




                                                                                                                                                          2/13

## Page 3

This Proposal



    Provides detailed analysis of the synchronization process in presence of SFEC(128,120) with padding


    Presents high-level architecture that supports 200G, 400G, 800G, and future 1.6T systems


    Details the performance/latency trade-offs involved in the choices we make for the architecture





                                                                                                                                                          3/13

## Page 4

Summary of the Target System Details


          800GBASE-DR4, 800GBASE-FR4, and 800GBASE-LR4 PHY is addressed

          Type 2 PHY/FEC: Outer FEC spans multiple AUIs and PMD link (like Type 1), additional inner FEC spans PMD link

          Reported BER assuming no burst errors in the PMD link

           Inner SFEC(128,120) acting on the XOR of LSB and MSB channels through a (68,60) Hamming Code is considered

          Convolutional interleaving (with various latency figures) prior to inner FEC is considered





                                                                                                                                                          4/13

## Page 5

Analysis on Frame Sync

  Some concerns have been raised about the reliability of the
   proposed padding. We consider the following:
        farhood_3dj_01a_230206 considers 48 bits Framing Sequence (FS)

        FS Lock will be performed before SFEC decoding, where the BER is ~4.8 E-3
  Frame Sync process contains lock and unlock state, each has two              From farhood_3dj_01a_230206
    sub-states as described below:
        Locked:

           –   Truly locked: frame aligned and the system knows it

           –   Falsely unlocked: frame aligned but systems does not know it

        Unlocked:

           –   Truly unlocked: frame not aligned and the system keeps searching

           –   Falsely locked: frame not aligned but the system believes it is locked

  Frame Sync mechanism should have the following characteristics:

         Fast true lock, which implies a short expected time to reach a truly locked state

         from the truly unlocked state

         Falsely locked and falsely unlocked states rarely happen. Equivalently, we want

         a long expected time to reach falsely locked and falsely unlocked states
                                                                                                                                                          5/13

## Page 6

Recap on 400GE PCS alignment

 Each AM lock process looks for two valid

    alignment markers

A valid alignment marker requires 9 or more

    half-byte nibbles that match (12 nibbles in total)

 Out of lock requires three uncorrectable code

   words or five alignment markers failures in a

   row




                                               IEEE 802.3
                                             Clause 119





                                                                                                                                                          6/13

## Page 7

Analysis on Frame Sync

  The analysis based on following assumption:
        Reuse PCS AM sequence 0x9A4A2665B5D9, as also proposed in
          farhood_3dj_01a_230206
        Use 400G PCS AM approach (with various parameters obtained)
      6 byte AM divided into 12 half-byte nibbles
       When 𝑚or more nibbles match, it is called a valid FS                           From farhood_3dj_01a_230206
        Each lock looks for n valid FS
       Out of Lock is when k invalid FS observed

  Probability Calculation:
                                                                    12   12
          Probability of falsely locked Pfl: equals to 𝑝𝑓𝑙𝑛, where 𝑝𝑓𝑙=  i=𝑚   𝑖  1 −𝑝0 𝑖∗𝑝012−𝑖), with 𝑝0 = 15/16 corresponding to a
        mismatched nibble.
                                                        𝑚−1 12
          Probability of falsely unlocked 𝑃𝑓𝑢: equals to 𝑝𝑓𝑢𝑘, where 𝑝𝑓𝑢=   i=0     𝑖  ∗𝑝112−𝑖∗1 −𝑝1  𝑖, with 𝑝1 = 1 −1 −BER 4, where
        BER=4.8e-3 is assumed in the tables below.
         Mean time to truly locked state is roughly estimated by (n -0.5)⨯group delay, where group delay corresponds to ~1.8µs (418176 bits)





                                                       Remark：highlighted with green represent greater than AOU.                                             7/13

## Page 8

Concatenated FEC with 100G SFEC Lanes
   In huang_3df_01a_2211 an architecture was proposed with 100G SFEC lanes for 800G host with 100G or

    200G per lane AUI

         100G PCS lanes preferred for future 1.6T system architectures; see gustlin_3dj_01b_230206 baseline proposal, passed with unanimous

           consent at motion #10 in motions_3dfdj_2301

         The proposal in farhood_3dj_01a_230206 is based on 25G SFEC lanes which may not be forward-compatible with the 1.6T baseline

         huang_3df_01a_2211 proposes 8 SFEC lanes each carrying 100G through the convolutional interleaver and SFEC(128,120)

          Naturally supports breakout as data on each lambda is not commingled with data on other lambdas





              800GAUI-8                                                                                                                               8/13

## Page 9

Concatenated FEC with 100G SFEC Lanes

   huang_3df_01a_2211 proposal supports bypassing the convolutional interleaver to achieve low latency

         Bypassing interleaver does not depend on the choice of the inner code

         However, a bypass architecture cannot interoperate other modules with convolutional interleaver





           800GAUI-8





                                                                                                                                                          9/13

## Page 10

Concatenated FEC with 100G SFEC Lanes

   Forward compatibility with future 1.6TbE with 16x100G/PCS lane baseline





           1.6TAUI-16
           or 1.6TAUI-8





                                                                                                                                                                                    It can easily be extended to 200G SFEC Lanes.




                                                                                                                                                     10/13

## Page 11

SFEC and Interleaver Details for 100G SFEC Lanes


              Detailed parameters of SFEC and the interleaver in the concatenated FEC solution with 100G SFEC lanes


                                                                                        Intlvr. Storage
                                    # of SFEC   # of Intlvr.                                       Pre-FEC
              Ethernet Rate (GbE)                                Element (# of        Intlvr. Latency
                                     Lanes    Delay Lines                               BER
                                                                                     bits)

                         400           4           6            23*20       ~130 ns (13,800 b)

                          800
                           (2-way          8           6            23*20       ~130 ns (13,800 b)
                             interleaved)            High
                                                                                                             4.8E-3
        Performance                          800
                           (4-way          8           3            23*40        ~52 ns  (5,520 b)
                             interleaved)

                      1600 (TBD)        16          3            23*40        ~52 ns  (5,520 b)

                         400           4           3            23*40        ~52 ns  (5,520 b)

       Low Latency        800                                                                        4E-3
                           (2-way          8           3            23*40        ~52 ns  (5,520 b)
                             interleaved)





                                                                                                                                                         11/13

## Page 12

Conclusions


    SFEC(128,120) + padding is considered and detailed analysis on the synchronization process for the padded

      bits is provided

           Fast and true lock is desired for the alignment of the padding bits

         A similar approach to that of AM lock in 400G PCS is adopted

         A set of parameters is obtained guaranteeing true lock with very high probability, with expected time to failure > AOU

   A high-level architecture is proposed for the optical module based on 100G SFEC lanes

          Supports 200G, 400G, 800G

          Forward-compatible with the 1.6T baseline

          Supports bypassing the interleaver for ultra-low latency

          Supports breakout

    Parameters of choice are laid out for interleaver and SFEC in the concatenated solution with 100G SFEC lanes





                                                                                                                                                     12/13

## Page 13

Thank you

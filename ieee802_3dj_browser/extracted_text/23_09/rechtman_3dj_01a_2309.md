# Pad insertion with 8:1 Hamming Interleaver for Inner FEC

## Page 1

Pad insertion with 8:1 Hamming
       Interleaver for Inner FEC

                                             Zvi Rechtman – Nvidia
                                        Xiang He - Huawei
                                       Lenin Patra - Marvell
                                Vasu Parthasarathy - Broadcom





September 2023                                                    IEEE P802.3dj task force                                                        1

## Page 2

Supporters

• Sridhar Ramesh, MaxLinear
• Piers Dawe, Nvidia
• Kechao Huang, Huawei
• Matt Brown, Alphawave Semi
• Peter Sinn, Alphawave Semi
• Adee Ran, Cisco





September 2023                                                    IEEE P802.3dj task force                                                        2

## Page 3

Background

• The inner FEC in patra_3dj_01b_2303 with FEC lane rate, convolutional
  interleaver details in he_3dj_01_2307 was adopted in the P802.3dj March
 2023 and July 2023 Plenary meetings, respectively.
     • The adopted padding block size is 384 bits (3x Inner FEC CWs) without Hamming
      interleaver protection
• rechtman_3dj_01a_2305 examined the value of using 8x128b padding
  block protected by Hamming interleaver
• he_3dj_03b_2307 suggested Inner Codeword Self-sync method which can
  also benefit from the 8x128b + Hamming interleaver structure.
• Several proposals to use the padding bits for backchannel:
  ghiasi_3dj_01a_2307 and dudek_3dj_optx_01_230629
     • Would benefit with improving pad protection scheme.



September 2023                                                    IEEE P802.3dj task force                                                        3

## Page 4

This presentation

• Provides more details on the pad insertion with 8:1 Hamming
  Interleaver.
• Revisits the advantages of the proposed pad insertion.





September 2023                                                    IEEE P802.3dj task force                                                        4

## Page 5

Pad insertion proposal - 1024 bits/8 CWs
with Hamming interleaver
• Inserted every 8704 inner FEC CWs (106.25𝐺𝑏𝑑∗ 128 ∗ 8704+8 = 113.4375𝐺𝑏𝑑)                                                            120   8704
       • No change in the singnaling rate of 113.4375 Gbd
• 8-way Hamming interleaver “protection” on padding bits
• Enable definition of RX synchronization using Framing Sequence (FS)
• Enable self synchronization implementation (Search & Test synchronization) as
  suggested in he_3dj_03b_2307
• Allow implementation with minimal number of inner-FEC encoders/decoders.
• Consistent Datapath stream of Hamming Interleaved PAM4 bit-pairs on the PMD
  lane.
• Padding latency (~4.5 nsec)
            • PTP is not affected because Tx and Rx timestamp differences are cancelled.
            •  For comparison Clause 172 (800G PCS) AM size is 4,112 bits total.
• Time between pad blocks ~4.91usec



September 2023                                                    IEEE P802.3dj task force                                                        5

## Page 6

8xCWs (1024 bit) and Hamming interleaver as shown in
 he_3dj_01_2307.pdf




                                                                       Circular Shift              Inner code
                                                      10b symbol              120,128

                                                                       Circular Shift              Inner code
                                                      10b symbol              120,128                                     8xinner FEC and
                                                                                                           Hamming
                                                                       Circular Shift              Inner code                                                                                                                                                     interleaver                                                                                                                                                                  distribution                                                      10b symbol              120,128
                                                                                        Hamming
                                                                       Circular Shift              Inner code            Codeword                   To PMA_i
200G/Lane                                         10b symbol              120,128                 Interleaver
                                                                                                                                         Data rate 226.875 Gb/s
                                                                       Circular Shift              Inner code           Round Robin PMA lane                                                     interleaver                                                                                                                        Convolutional                                            codeword            10b symbol              120,128            2b from each
                                                                                              Codeword
                                                                       Circular Shift              Inner code                                                      120b                                                      10b symbol              120,128

                                                                       Circular Shift              Inner code
                                                      10b symbol              120,128                                                                                 1-to-8

                                                                       Circular Shift              Inner code
                                                                                    *Proposal in padding                                                      10b symbol              120,128
                                                                                              insertion unit (green)
                                                                8xCW with Hamming
                                                                                                    interleaver.
       September 2023                                                    IEEE P802.3dj task force                                                        6

## Page 7

What the pad insertion process contains

• This diagram represent the padding insertion unit (green unit from
 previous slide):


                                                                                                        content                120,128• Allows the reuse of same inner code                     PAD_0                 Inner code

                                                                                       PAD_1                 Inner code and Hamming interleaver
                                                                                                        content                120,128

                                                                                       PAD_2                 Inner code• PAD_i structure description on following
                                                                                                        content                120,128
  slides                                                                           PAD_3                 Inner code            CodewordHamming
                                                                                                        content                120,128                 Interleaver

                                                                                       PAD_4                 Inner code           Round Robin
                                                                                                        content                120,128            2b from each
                                                                                                                                 Codeword
                                                                                       PAD_5                 Inner code
                                                                                                        content                120,128

                                                                                       PAD_6                 Inner code
                                                                                                        content                120,128

                                                                                       PAD_7                 Inner code
                                                                                                        content                120,128


     September 2023                                                    IEEE P802.3dj task force                                                        7

## Page 8

Equivalent representation of the proposed change



                                                                         PAD_0                 Inner code                                                                       Circular Shift
                                                                                       content                120,128                                                      10b symbol

                                                                         PAD_1                 Inner code                                                                       Circular Shift
                                                                                       content                120,128                                                      10b symbol

                                                                         PAD_2                 Inner code                                                                       Circular Shift                                                                                                                                                                  distribution                                      content                120,128                                                      10b symbol                                                                                                            Hamming
                                                                                                                   Inner code            Codeword                                                                       Circular Shift            PAD_3                                   To PMA_i
200G/Lane                                         10b symbol               content                120,128                 Interleaver
                                                                                                                                           Data rate 226.875 Gb/s
                                                                       Circular Shift            PAD_4                 Inner code           Round Robin PMA lane                                                  interleaver
                                                                                                         120,128            2b from each                                                                                                                        Convolutional                                            codeword            10b symbol               content
                                                                                                                  Codeword
                                                                       Circular Shift            PAD_5                 Inner code                                                      120b                                                      10b symbol               content                120,128

                                                                       Circular Shift            PAD_6                 Inner code
                                                      10b symbol               content                120,128                                                                                 1-to-8
                                                                       Circular Shift            PAD_7                 Inner code
                                                      10b symbol               content                120,128





  September 2023                                                           IEEE P802.3dj task force                                                        8              * Each of PAD_i contain 120 bits

## Page 9

Simple data stream on PMD
 • From two types of streams:

                    8-way Interleaver (3264 CWs)                                              Non-interleaver pad (384 bits)                    8-way Interleaver (3264 CWs)





MSB       0   0   0   0   0   0   0   0              124 124 124 124 124 124 124 124 126 126 126 126 126 126 126 126    0   2   4   6               34  36  38  40  42  44  46  48  50  52  54  56  58  60  62                  366 368 370 372 374 376 378 380 382   0   0   0   0   0   0   0   0
LSB        1   1   1   1   1   1   1   1              125 125 125 125 125 125 125 125 127 127 127 127 127 127 127 127    1   3   5   7     FS35  37  39  41  43  45  47  49  51  53  55  57  59  61  63                  367 369 371 373 375 377 379 381 383   1   1   1   1   1   1   1   1

 • To single type of stream:


                   8-way Interleaver (8704 CWs)                                        8-way Interleaver pad (1024 bits)                  8-way Interleaver (8704 CWs





MSB       0   0   0   0   0   0   0   0              124 124 124 124 124 124 124 124 126 126 126 126 126 126 126 126    0   0   0   0           6   6   6   6   6   6   6   6   8   8   8   8   8   8   8   8                  124 126 126 126 126 126 126 126 126    0   0   0   0   0   0   0   0
LSB        1   1   1   1   1   1   1   1              125 125 125 125 125 125 125 125 127 127 127 127 127 127 127 127    1   1   1   1           7 FS7   7   7   7   7   7   7   9   9   9   9   9   9   9   9                  125 127 127 127 127 127 127 127 127    1   1   1   1   1   1   1   1



                                         FS                            Pad bits (TBD)*No proposed changes in Framing
Sequence (FS) size (48 bit) and
content on the PMA_i lane
         September 2023                                                    IEEE P802.3dj task force                                                        9

## Page 10

Pad structure (prior to encoding function)


• Pad is 960 bits (prior to 128,120 encoder)

                                                                                                                                                                               2-bit PAM4 symbol index      • 48 bits for the Frame Sequence (FS)
                                                                                            PAD_i          0       1        2       3   4   5   6   7   8   9   10   11   12   13   14 ..     58   59
      • 912 bits as padding bits (e.g. backchannel)            0          FS[0:1]   FS[16:17] FS[32:33]                                                               ..      ..                                        ..
                                                                                        1          FS[2:3]   FS[18:19] FS[34:35]                                                               ..      ..                                        ..
                                                                                        2          FS[4:5]   FS[20:21] FS[36:37]                                                               ..      ..                                        ..• 120-bit PAD_i bits per encoder (i.e. exactly
  inner-FEC CW)                                                            34          FS[6:7]FS[8:9]   FS[22:23]FS[24:25] FS[38:39]FS[40:41]                                                               ....      ....                                        ....
  In figure to right:                                                       56         FS[10:11]FS[12:13] FS[26:27]FS[28:29] FS[42:43]FS[44:45]                                                               ....      ....                                        ....
      •  2-bit symbols (Hamming interleaver is 2 bits).        7         FS[14:15] FS[30:31] FS[46:47]                                                               ..      ..                                        ..
      • Symbols 0-2 on each PAD_i are defined Frame                                FS[0:47]=01011001 01010010 01100100 10100110 10101101 10011011
      Sequence (FS)                                                                                        FS (48 bits)
                                                                                                                                                              •  PAD_0[0:5]= 01 01 10                                                                                                  PAD bits (912 bits)      • Symbols 3-59 on each PAD_i contain the rest of
                                                                                                                                                              •  PAD_1[0:5]= 01 10 10       the padding bits that can be used for
       backchanneling                                                                                                                      •  PAD_2[0:5]= 10 01 11
                                                                                                                                                              •  PAD_3[0:5]= 01 00 01
                                                                                                                                                              •  PAD_4[0:5]= 01 10 10
                                                                                                                                                              •  PAD_5[0:5]= 01 10 01
                                                                                                                                                              •  PAD_6[0:5]= 00 01 10
                                                                                                                                                              •  PAD_7[0:5]= 10 10 11

        September 2023                                                    IEEE P802.3dj task force                                                       10

## Page 11

Frame sequence vs self synchronization


• Frame sequence bits are needed to identify and remove the pad bits
     •  Identification can be done before (FS sync) or after (self-sync) 128,120 decoder.
• From he_3dj_01_2307:





• The proposed padding insertion (8xCWs) is appropriate to both synchronization
  methods.


        September 2023                                                    IEEE P802.3dj task force                                                       11

## Page 12

Utilization improvement under burst errors
• Using 8xCWs improves the ratio of backchannel payload / total pad length
      • From (360-48-8)/360 = 84.4% to (960-48-8)/960 = 94.16%
• ramesh_3dj_01b_2303 showed how repetitions with plurality voting (PV) could improve the
 MTTFPA of messages sent in padding codewords.
      • The recommendation was to repeat each message 15 times, which reduces the equivalent bandwidth to 1/15.
      • With burst errors, more repetitions may be needed to lower the failure rate (where PV cannot be resolved due to too
      many uncorrectable codewords), which will further lower the usable bandwidth.

                             Failure rate (cannot resolve PV) @ 4E-3 BER           Equivalent Bandwidth, Mbps
           Burst Factor
                           3xCWs, SD     8xCW Interleaved SD,      3xCWs, SD     8xCW Interleaved SD,               “a”
                             6/15 PV             6/10 PV             6/15 PV             6/10 PV

         0                           2.9E-17                <1E-4  10.995

           0.1                         1.1E-10                <1E-4  10.995

          0.375                         9.8E-4                <1E-4  10.984                      18.390

           0.5                           3.0E-2                <1E-4  10.665

          0.75                          7.4E-1                <1E-4  2.834


       September 2023                                                    IEEE P802.3dj task force                                                       12

## Page 13

Summary

• Proposal: change the pad block from 384 bits to 1024 bits (8 Inner
 FEC CWs) and insertion period from 3264 CWs to 8704 CWs, including
  8:1 Hamming interleaver protection for pad.
• It is recommended to define PV (Plurality Voting) of x/10 with x>=5 to
 meet MTTFPA and effective BW goals.
• Content of the bits for backchannel (message field) should be
 addressed separately





September 2023                                                    IEEE P802.3dj task force                                                       13

## Page 14

Backup





September 2023                                                    IEEE P802.3dj task force                                                       14

## Page 15

Comparison table

                                384 bits (patra_3dj_01b_2303.pdf )   1024 bits (proposed)

Baud rate                          113.4375 GBd                      113.4375 GBd

Hamming Interleaver “protection”    No                                  Yes


Similar to existing 802.3 BASE-R      No                                  Yes
AMs/CWMs insertion process

Time/CWs between pad bits           1.8 usec/3264 CWs                   4.91 usec/8704 CWs

Pad latency                          1.7ns                                4.5ns

FS lock                               Yes                                  Yes

Possible S&T synchronization method  No                                  Yes

Number of encoder/decoder          Additional inner-FEC               Can be optimal (reuse of inner FEC
Power/Area                         encoders/decoders required for the   and interleaver)
                                pad bits


 September 2023                                                    IEEE P802.3dj task force                                                       15

## Page 16

Pad structure (prior to encoding function)
• Second option based on huang_3dj_01_2307 proposal
• Pad is 960 bits (prior to 128,120 encoder)

                                                                                                                                                                                         2-bit PAM4 symbol index      •  24 bits for the Frame Sequence (FS) + 8 bits for message
                                                                                                    PAD_i          0       1        2       3   4   5   6   7   8   9   10   11   12   13   14 ..     58   59
        index + 24 bit for Frame Sequence + 8 bits for Message
       type                                                                             0          FS[0:1]   FS[16:17] FS[24:25]   FS[40:41]                                            ..      ..                                        ..
                                                                                               1          FS[2:3]   FS[18:19] FS[26:27]   FS[42:43]                                            ..      ..                                        ..
                                                                                               2          FS[4:5]   FS[20:21] FS[28:29]   FS[44:45]                                            ..      ..                                        ..      •  896 bits as padding bits (e.g. backchannel)
                                                                                               3          FS[6:7]   FS[22:23] FS[30:31]   FS[46:47]                                            ..      ..                                        ..
                                                                                               4          FS[8:9]              FS[32:33]                                                               ..      ..                                        ..•  120-bit PAD_i bits per encoder (i.e. entire inner-FEC                                                                                               5         FS[10:11]           FS[34:35]                                                               ..      ..                                        ..
  CW)                                                                                     6         FS[12:13]           FS[36:37]                                                               ..      ..                                        ..
                                                                                               7         FS[14:15]           FS[38:39]                                                               ..      ..                                        ..
  In figure to right:
                                                                                                     FS[0:47]=01011001 01010010 01100100 10100110 10101101 10011011
      •  2-bit symbols (Hamming interleaver is 2 bits).
                                                                                                                                    FS (48 bits)                      •  PAD_0[0:7]=01 01 10 10
      •  Symbols 0-3 on each PAD_i are defined Frame Sequence                          PAD bits (192 bits)                                                                                                                                                                    •  PAD_1[0:7]= 01 10 10 01
       and the Message control                                                                          Message index
                                                                                                                        Message type                   •  PAD_2[0:7]= 10 01 01 10
      •  Symbols 4-59 on each PAD_i contain the rest of the                                                                                                                                                                    •  PAD_3[0:7]= 01 00 10 11
       padding bits
                                                                                                                                                                    •  PAD_4[0:7]= 01 xx 10 xx
• Mimic the organization of the common marker (CM)                                                                     •  PAD_5[0:7]= 01 xx 10 xx
  portion of 200G/400G/800G PCS AM for hardware                                                                        •  PAD_6[0:7]= 00 xx 11 xx
  reuse purpose                                                                                                                                      •  PAD_7[0:7]= 10 xx 01 xx
                                                                                                                                                                    •   Here, x means bit (0 or 1) for
                                                                                                                     message index and Message type       September 2023                                                    IEEE P802.3dj task force                                                       16

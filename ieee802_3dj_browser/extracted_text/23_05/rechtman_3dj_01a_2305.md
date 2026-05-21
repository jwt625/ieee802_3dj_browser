# Simplified Pad Insertion for Inner FEC

## Page 1

Simplified Pad Insertion for
           Inner FEC

                                 Zvi Rechtman – NVIDIA
                                 Piers Dawe – NVIDIA





May 2023                                                          IEEE P802.3dj task force                                                        1

## Page 2

Supporters

• Adee Ran (Cisco)
• Lenin Patra (Marvell)





May 2023                                                          IEEE P802.3dj task force                                                        2

## Page 3

Background

• The inner-FEC in patra_3dj_01b_2303.pdf with FEC lane rate,
  convolutional interleaver details, and 1.6T support as TBD has been
 adopted by motion #5 in the P802.3dj March 2023 Plenary meeting
• Slide 14 “Insertion of padding bits to make the line rate a multiple of
 156.25MHz reference clock frequency” was adopted.
• The padding block size is 384 bits (3x Inner FEC CWs).





May 2023                                                          IEEE P802.3dj task force                                                        3

## Page 4

This presentation

• Proposal to improve the pad block and insertion time, in addition to
 Hamming interleaver protection.
    • It delivers the same adopted 113.4375GBd (726*156.25)
    • Appropriate for all relevant 200G/L rates (i.e., 1.6TE, 800GE, 400GE, 200GE)
    and breakout applications
• Considerations:
    • Protection scheme on pad bits (e.g., Hamming Interleaver) for possible
      reliable backchannel definitions.
    • Optimize area and power
    • Allow simple receiver synchronization scheme (e.g., Frame Sequence lock)
    • Padding bits insertion time and latency.





May 2023                                                          IEEE P802.3dj task force                                                        4

## Page 5

Adopted inner-FEC Architecture for Reference

*Figure:
patra_3dj_01b_2303.pdf
Slide 8





This proposal covers the
definition for pad insertion
and removal in the Inner
FEC sublayer





        May 2023                                                          IEEE P802.3dj task force                                                        5

## Page 6

Pad insertion – 384 bits/3 CWs
(patra_3dj_01b_2303.pdf )
• Inserted every 3264 inner FEC CWs (106.25𝐺𝑏𝑑∗ 128 ∗ 3264+3 = 113.4375𝐺𝑏𝑑)                                                               120   3264
• Enable receiver to lock on Framing Sequence
• Lack of 8-way Hamming interleaver “protection”, thus pad bits are more
  sensitive to error propagation.
• Less suitable for Search & Test synchronization method (like Clause 74),
  since pad bits differ from Datapath traffic
     • S&T – Search for 128-Hamming boundaries as alterative method to FS lock
           • Also referred in barakatain_3dj_01a_230206.pdf slide 6 “Enhanced SFEC Synchronization
           Process”
• Mandates to have extra logic (Inner-FEC encoders/decoders) for pad bits.
• Padding bits latency is ~1.7nsec
• Time between padding bits ~1.84usec




May 2023                                                          IEEE P802.3dj task force                                                        6

## Page 7

Pad insertion (as adopted) -
  Lack of interleaver on padding bits

     • Slide 14 in patra_3dj_01b_2303.pdf doesn’t show the Hamming interleaver:



     • More detailed representation:


                   8-way Interleaver (3264 CWs)                                              Non-interleaver pad (384 bits)                    8-way Interleaver (3264 CWs)





MSB       0   0   0   0   0   0   0   0              124 124 124 124 124 124 124 124 126 126 126 126 126 126 126 126                                                                                                                                                  0   0   0   0   0   0   0   0
LSB        1   1   1   1   1   1   1   1              125 125 125 125 125 125 125 125 127 127 127 127 127 127 127 127                                                                                                                                                  1   1   1   1   1   1   1   1                                                       FS
     • Two forms of data: 8-way interleaved and non-interleaved pad bits
           • No simple single data-path stream out of PMDs, as in other 802.3 BASE-R specifications.
     • No leveraging of existing Hamming interleaver for the padding bits




     May 2023                                                          IEEE P802.3dj task force                                                        7

## Page 8

Pad insertion (as adopted)
inner-FEC encoders/decoders
• Slide 11 in patra_3dj_01b_2303.pdf :





• This diagram includes 8-inner encoders/decoders for the data-path and
  additional encoders/decoders for the padding bit.
     • No reuse of the datapath encoder/decoders



May 2023                                                          IEEE P802.3dj task force                                                        8

## Page 9

Pad insertion proposal - 1024 bits/8 CWs
with Hamming interleaver
• Inserted every 8704 inner FEC CWs (106.25𝐺𝑏𝑑∗ 128 ∗ 8704+8 = 113.4375𝐺𝑏𝑑)                                                           120   8704
• 8-way Hamming interleaver “protection” on padding bits
• Enable receiver to lock on Framing Sequence
• Allow possible implementation of Search & Test synchronization method (similar
  to clause 74).
• Allow optional implementation with minimal number of inner-FEC
  encoders/decoders.
• Single Datapath stream of Hamming Interleaved bits on the PMD lane.
• Padding latency (~4.5 nsec)
            • pad latency can be handled by “TX/RX_NUM_BIT_CHANGE” signals (802.3cx), the same is true for the
          384 bits pad size.
            •  For comparison Clause 172 (800G PCS) AM size is 4,112 bits at total.
• Time between padding bits ~4.91usec



May 2023                                                          IEEE P802.3dj task force                                                        9

## Page 10

8xCWs (1024 bit) and Hamming interleaver assuming 8
FEC lanes as shown in patra_3dj_01b_2303.pdf


                                      Convolutional                                                                            Circular Shift                   Inner code
                                           interleaver


                                      Convolutional                                                                            Circular Shift                   Inner code
                                           interleaver



                                                                                                                                                      8xCWs pad bits
                                      Convolutional                                                                                                                   8-way Hamming                                                                            Circular Shift                   Inner code
                                           interleaver                                                                                                              codeword interleaver


                                      Convolutional                                                                            Circular Shift                   Inner code              Hamming
                                           interleaver                                                                  codeword
                                                                                                                                         interleaver

                                                                                                       Round robin
                                      Convolutional                                                               2b from each                                                                             Circular Shift                   Inner code
                                           interleaver                                                                        branch


                                      Convolutional                                                                             Circular Shift                   Inner code
                                           interleaver

                                                                          *Proposal in padding
                                      Convolutional                                                                             Circular Shift                   Inner code                                           interleaver                                                        insertion unit (green)
                                                        8xCW with Hamming
                                      Convolutional                                                                             Circular Shift                   Inner code
                                           interleaver                                                                                       interleaver.

   May 2023                                                          IEEE P802.3dj task force                                                       10

## Page 11

Equivalent representation of the proposed change
assuming 8 lanes as shown in patra_3dj_01b_2303.pdf


                                         Convolutional                                                                                Circular Shift                 Padding bits Insertion               Inner code
                                              interleaver


                                         Convolutional                                                                                Circular Shift                 Padding bits Insertion               Inner code
                                              interleaver



                                         Convolutional                                                                                Circular Shift                 Padding bits Insertion               Inner code
                                              interleaver


                                         Convolutional                                                                                Circular Shift                 Padding bits Insertion               Inner code              Hamming
                                              interleaver                                                                                          codeword
                                                                                                                                                                           interleaver

                                                                                                                                 Round robin
                                         Convolutional                                                                                       2b from each                                                                                Circular Shift                 Padding bits Insertion               Inner code
                                              interleaver                                                                                                  branch


                                         Convolutional                                                                                Circular Shift                 Padding bits Insertion               Inner code
                                              interleaver




                                         Convolutional                                                                                Circular Shift                 Padding bits Insertion               Inner code
                                              interleaver


                                         Convolutional                                                                                Circular Shift                 Padding bits Insertion               Inner code
                                              interleaver

   May 2023                                                          IEEE P802.3dj task force                                                       11           * 120 padding bits per FEC_i lane

## Page 12

Simple data stream on PMD
 • From two types of streams:

                    8-way Interleaver (3264 CWs)                                              Non-interleaver pad (384 bits)                    8-way Interleaver (3264 CWs)





MSB       0   0   0   0   0   0   0   0              124 124 124 124 124 124 124 124 126 126 126 126 126 126 126 126    0   2   4   6               34  36  38  40  42  44  46  48  50  52  54  56  58  60  62                  366 368 370 372 374 376 378 380 382   0   0   0   0   0   0   0   0
LSB        1   1   1   1   1   1   1   1              125 125 125 125 125 125 125 125 127 127 127 127 127 127 127 127    1   3   5   7     FS35  37  39  41  43  45  47  49  51  53  55  57  59  61  63                  367 369 371 373 375 377 379 381 383   1   1   1   1   1   1   1   1

 • To single type of stream:


                   8-way Interleaver (8704 CWs)                                        8-way Interleaver pad (1024 bits)                  8-way Interleaver (8704 CWs





MSB       0   0   0   0   0   0   0   0              124 124 124 124 124 124 124 124 126 126 126 126 126 126 126 126    0   0   0   0           6   6   6   6   6   6   6   6   8   8   8   8   8   8   8   8                  124 126 126 126 126 126 126 126 126    0   0   0   0   0   0   0   0
LSB        1   1   1   1   1   1   1   1              125 125 125 125 125 125 125 125 127 127 127 127 127 127 127 127    1   1   1   1           7 FS7   7   7   7   7   7   7   9   9   9   9   9   9   9   9                  125 127 127 127 127 127 127 127 127    1   1   1   1   1   1   1   1



                                         FS                            Pad bits (TBD)*No proposed changes in Frame
Sequence size (48 bit) and content

        May 2023                                                          IEEE P802.3dj task force                                                       12

## Page 13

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

Number of encoder/decoder          Additional inner-FEC               Can be optimal (reuse of inner-FEC
Power/Area                        encoders/decoders required for the   and interleaver)
                                pad bits


 May 2023                                                          IEEE P802.3dj task force                                                       13

## Page 14

Summary

• Proposal: change the pad block to 1024 bits (8 Inner FEC CWs) and
  insertion period to 8704 CWs, in addition to Hamming interleaver
  protection.
• Content of the bits for backchannel (message field) remains TBD





May 2023                                                          IEEE P802.3dj task force                                                       14

## Page 15

Appendix A: Padding bits





May 2023                                                          IEEE P802.3dj task force                                                       15

## Page 16

Padding Specification

• 1024 bits = 8 CW using the same inner-FEC code (128,120)
     • Payload bits = 960 (=120B), Parity = 64 bits




                           120b        8b         120b        8b                         120b        8b


• 120B data bytes composed as follows:*
     • 6-byte frame sync field
     • Remaining 912 bits are scrambled with PRBS13
            • 112 Byte Message field
            • CRC8 or stronger
     • The message field (details to be specified) can be used to convey link and signal-related
      information, such as receiver state, channel pulse response, FEC stats, etc.


*Same as patra_3dj_01b_2303.pdf Appendix A, with 114 Bytes instead of 39 Bytes for “Byte Message Field and CRC
protection”



   May 2023                                                          IEEE P802.3dj task force                                                       16

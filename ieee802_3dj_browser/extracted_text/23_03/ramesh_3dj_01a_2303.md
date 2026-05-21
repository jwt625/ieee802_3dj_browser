# Reliability Analysis of In-Band Signaling Message Fields for 200G proposal with inner code

## Page 1

Reliability Analysis of In-Band Signaling Message
Fields for 200G proposal with inner code


                Authors:

                Sridhar Ramesh, Maxlinear
              Henry Wong, Alphawave Semi



 March 6, 2023

## Page 2

Supporters list:

Will Bliss, Broadcom
Drew Guckenberger, Maxlinear
Tony Chan Carusone, Alphawave Semi





                                                                                                                                 2

## Page 3

Outline

Recap of in-band signaling field : Size, Content, Bit-rate, Protection scheme
Existing methodology of MTTFPA calculation
• IEEE 802.3df task force, Beyond 800G study group
Analysis of MTTFPA vs probability of successful transmission for in-band
signaling field for worst case BER scenarios
Strategies to improve reliability of transmission
     • Various repetition codes with PV (“plurality voting”) criterion
Proposal for baseline or default setting of repetitions and PV
     • 15 repetitions of in-band message, 6/15 plurality voting at receiver
Summary
•  Plurality voting scheme achieves both reliability of transmission and MTTFPA
     • BER=4.8E-3, HD Hamming, 15 repetitions, 6/15 PV criterion



                                                                                                                              3

## Page 4

Recap of In-Band Sync and Signaling Field (IBSF)


 Interleaved   Interleaved                                          Interleaved Hamming    Hamming                                 Hamming           Framing Codeword   Codeword                                Codeword #3264      Sequence    #1          #2


   128b       128b                   128b     FS            128b       128b


                                                         IBSF
                                                                      IBSF Frag 2    IBSF Frag 3                                                    FragmentPAD11 (128b)    PAD2      PAD3

                           3264*128+384 = 418,176 bits

• Hitherto referenced as “Padding Field”, the inserted 384-bit field is henceforth
 termed “In-Band Signaling Field” to signify its actual usage


                                                                                                                              4

## Page 5

Recap of In-Band Sync and Signaling Field (IBSF) – Cont’d
 • 384 bits = 3 CW using 128, 120 code
     • Payload bits = 360 (=45 B), parity = 24 bits

 • 45 data bytes composed as follows
     • 6 byte frame sync field (same as 200G/400G PCS AM, offers DC balance & hardware reuse):
         • 0x9A4A2665B5D9
     • Remaining 312 bits are scrambled with PRBS13, using generator polynomial X13 + X12 + X2 + X
    + 1, seed reset to 0xCCC for start of each 312 bit instance):
        • 38 byte Message field – Start of scrambling with PRBS
                                         MTTFPA of message field is analyzed                     • 8 bit message index (8 bit counter 0 to 255)
                     • 8 bit message type (see slides 4 & 5)                             here
                     • 36 bytes message content
        • 1 byte CRC8 (calculated on previous 38 bytes) – polynomial is X8+X5+X4+1
 • The 38-bytes message field (details to be specified) can be used to convey
   link and signal-related information, such as receiver state, channel pulse
  response, FEC stats, etc

                                                                                                                                   5

## Page 6

Terminology used

 • Successful transmission: Event where receiver decodes all the data of
   transmitted message correctly, and recognizes correct reception
      • This is the most desired outcome for transmitted messages
 • Success Rate: Probability of successful transmission of message sequence
 • Detected error: Event where receiver recognizes its inability to correctly
   receive and decode the received message
      • May occur in an error-prone channel, but can be overcome with retransmissions
 • Undetected error: Event where receiver incorrectly believes the packet is
  decoded correctly, despite errors in reception and decoding
      • MUST never occur in practice, and we try to drive its probability of occurrence to 0.
      • Egs. Undetected errors during decoding of a FEC protected transmission
 • MTTFPA : Mean elapsed time from when transmission of messages begins
   until the first occurrence of an undetected error




                                                                                                                                   6

## Page 7

Methodology for MTTFPA calculation

• A good reference in IEEE 802.3df when using KP4 FEC


                                                                      Generated an easy-to-see formula based off this Eugene’s contribution.
                                                                              Note: This contribution is intended for “Stateless 64/66B encoding”, but
                                                       MTTFPA is part of the essential component to support this contribution.
   https://www.ieee802.org/3/df/public/22_12/opsasnick_3df_01a_2212.pdf





• MTTFPA calculated based on error in transmission not detected in the PHY





                                                                                                                              7

## Page 8

Same methodology here

• Almost identical MTTFPA equation expressed in the same form
• MTTFPA reference: IEEE Beyond 400GE (pre-802.3df) when using KP4


      https://www.ieee802.org/3/B400G/public/21_03/wang_b400g_01a_210315.pdf





• Again, MTTFPA is calculated based on error in transmission that is not
  detected; this may affect certain link configurations triggering off in-band
 messages
                                                                                                                              8

## Page 9

Calculate error in transmission that is not detected – for IBSF

• Adopt the existing criteria for in-band signaling field, with the following error
  protection:
     • Hamming(128,120) coding, CRC-8, and repetition coding of signaling field

• This analysis illustrates step-by-step:
     • 1. Given an input BER, calculate corresponding CER (codeword error rate)
     • 2. Using CER, calculate success rate when repetition of transmission is used
     • 3. From success rate, calculate the failure rate (i.e., error) in transmission
           • Highlight the importance of proper PV (plurality voting) criterion as used in repetition
     • 4. From failure rate, calculate “false positive” rate in repetition of transmission
           • For example, in 2/3 PV scheme, 2 padding codewords wrong in the same way is regarded as
          success, but is in fact a “false positive”
     • 5. From false positive rate (per padding codeword): (1) extend the calculation to 3 padding
     codewords in every 3264 codewords, (2) include “CRC-8 escape”, and calculate the final
    MTTFPA. Lastly, compare with age of universe = 13.8 billion years (1.38E10 years)

                                                                                                                              9

## Page 10

Statistical Analysis
• Assume worst-case link BER = 4.8E-3
• Hamming(128,120)
     • Consider hard decision: able to correct 1 bit error in 128-bit codeword
• 128-bit codeword as 1 in-band signaling codeword (with 3 in-band signaling
 codewords sent every 3264 AUI payload codewords, or roughly 1.8 us)
• With repetition & PV, both Success Rate and MTTFPA targets can be met


             CRC8 escape vs Raw BER
    1.00E-04
                                                                        1.81E-05    1.00E-05

    1.00E-06
                                                  5.32E-07
    1.00E-07                                1.35E-07
                                      2.37E-08
    1.00E-08
                                 2.34E-09
    1.00E-09

    1.00E-10               7.97E-11
                                                                                                                                Success Rate Threshold    1.00E-11

    1.00E-12
                     2.04E-13    1.00E-13
         0.00E+00   2.00E-03   4.00E-03   6.00E-03   8.00E-03   1.00E-02   1.20E-02

                                                                                                                              10

## Page 11

Summary

• Using HD Hamming(128,120) coding of IBSF and applying CRC-8, as in
   https://www.ieee802.org/3/dj/public/23_01/23_0206/farhood_3dj_01a_230206.pdf
     • Repetition of in-band signaling messages
     • MTTFPA calculation methodology referencing IEEE 802.3df (Dec 2022)
          https://www.ieee802.org/3/df/public/22_12/opsasnick_3df_01a_2212.pdf
     • Extension of this methodology to Hamming, repetition, and PV criterion as shown here
• We have calculated:
     • MTTFPA of in-band signaling bits that meets AoU (age of universe) by using Hamming(128,120)
      encoding & CRC-8 protection with 15 repetitions in 6/15 PV criterion
     •  All detailed calculations are made available in the appendix
• Baseline setting of 15 repetitions and 6 out 15 PV is recommended
• Full flexibility exists in selecting parameters:
     • Repetition can be autonomously set by transmitter, and updated with or without negotiation with
       receiver, based on prevailing BER.
     • PV scheme can be determined by receiver, based on BER.




                                                                                                                                      11

## Page 12

Appendix





                                                                        12

## Page 13

Step 1: Use BER to calculate CER (for HD Hamming)

• Given input BER=4.8E-3
• A) Consider HD Hamming
     • Calculate CER (that is, Hamming codeword error, with 2b errors or more in a codeword)





                                                             • CER (with 2b errors or more) = 0.1263





                                                                                                                              13

## Page 14

Step 1: Use BER to calculate CER (for SD Hamming)

• Given input BER=4.8E-3
• A) Consider SD Hamming
     • Calculate CER (that is, Hamming codeword error, with 4b errors or more in a codeword)
     • The calculation of CER for SD Hamming is carried out in a similar way, except that CER is
      calculated as:





                                                             • CER (with 4b errors or more) = 3.53E-3





                                                                                                                              14

## Page 15

Step 2. General calculation of success rate in repetition of
transmission

• As a simple example, there are 3 repetitions, at least 2 out of 3 repetitions are
  ‘success’, 1 ‘fail’
     • Plurality voting criterion is 2/3
           • Calculate probability (at least 2 out of 3 success)

Step 3. General calculation of failure rate in repetition of transmission

• Calculate failure rate = (1 – success rate)
     • That is, calculate probability that failed the PV 2/3 success criterion


• This is for conceptual illustration. See 15 repetitions later in the slides for
  practical usage.




                                                                                                                              15

## Page 16

Step 4. General calculation of “false positive” rate in repetition of
transmission

• Definition of false positive: For example, in the “2/3 PV criterion”, when two
  transmissions are wrong in the same way (i.e., identical bits but both are
  wrong).
     • E.g., in SD Hamming that can correct 3 bits. Since we care about the case when the
      transmission is wrong, e.g., having 4 error bits. Then, there are two in-band signaling
     codewords that have the same 4 wrong bits.
     • The decoder cannot detect these 4 error bits. But they are regarded as ‘correct’ since it
       satisfies the 2/3 PV criterion. It is a “false positive”.

• PV accepts an incorrect codeword with this probability:
     • A. 2 codewords are wrong in the 3 repetitions
     • B. These 2 codewords have the exact same wrong bits
     • Probability of “false positive” in the 2 out of 3 wrong codewords = P(A) * P(B).
     • Probability of “false positive” in the 3 out of 3 wrong codewords << P(A) * P(B).
     • For this document, let’s assume Prob. (false positive in 2/3 PV criterion) = P(A) * P(B).




                                                                                                                              16

## Page 17

Step 4. General calculation of “false positive” rate in repetition of
transmission

• For PV 2/3 criterion
     • PV 2/3 criterion = For correct acceptance, 2 out of 3 codewords need to be the same
     • Not considering 3 codewords wrong here, probability is decreasing
     • P(A) = probability (any 2 codewords are wrong in 3 repetitions)
     • P(B) = probability (the 2 codewords have the same 2 bits of error in HD, or same 4 bits of error
       in SD)
     • ”False positive” rate = P(A) x P(B)

• For PV 6/15 criterion
     • PV 6/15 criterion = For correct acceptance, 6 out of 15 codewords need to be the same
     • Not considering 7, …, 15 codewords are wrong here, probability is decreasing
     • P(A) = probability (any 6 codewords are wrong in 15 repetitions)
     • P(B) = probability (the 6 codewords have the same 2 bits of error in HD, or same 4 bits of error
       in SD)
     • ”False positive” rate = P(A) x P(B)





                                                                                                                              17

## Page 18

Detailed example: Calculate failure rate in repetition of transmission
using 15 repetitions (using 6/15 PV criterion)



• P(A)





                                                                                                                              18

## Page 19

Detailed example: Calculate “false positive” in repetition of
transmission using 15 repetitions (using 6/15 PV criterion)





• P(B)




• P(A) x P(B)


                                                                                                                              19

## Page 20

Step 5. Example 1: Calculate MTTFPA for SD Hamming, but only use
2/3 PV criterion with 3 repetitions

Conditions in Example 1:
SD Hamming can correct up to 3 bits, but repetition 3x, using 2/3 PV criterion
• Smallest packet size = 3 in-band signaling codewords = 3x128 bits = 384 bits
     • 3 in-band signaling codewords are sent in every 3264 codewords
     • On average, there is 1 in-band signaling codeword every 1088 codewords
     • Since all the analysis before is based on 1 in-band signaling codeword=128 bits, the MTTFPA
      time length calculated from the calculated probability will be extended by a factor of 1088
• Probability of CRC-8 escape = 1.35e-7
     • Ref: PaddingErrProbCalcs Excel from Sridhar
            • Provides a plot of CRC escape vs. raw input BER
• MTTFPA = Packet size duration / SD Hamming false positive escape with only 2/3 PV
 3 repetitions / CRC-8 escape
     • (128 / 226e9) * 1088 / (1.4549e-13) / (1.35e-7)sec ~1e6 years
     • Can provide details of calculation for SD Hamming escape (with 2/3 PV using 3 repetitions),
      which is similar in calculation on pages 12, 13
• MTTFPA not OK although with SD Hamming but only 3 repetitions with 2/3 PV
  criterion



                                                                                                                              20

## Page 21

Step 5. Example 2: Calculate MTTFPA for HD Hamming, but has 8/15
PV criterion with 15 repetitions

Conditions in Example 2:
HD Hamming can correct up to 1 bit, but repetition 15x, using 8/15 PV criterion
• Smallest packet size = 384 bits (same as Example 1)
     • 3 in-band signaling codewords are sent in every 3264 codewords
     • On average, there is 1 in-band signaling codeword every 1088 codewords
     • Since all the analysis before is based on 1 in-band signaling codeword=128 bits, the MTTFPA
      time length calculated from the calculated probability will be extended by a factor of 1088
• Probability of CRC-8 escape = 1.35e-07 (same as Example 1)
     • Ref: PaddingErrProbCalcs Excel from Sridhar
            • Provides a plot of CRC escape vs. raw input BER
• MTTFPA = Packet size duration / HD Hamming false positive escape with 8/15 MV 15
  repetitions / CRC-8 escape
     • (128 / 226e9) * 1088 / (5.4145e-34) / (1.35e-7)sec ~2.7e26 years
     • Can provide details of calculation for HD Hamming escape (with 8/15 MV using 15 repetitions),
      which is similar in calculation on pages 12, 13
• MTTFPA is OK with HD Hamming using 15 repetitions with 8/15 PV criterion




                                                                                                                              21

## Page 22

Step 5. Example 3: Calculate MTTFPA for HD Hamming, but has 6/15
PV criterion with 15 repetitions (a detailed example)





                                                                                                                              22

## Page 23

Step 5. Example 3: Calculate MTTFPA for HD Hamming, but has 6/15
MV criterion with 15 repetitions

Conditions in Example 3:
HD Hamming can correct up to 1 bit, but repetition 15x, using 6/15 PV criterion
• Smallest packet size = 384 bits (same as Example 1)
     • 3 in-band signaling codewords are sent in every 3264 codewords
     • On average, there is 1 in-band signaling codeword every 1088 codewords
     • Since all the analysis before is based on 1 in-band signaling codeword=128 bits, the MTTFPA
      time length calculated from the calculated probability will be extended by a factor of 1088
• Probability of CRC-8 escape = 1.35e-7 (same as Example 1)
     • Ref: PaddingErrProbCalcs Excel from Sridhar
            • Provides a plot of CRC escape vs. raw input BER
• MTTFPA = Packet size duration / HD Hamming false positive escape with 6/15 PV 15
  repetitions / CRC-8 escape
     • (128 / 226e9) * 1088 / (5.3200e-24) / (1.35e-7)sec ~2e16 years
     • Details of calculation for HD Hamming escape (with 6/15 PV using 15 repetitions), have been
      provided on pages 12, 13, 16
• MTTFPA is OK with HD Hamming using 15 repetitions with 6/15 PV criterion




                                                                                                                              23

## Page 24

Codeword success rate for 15, 14, 13, …, 6 correct codewords





                                                                                                                              24

## Page 25

Success rate in the PV repetition scheme (two cases)





• Depending on the definition of PV acceptance criterion, the lower the codeword # (i.e., 6) considered as
  acceptance, the higher the success rate, since there are more scenarios considered as “success” in the in-
  band messaging transmission
•   It therefore is a balance with False Positive rate. Conversely, the lower the codeword # (i.e., 6 here), the higher
  the False Positive rate
• But since the False Positive rate for 6/15 is already low enough to meet MTTFPA, the balance to 6/15 is a
  good way comparing to 8/15, since “success rate” having five 9’s is achieved here
• Since 6 codeword success is already >3 in-band messaging codeword, it should have included the 3-codeword
  messaging scenario                                                                                                    25

## Page 26

Success rate in the PV repetition scheme (PV 2/3 repetition)





• This is the case with only PV 2/3 where maximum # of codeword transmission is 3.
  That also covers the case with 3 in-band messaging codeword
• The success rate here is obviously lower than the 15 repetition cases (in the last
  slide) – less repetition, less reliable in transmission

                                                                                                                              26

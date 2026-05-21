# DER0 for 200 Gb/s per lane backplane and copper cable PHYs

## Page 1

DER0 for 200 Gb/s per lane
backplane and copper cable PHYs


             Adam Healey, Cathy Liu
                  Broadcom Inc.
              IEEE P802.3dj Task Force
                November 2023 (r1)

## Page 2

Introduction

• DER0 is the target detector error ratio used for the calculation of Channel
  Operating Margin (COM)
• It should correspond to the performance required for the link to meet the
 Frame Loss Ratio (FLR) requirement
• This presentation seeks to justify a choice of DER0 for 200 Gb/s per lane
 backplane and copper cable PHYs





IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                           2

## Page 3

An important question

• DER0 = 1e−4 has commonly been used to calculate COM for 200 Gb/s
  per lane backplane and copper cable PHYs
• The same value has been used for prior generations of these PHYs


• However, the multiplexing scheme for a 200 Gb/s lane is different from
 what was used in prior generations
• The changes are expected to have a positive impact on performance
• In addition, the relationship between DER0 and the PAM-4 symbol error
  ratio has recently been clarified (see kirkland_3dj_elec_01_230406)

• Considering these developments, what value of DER0 is appropriate for
  these new PHYs?



IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                           3

## Page 4

First, some terminology...


Symbol     Description
DER        Detector error ratio
DER0        Target detector error ratio
SER1        Probability of a PAM-4 symbol error event i.e., the initial error in an error burst
SNR         Signal-to-noise ratio corresponding to SER1 (or BER1)
a             Probability of PAM-4 symbol error given an error in previous symbol
SER       PAM-4 symbol error ratio that would be observed in a measurement
BER1        Probability of a bit error event i.e., the initial error in a burst
BER          Bit error ratio that would be observed in the measurement





    IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                           4

## Page 5

Relationship between terms for PAM-4

SER1 = 1.5 DER               See back-up for detailed explanation

       3     SNR
SER1 =    erfc                   Normalize SNR to PAM-4 signal power (5)       4        10

SER = SER1 / (1 −a)             Average length of a burst is 1 / (1 −a), 0 < a < 0.75

SER = 2 SER1               When precoding is used (regardless of a)

BER1 = SER1 / 2 = 0.75 DER      Gray mapping, 1 bit error per PAM-4 symbol error

BER = SER / 2 = BER1 / (1 −a)    Average BER as measured by an error checker

BER = SER = 2 BER1          When precoding is used

IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                           5

## Page 6

More terminology

• See brown_3dj_01a_2303
                                     PMD link                                                                                NOTE: Type 1 example


 or XS                                                                                                 or XS
 RS          PCS  PMA                            PMA   PMD                                                   PMD   PMA                           PMA   PCS  RS    DTE                                                                                                                                                    DTE


 PHY type  Forward Error Correction (FEC) approach
     1       Single code spans one or more Attachment Unit Interfaces (AUI) and the PMD link
     2      Outer code spans one or more AUIs and the PMD link
              Inner code provides additional protection for the PMD link
     3       Single code dedicated to the PMD link (no AUIs, but extenders may still be used)

• Backplane and copper cable PHYs may not be Type 2 (refer to May 2023
 motion #6)
• However, it was not decided whether they are Type 1 or Type 3

IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                           6

## Page 7

Multiplexing scheme for 200 Gb/s lanes

• Baseline proposals ran_3dj_01a_2303 and he_3dj_02a_2307 result in the
  following multiplexing pattern on each 200 Gb/s PMD and AUI lane


                                                                                               10-bit symbol


                                                                          A        Gray
                                                                          B       mapping


                 3 10-bit symbols between symbols from the same codeword    5 PAM-4 symbols

• This is referred to as “CI4+SM” on subsequent slides





IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                           7

## Page 8

PMD link DER0 when there are no AUIs


                        or XS                 200 Gb/s per lane                    or XS
                        RS                                            PCS  PMA   PMD                                                   PMD   PMA   PCS  RS                                       DTE                                                                                       DTE




        PMD link CI4+SM, no AUIs                                  PMD link CI4+SM, no AUIs

a                 0          0.75 (precoded)

DER0            3.8e−4           2.3e−4

BER1            2.8e−4           1.7e−4                   FLR(max.) = 6.2e−11

SNR, dB          17.5              17.8





     IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                           8

## Page 9

Add 200 Gb/s per lane AUI chip-to-chip (C2C)

              200 Gb/s                                                 200 Gb/s
or XS             per lane                 200 Gb/s per lane                    per lane             or XS
RS         PCS  PMA                            PMA   PMD                                                   PMD   PMA                           PMA   PCS  RS   DTE                                                                                                                                                    DTE


• Assume each PHY may optionally include one AUI C2C
• DER0 for 200 Gb/s per lane AUI C2C was set to 0.67e−5 when the PHY
  also includes an AUI C2M (chip-to-module) (21 September 2023 motion
  #1)
• In this application, AUI C2M is not applicable but it is assumed that DER0
  for AUI C2C is unchanged





IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                           9

## Page 10

PMD link DER0 with 200 Gb/s per lane AUIs

                 200 Gb/s                                                 200 Gb/s
   or XS             per lane                 200 Gb/s per lane                    per lane             or XS
   RS              PCS  PMA                            PMA   PMD                                                   PMD   PMA                           PMA   PCS  RS        DTE                                                                                                                                                    DTE



     PMD link CI4+SM, a = 0.75 (precoded)
           AUI CI4+SM, DER = 0.67e−5                             PMD link CI4+SM, a = 0.75 (precoded)

AUI a             0          0.75 (precoded)

DER0            2.2e−4           2.1e−4

BER1            1.6e−4           1.5e−4

SNR, dB          17.9              17.9





     IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          10

## Page 11

What about 100 Gb/s per lane AUI C2C?

              100 Gb/s                                                100 Gb/s
                 per lane                                                         per laneor XS                                   200 Gb/s per lane                                        or XS
RS         PCS  PMA                            PMA   PMD                                                   PMD   PMA                           PMA   PCS  RS   DTE                                                                                                                                                    DTE

• Refer to IEEE Std 802.3ck-2022 Annex 120F
• Per Table 120F−8, DER0 is 1e−5 (corresponding to BER1 = 0.75e−5)
• Per Table 120F−5, a receiver lane is required to achieve a FEC symbol
  error ratio no greater than 1e−4
• However, the FEC symbol error ratio definition appears to be incorrect
  (see back-up)
• 120F.3.2.4 i) suggests BER = 1e−5 is acceptable
   [...] it is permissible to use the PRBS31Q pattern as described in 120.5.11.2.2 and bit
  error ratio testing. In this case the required bit error ratio is equal to the required FEC
  symbol error ratio divided by 10.


IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          11

## Page 12

Assessing the impact of 100 Gb/s per lane AUIs

• The following multiplexing pattern would appear on the AUI for 200 and
 400 Gb/s Ethernet

                                 4 interleaved 10-bit symbols from 2 codewords


                                                                          A        Gray
                                                                          B       mapping

                                                              PAM-4 symbol

• This is referred to as “CI2+BM4” on the following slide
• PMA adjacent to the PMD converts the multiplexing pattern to “CI4+SM”
  for the PMD link
• The AUI receiver requirement can be met with DER = 1.33e−5 and a = 0
  or with DER = 0.67e−5, a = 0.75, and precoding





IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          12

## Page 13

PMD link DER0 with 100 Gb/s per lane AUIs

                 100 Gb/s                                                100 Gb/s
                    per lane                                                         per lane   or XS                                   200 Gb/s per lane                                        or XS
   RS              PCS  PMA                            PMA   PMD                                                   PMD   PMA                           PMA   PCS  RS        DTE                                                                                                                                                    DTE




                                                       PMD link CI4+SM, a = 0.75 (precoded)

AUI DER        1.33e−5          0.67e−5

AUI a             0          0.75 (precoded)

DER0            2.2e−4           2e−4

BER1            1.6e−4           1.5e−4                 AUI CI2+BM4, DER = 0.72e−5, a = 0.75 (precoded)

SNR, dB          17.9              17.9





     IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          13

## Page 14

Summary and conclusions                                      Gaussian distribution of
                                                                                               noise and interference
• DER0 = 2e−4 can be used for 200 Gb/s per lane
 backplane and copper cable PHYs
• About 0.4 dB improvement in COM compared to
 DER0 = 1e−4
• 200 Gb/s per lane backplane and copper cable
                                                                                                                           0.43 dB PHYs can be classified as Type 1 PHYs
• One instance of AUI C2C can be included while
   still meeting the FLR requirement





IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          14

## Page 15

Back-up slides





IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          15

## Page 16

Relationship between DER0 and SER1

• DER is the cumulative distribution of noise    • L is the number of signal levels i.e., PAM-L
  and interference as a function of amplitude                                                            • For L > 2, two threshold crossings must be
• y0 is the amplitude for which DER is equal     considered for the inner signal levels
  to DER0                                                            • There are 2(L − 1) ways to make an error
• Ani is the magnitude of y0                    over L signal levels
• COM = 20 log10(As / Ani)                           • SER1 = 2(1 − 1/L) DER
                                                            • For L = 2, SER1 = DER but not for L > 2




                        y0


                                                                          6 “tails” to count

       P(y0) = DER0             P(y) → 1 as y increases        P(y0) / 4 = DER0 / 4


                                                                                       As = 1
IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          16

## Page 17

100 Gb/s per lane AUI C2C receiver requirements

• Table 120F−5 note a)
  The FEC symbol error ratio is measured in step 10) of the receiver interference tolerance method
  defined in 93C.2
• 93C.2 step 10)
  Measure the FEC symbol error ratio on the receiver under test using the errored symbol counter,
  FEC_symbol_error_counter_i, where i is the lane number of the receiver under test.
• 119.3.4
  FEC_symbol_error_counter_i (where i=0 to 7 for the 200GBASE-R PCS and i=0 to 15 for the
  400GBASE-R PCS) are 32-bit counters that count once for each 10-bit symbol corrected on PCS
  lane I when align_status is true.
• 172.3.4 (IEEE P802.3df/D3.1)
  FEC_symbol_error_counter_i (where i=0 to 31 for the 800GBASE-R PCS) are 32-bit counters that
  count once for each 10-bit symbol corrected on PCS lane i when align_status is true.





IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          17

## Page 18

Interpretation of requirements

• FEC_symbol_error_counter_i corresponds to PCS lane i
• However, the receiver test is performed on physical lane j which includes
 4 PCS lanes
• 93C.2 step 10) instructs the user to measure FEC symbol error ratio using
 FEC_symbol_error_counter_i where i is set to the physical lane number j
• Physical lane j may not even include PCS lane i
• The FEC symbol error ratio measurement will miss errors on 3 or 4 of the
 4 PCS lanes included in physical lane j
• The Annex 120F FEC symbol error ratio requirement appears incorrect so
  the equivalent BER requirement is considered instead
• Note that Clause 162 was modified in a manner that appears to recognize
  this issue while Clause 163 and Annex 120F were not




IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          18

## Page 19

Clause 162 receiver requirements

• Table 162–16 note a)
  See 162.9.5.3.5 for definition of FEC symbol error ratio.
• 162.9.5.3.5
  Symbol error ratio is measured using the per-lane FEC symbol error counters (see 91.6 or 161.6) in
  the adjacent FEC sublayer, or the per-lane PCS symbol error counters (see 119.3.1) in the adjacent
  PCS, as appropriate.
  The FEC symbol error ratio is defined as the sum of the symbol error counters on all lanes divided
  by the number of symbols transmitted on all lanes, which may be estimated from the test time.
    [...]
  NOTE—If noise is applied to each of the n lanes one at a time, results of the n measurements are
  summed to yield the FEC symbol error ratio. The result may need to be corrected based on the
  FEC symbol error ratio with no noise added on any lane.





IEEE P802.3dj Task Force, November 2023 (r1)                                                                                                          19

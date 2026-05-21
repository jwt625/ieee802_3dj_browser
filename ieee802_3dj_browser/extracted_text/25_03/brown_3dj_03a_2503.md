# Update

## Page 1

802.3dj D1.4
        Comment Resolution
         Common Track


                Matt Brown (Alphawave Semi), 802.3dj Chief Editor
            Adee Ran (Cisco), 802.3dj Electrical Track Lead Editor
                           Mike Dudek (Marvell)





March 2025                                                      IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the various common track comments.





March 2025                                                      IEEE P802.3dj Task Force                                                                2

## Page 3

Error ratio



                   Comments 132, 133, 155





March 2025                                                      IEEE P802.3dj Task Force                                                                3

## Page 4

Error ratio
 Comment #155





                                                                            This comment expresses concern that the PHY and
                                                 PMD receiver error ratio expectations in 180.2, etc., are
                                                                              not sufficiently defined. Need to define the expectation at
                                                                              the input.

                                                               The posted proposed responses addresses by also
                                                                                  pointing out that this is with a compliant input signal.

                                                                            This should also apply to clauses 178 and 179.





March 2025                                                      IEEE P802.3dj Task Force                                                                4

## Page 5

Error ratio
  Comment 132





                                                          174A.7 Error ratio tests for 200 Gb/s per lane ISLs
                               …
                                                                       174A.7.1.7 Block error ratio method for a single lane using PMA-based measurements
                                   … (procedure using the value of BERadded)
                                                                   The expected block error ratio is met if the measured value on each lane is less than the codeword error
                                                                                               ratio limit specified in 174A.4 for an xMII Extender or 174A.5 for a PHY-to-PHY link.

Summary: The comment notes that D1.4 it is difficult to find
the block error ratio specification from the reference to
174A.7.
The suggested remedy is to add the value 1.45e-11 to the
text in 178.2 and corresponding subclauses in other PMDs.

(Note: the specific value 1.45e-11 is not stated in 174A.7 -
instead, 174A.7.1.7 points to 174.5).




   March 2025                                                      IEEE P802.3dj Task Force                                                                5

## Page 6

Error ratio
  Comment 133





Similar to #132 but for PHY receiver instead of PMD receiver.
The referenced subclause 174A.8 is similar in length and
detail to 174A.7.

The suggested remedy is to point to 174A.8.1.4, which
includes an expected block error ratio value (identical to the
FEC codeword error ratio stated in 174A.5).





   March 2025                                                      IEEE P802.3dj Task Force                                                                6

## Page 7

Error ratio
 Comments 132, 133, 155


   Editor’s recommendation


   Change the text in 178.2 and 179.2 as follows:
   178.2 Error ratio allocation
  A complete PHY is expected to meet the frame loss ratio specifications in 174A.5.
   With a compliant input signal, a PMD receiver is expected to meet the block error ratio of 1.45x10-11 (see 174A.5) specifications
    in 174A.7, measured at the PMA adjacent to the PMD using the method described in 174A.7, with BERadded equal to 1.6 × 10−5.
   With a compliant input signal, a PHY receiver is expected to meet the block error ratio of 1.45x10-11 (see 174A.5) specifications
    in 174A.8, measured at the PCS using the method described in 174A.8, with BERadded equal to 8 × 10−6.


   Apply similar changes, as appropriate, in 180.2, 181.2, 182.2, 183.2, 185.2, 176C.2, 176D.2; keeping the existing
   values for BERadded and block error ratio (which may be different).


   To align it with 174A.7.1.7, change the last paragraph in 174A.8.1.4 as follows:
   The measured block error ratio is expected be less than 1.45 × 10–11 the codeword error ratio limit specified in 174A.5.


   Implement with editorial license.


March 2025                                                      IEEE P802.3dj Task Force                                                                7

## Page 8

Pattern Generators and Checkers for
    PMA and xBASE-R Inner FEC
    Comments 123, 26, 27, 116, 170, 171, 169
        Expansion on dudek_3dj_01_2503





March 2025                                                      IEEE P802.3dj Task Force                                                                8

## Page 9

Functional requirements from black box perspective (background, not proposal)
   (note that PRBS31Q is PRBS31 gray mapped)



       Functional capability         For an Clause 176 PMA above a     For a Clause 176 PMA above a    For a Clause 177 PMA or a Clause
                                      Clause 177 Inner FEC       KR/CR PMD or an AUI component    177 Inner FEC above an IMDD
                                                                       or for a Clause 176 PMA below an              optical PMD
                                                                     AUI component

PAM4 encoding/decoding (precoder                N/A                                required                              required
enabled as required)

PRBS31 generation                                 required                           N/A                            N/A

PRBS31Q generation                            N/A                                required                              required

PRBS13Q/PRBS9Q generation                    N/A                                  optional                      Optional (not PRBS9Q)

Square wave generation                         N/A                            N/A                                  optional

SSPRQ generation                              N/A                            N/A                    Required in Inner FEC (#253)
                                                                                                                           Optional in PMA

PRBS31 checking with block error                   required                           N/A                            N/A
counters

PRBS31Q checking                             N/A                                required                Required (block error counting not
With block error counters                                                                                                 required in Inner FEC)

                                   PMA               PMA            AUI          PMA           Inner FEC

                                                     Inner FEC           E PMD or AUI      PMA        O PMD       O PMD


   March 2025                                                      IEEE P802.3dj Task Force                                                                9

## Page 10

Pattern generation and encoding in PMA or Clause 177 Inner FEC intent
 (background, not proposal)



      PRBS31


                                PAM4 encoder
                                                                          PAM4 encoder

                             Gray map
                                                                                Gray map


                                                 PRBS31Q

                              Precoding (enabled if
                                                                                      Precoding (enabled if                                  required)
                                                                                                required)
        Square wave                                  PRBS31
      SSPRQ                                             Square wave
      PRBS13Q                                 SPRQ
                                                 PRBS13Q

       PROPOSED             ALTERNATE
March 2025                                                      IEEE P802.3dj Task Force                                                               10

## Page 11

Pattern checking and encoding on PMA or Clause 177 Inner FEC intent
 (background, not proposal)




  PRBS31


                         PAM4 decoder                                                                  PAM4 decoder

                         Gray map
                                                                           Gray map


                                               PRBS31Q

                      Precoding (enabled if                                                                              Precoding (enabled if
                               required)                                                                                              required)


                                                  PRBS31


       PROPOSED             ALTERNATE
March 2025                                                      IEEE P802.3dj Task Force                                                                    11

## Page 12

PRBS31 generatorx                                           PRBS31 checkerx




 Squarewave, SSPRQ, PRBS13Q generatorsx





Changes to block
diagrams in
Clause 176.



                                          x Optional, required, or not applicable per <reference to table/text>





   March 2025                                                      IEEE P802.3dj Task Force                                                               12

## Page 13

Changes to block diagram in Clause 177




                                                                                   PRBS31a

                      PRBS31a



      Squarewave, SSPRQ, PRBS13Qa





                               a Optional, required, or not applicable per <reference to table/text>





March 2025                                                      IEEE P802.3dj Task Force                                                               13

## Page 14

Functional block requirements for Clause 176 PMA and Clause 177 Inner FEC



        Functional capability        For a PMA above Clause 177 Inner  For a PMA above a KR/CR PMD or   For a PMA or an Inner FEC above
                                      FEC               an AUI or for a PMA below an AUI        an IMDD optical PMD

 PAM4 encoder/decoder (precoder    N/A                                  required                              required
 enabled as required)

 PRBS31 generator                    required                              required                              required

 PRBS31Q provided by PRBS31      N/A                                   require                               required
 generator + PAM4 encoder

 PRBS13Q/PRBS9Q generator       N/A                                    optional                     PRBS13Q Optional
                                                                                    (PRBS9Q n/a)

 Square wave generator             N/A                            N/A                                    optional

 SSPRQ generator                 N/A                            N/A                               Required for Inner FEC (#253)
                                                                                                                 Optional for PMA

 PRBS31 checker with block error      required                              required                           Required (for Inner FEC, block error
 counters                                                                                                      counter not required)

 PRBS31Q checking provided by      N/A                                  required                           Required (for Inner FEC, block error
 PAM4 decoder + PRBS31 checker                                                                              counter not required)

Annotate these requirements in text
                                   PMA               PMA            AUI          PMA           Inner FEC
or table in 176.7.4, 177.4.9, and
                                                      Inner FEC           E PMD or AUI      PMA        O PMD        PMD
177.5.2 (or other appropriate
location) as editorially appropriate.
   March 2025                                                      IEEE P802.3dj Task Force                                                               14

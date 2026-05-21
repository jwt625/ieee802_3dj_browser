# Update

## Page 1

802.3dj D2.3
        Comment Resolution
              Logic Topics

                 Gary Nicholl (Cisco), Logic Track Lead Editor
                  Matt Brown (Qualcomm), 802.3dj Chief Editor
                Eugene Opsasnick (Broadcom), Logic Editor





January 2026                                                     IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the various logic-topic comments.





January 2026                                                     IEEE P802.3dj Task Force                                                                2

## Page 3

Hi_SER Calculation


                       Comments #3





January 2026                                                     IEEE P802.3dj Task Force                                                                3

## Page 4

Hi_SER Calculation - 1
 Comment #3

   .





January 2026                                                     IEEE P802.3dj Task Force                                                                4

## Page 5

Hi_SER Calculation - 2
 Comment #3

  ●  In Clause 175, hi_ser is asserted when 5560 symbol errors occur
     within a window of 8192 RS-FEC codewords (across all 4 FEC
     decoders)

  ●  The comment is suggesting two possible changes:
        Option 1: Change to 22,240 symbol errors in a window of
        32,768 codewords across all 4 FEC decoders
        Option 2: Change to 5560 symbol errors in a window of
       8192 codewords within each of the 4 FEC decoders and then
         logical-OR the four separate indications to create a single hi_ser
          indication.





January 2026                                                     IEEE P802.3dj Task Force                                                                5

## Page 6

Hi_SER Calculation - 3
 Comment #3



                                        Hi_ser        Hi_ser    AM    AM
                        Hi_ser window   threshold    window      interval   interval
   Port Speed          (codewords)    (symbols)     (ns)       (CWs)    (ns)

  50GbE              8192           6380         838860.8    1k       104857.6

  100GbE (1x100)      8192           5560         419430.4    4k       209715.2

  200GbE             8192           5560         209715.2    4k       104857.6

  400GbE             8192           5560         104857.6    8k       104857.6

  800GbE (per flow)     8192           5560         104857.6    8k       104857.6

   1.6TbE             8192           5560          26214.4    32k      104857.6




January 2026                                                     IEEE P802.3dj Task Force                                                                6

## Page 7

Hi_SER Calculation - 4
 Comment #3

 Editorial suggestion: No change

  ●  The draft is technically correct as written.
  ●  The hi_ser window (8192 codewords) and threshold (5560 symbols)
     are consistent with 100/200/400/800GbE standards.
  ●  The suggested remedy has no technical benefit.
       ○  The suggested remedy makes no change to the percentage of symbol errors to set hi_ser.
       ○  A wider window delays setting hi_ser and increases probability of false packet acceptance.
  ●  The potential implementation savings of the suggested remedy are
      insignificant and do not justify a change at this time in the process.
       ○   Implementations must have a counter to determine the expected AM spacing. This same
            counter can be used to indicate quarter AM periods.





January 2026                                                     IEEE P802.3dj Task Force                                                                7

## Page 8

Inner FEC Error Bin Counters


                      Comment #150





January 2026                                                     IEEE P802.3dj Task Force                                                                8

## Page 9

Inner FEC Error Bin Counters
 Comment #150





January 2026                                                     IEEE P802.3dj Task Force                                                                9

## Page 10

Inner FEC Error Bin Counters
 Comment #150

  ●  Comment #150 points out that the description of error bin_0 is ambiguous. It
     could be interpreted to mean that codewords that are detected as
      "uncorrectable" as well as those with “no errors” should be counted since no
       bits are “corrected” in both of these cases. Uncorrectable codewords have a
     separate counter and should not be double counted.
      ○  This is addressed by changing the terms “corrected bits” to “detected bit errors”
  ●  In addition, the definition is self-contradictory for the last bin. It states that
     bin_k is incremented when exactly k bits are corrected (in error). But also
      states that the last bin is incremented when “k or more bits” are corrected.
  ●  The original proposed change fixed the first issue. As the response was
      refined this week, the second issue came up and is now also addressed.
  ●  The new updated response also affects comment #149 which is in the
      bucket.
      ○  The new response for #150 must superseed the response to comment #149.

January 2026                                                     IEEE P802.3dj Task Force                                                               10

## Page 11

Inner FEC Error Bin Counters - Current definition in 177.5.5
 Comment #150





    Issue 1: CWs with no errors and                     Issue 2: error_bin_3 is defined for
    uncorrectable CWs both correct zero                 both “exactly 3 bits corrected” and
     bits. Fix: Change “k bits corrected” to             when “3 or more bits” are corrected.
    “k bits detected in error”. Also add                       Fix: Separate the definitions for k=0
    additional explanation for bin_0.                         to 2, and for k=3.





January 2026                                                     IEEE P802.3dj Task Force                                                                    11

## Page 12

Inner FEC Error Bin Counters - Current definition in 184.5.7
 Comment #150





    Issue 1: CWs with no errors and                     Issue 2: error_bin_4 is defined for
    uncorrectable CWs both correct zero                 both “exactly 4 bits corrected” and
     bits. Fix: Change “k bits corrected” to             when “4 or more bits” are corrected.
    “k bits detected in error”. Also add                       Fix: Separate the definitions for k=0
    additional explanation for bin_0.                         to 3, and for k=4.





January 2026                                                     IEEE P802.3dj Task Force                                                               12

## Page 13

Inner FEC Error Bin Counters
 Comment #150

 New wording for definition of Inner_FEC_codeword_error_bin_k in
 subclause 175.5.5:


 A set of four 32-bit counters, where k = 0 to 3. When Inner_FEC_sync_status is true, for k = 0 to 2,
  Inner_FEC_codeword_error_bin_k counts once for each codeword received with exactly k bits detected in
  error. Inner_FEC_codeword_error_bin_3 increments when Inner_FEC_sync_status is true and three or more
  bits in an Inner FEC codeword are detected in error and are corrected. For example, if an Inner FEC codeword
  has exactly two bits detected in error, then Inner_FEC_codeword_error_bin_2 is incremented. Note that
  Inner_FEC_codeword_error_bin_0 is only incremented for codewords determined to be correct by the
  decoder (zero detected incorrect bits) and is not incremented for codewords determined to be uncorrectable
 which are counted in Inner_FEC_uncorrected_cw_counter.





January 2026                                                     IEEE P802.3dj Task Force                                                               13

## Page 14

Inner FEC Error Bin Counters
 Comment #150

 New wording for definition of Inner_FEC_codeword_error_bin_k in
 subclause 184.5.7:


 A set of five 32-bit counters, where k = 0 to 4. When alignment_valid is true, for k = 0 to 3,
  Inner_FEC_codeword_error_bin_k counts once for each codeword received with exactly k bits detected in
  error. Inner_FEC_codeword_error_bin_4 increments when alignment_valid is true and four or more bits in an
  Inner FEC codeword are detected in error and are corrected. For example, if an Inner FEC codeword has
  exactly two bits detected in error, then Inner_FEC_codeword_error_bin_2 is incremented. Note that
  Inner_FEC_codeword_error_bin_0 is only incremented for codewords determined to be correct by the
  decoder (zero detected incorrect bits) and is not incremented for codewords determined to be uncorrectable
 which are counted in Inner_FEC_uncorrected_cw_counter.





January 2026                                                     IEEE P802.3dj Task Force                                                               14

## Page 15

Thank you





January 2026                                                     IEEE P802.3dj Task Force                                                               15

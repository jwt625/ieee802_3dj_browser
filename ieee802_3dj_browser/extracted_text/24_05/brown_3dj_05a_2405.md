# Counters for Inner FEC

## Page 1

Clause 177 Inner FEC Counters
        Comments 175, 176, 183, 493

                       Matt Brown, Alphawave Semi





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           1

## Page 2

Supporters


  •  Adee Ran, Cisco
  •  Dave Ofelt, Juniper
  •  Xiang He, Huawei
  •  Gary Nicholl, Cisco





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           2

## Page 3

Introduction


  •  There are four comments against the counters defined for the Inner FEC
     decoder specified in 177.5.3.
  •  There are few improvements to this list of counters.
  •  Some wording could be improvement.
  •   Clarify whether counts is per FEC lane or aggregate.
  •  Define other useful counters(s), e.g.,
       •  Uncorrectable codewords
       •  Bin counters similar to RS-FEC





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           3

## Page 4

Counter comments against D1.0





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           4

## Page 5

Counter definitions in Draft 1.0





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           5

## Page 6

Counter scope


  •  The counter definitions are not clear as to whether they are instantiated per flow, per FEC lane,
      or per aggregate of set of FEC lanes for the PHY.
  •   In many cases, a module may be designed to support various Ethernet rates, so with 1 lane, 2
       lane, 4 lane, or 8 lane.
  •  The is no good reason to implement per flow.
  •    It would therefore be more scalable for the counters to be implemented per FEC lane (not
       flow).
  •   Also, it is likely that one FEC lane, which maps to a PMD lane, could be quite different from
      another. Diagnostics per FEC/PMD lane could be very helpful.
  •   Proposal is to explicitly define the counters as being implemented one per FEC lane.
       •  The aggregate for a whole PHY with multiple lanes can be accumulated by software, if necessary.





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           6

## Page 7

Status variables

  •  The counters defined in 177.5.3 appear with no context.
       •  Consider adding new subclause under 177.5.3 (it would be 175.5.3.1) called “Decoder
          counters” and change 177.5.3.1 through 177.5.3.4 to level 5 headers starting with
           177.5.3.1.1.
       •   This might be the correct place to discuss the scope of the counters as discussed on the
          previous slide.
  •  Subclause 177.7 should be moved to the end of the clause, just before 177.7
      (PICS) to be consistent with other clauses in this draft.
  •  The status variables names in Table 177-4 do not match the names in 177.5.3.
       •  Update the status variable names in Table 177-4 to match the counters in 177.5.3.
  •  The subclause references in Table 177-4 are to the decoder subclause rather
     than the individual counter subclauses
       •  Update the subclause reference to the subclause that defines the counter.



May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           7

## Page 8

Bin counters, intro


  •  For the RS-FEC used in the 800GBASE-R PCS and 1.6TBASE-R PCS, counters are
     provided counting the number of codewords with 1, … 15, errors are provided.
  •  This set of counters, in combination with uncorrectable counters, provides a
     high-resolution histogram of the number of errors in a large block of bits or
    PAM4 symbols.
  •  These bins can be used to estimate the quality of the link, perhaps
      differentiating between lightly correlated and heavily correlated errors and to
     extrapolate UCR (uncorrectable codeword ratio).
  •  A similar approach would be helpful for the Inner FEC, since an optical module
    would have no visibility of the RS-FEC counters, unless it implements an offline
     RS-FEC decoder.



May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           8

## Page 9

Bin counters, option #1

  • One simple and obvious approach is as follows…
  •  Three or more bin counters as follows:
       •  Number of codewords with 1 bit error corrected
       •  Number of codewords with 2 bits corrected
       •  Number of codewords with 3 (or more) bits corrected
              •  Never incremented if decoder is not capable of correcting more than 2 bits
  •  “Corrected” means that a bit was modified by the assumed value
    provided as input to the decoder.
  •  The counters might provide visibility into how close to edge the
     inner FEC might be but does not give ability to extrapolate to
     probability of larger groups of errors.



May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                           9

## Page 10

Bin counters, option #2

  •  Another more complex approach follows…
  •    If error binning is done over a larger block of data, then better resolution of error probabilities
         is possible.
  •  Counter bins based a group of 8 codewords (8x120 – 960 bits), one from each flow.
  •   Bins for 1 to 24 error bit errors
  •  For each block sum errors from each codeword:
       •  +0 if no bit errors detected/corrected
       •  +1 if one bit error detected/corrected
       •  +2 if two bit errors detected/corrected
       •  +3 otherwise (3 or more errors detected, uncorrectable)
  •  Possible alternates:
       •  Count only codewords with errors.
       •   Increase block size for better resolution.



May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          10

## Page 11

Summary


  • Some improvements to the current counter specifications are
    proposed.
  •  Also, expanding the counter list to include binned error counters is
    along with two options are proposed.
       •  These may need so verification before adopting.





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          11

## Page 12

Thanks





May 16 to 19, 2024                                                     IEEE 802.3dj Task Force                                                          12

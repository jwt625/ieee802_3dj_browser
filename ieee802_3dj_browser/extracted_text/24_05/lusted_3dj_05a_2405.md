# P802.3dj COM Parameter Value Proposal - KR/CR

## Page 1

P802.3dj COM Parameter
 Value Proposal – KR/CR
              Kent Lusted, Intel Corporation


           Comment #70-71





                                          IEEE P802.3dj Task Force, May 2024                                                    1

## Page 2

Reference EQ Focus Points

• Setting reference EQ parameter values is important to determine
 many aspects of the specification
• A wide range of COM parameter values were used for analysis
• We propose to focus on several key COM parameters first:
    • # of pre/post RXFFE taps and type (fixed vs. floating)
    • Eta_0
• Other COM parameters and values can be determined later





                                                              IEEE P802.3dj Task Force, May 2024                                                    2

## Page 3

Parameter Values in Recent Contributions

Contribution            RXFFE (pre/pst)                                  Eta_0

Lit_3dj_01a_2405          Pre: 6                                            6E-9
                               Pst:  (A) 60 fixed, MLSE = 0
                                   (B) 24 fixed + 2x4 floating, MLSE = 0
                                    (C) 16 fixed, MLSE = 1 (penalty TBD)
Lim_3dj_01_2405          Pre: 6                                            5E-9
                               Pst: 24 fixed + 4x5 floating, MLSE = 1 (penalty TBD)





                                                              IEEE P802.3dj Task Force, May 2024                                                    3

## Page 4

Proposal – CR/KR

• For 200G/lane CR/KR PHYs, set:
    • Eta_0 = TBD
    • # RXFFE taps
          • Number of pre-cursor taps (d_w) = TBD
          • Number of fixed-position taps (N_fix) = TBD
          • Number of floating tap groups (N_g) = TBD
          • Number of taps per floating tap group (N_f) = TBD
          • Highest allowed tap index (N_max) = TBD





                                                              IEEE P802.3dj Task Force, May 2024                                                    4

## Page 5

Summary

• Setting reference EQ parameter values is important to determine
 many aspects of the specification
• These values are a BIG initial step to the closing of hundreds of TBDs
  in the electrical portions of the specification
• More work to do!





                                                              IEEE P802.3dj Task Force, May 2024                                                    5

## Page 6

Backup





                                                              IEEE P802.3dj Task Force, May 2024                                                    6

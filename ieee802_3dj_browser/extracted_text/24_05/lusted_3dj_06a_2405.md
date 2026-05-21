# P802.3dj COM Parameter Value Proposal - AUI C2M

## Page 1

P802.3dj COM Parameter
Value Proposal – AUI C2M
               Kent Lusted, Intel Corporation


           Comment #72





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

Contribution         RXFFE (pre/pst)                       Eta_0

Ghiasi_3dj_01_2405    Pre: 6                                 1.25E-8
                          Pst: 18 fixed

Kareti_3dj_01_2405    Pre: 6                                    4.2E-9, 6E-9, 8E-9
                          Pst: (A) 8 fixed
                               (B) 4 fixed + 1x4 floating
Lit_3dj_02_2405       Pre: 5                                 1.25E-8
                          Pst: (A) 20 fixed
                               (B) 8 fixed + 1x4 floating





                                                              IEEE P802.3dj Task Force, May 2024                                                    3

## Page 4

Proposal – AUI C2M

• For 200G/lane AUI C2M, set:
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

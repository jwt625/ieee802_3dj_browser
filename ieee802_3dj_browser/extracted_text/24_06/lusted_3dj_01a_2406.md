# P802.3dj COM Parameter Value Consensus Building – AUI C2M & C2C, Part 2

## Page 1

Comment #72 (C2M) & #504 (C2C)

P802.3dj COM Parameter Value
Consensus Building – AUI C2M
     & C2C, Part 2
                        Kent Lusted, Intel Corporation
                           Howard, Heck, Intel
                          Mike Dudek, Marvell
                              Rich Mellitz, Samtec
                      Upen Reddy Kareti, Cisco
                                  Ali Ghiasi, Ghiasi Quantum
                          Femi Akinwale, Intel
                    Adam Healey, Broadcom

                                                 IEEE P802.3dj Task Force, June 2024                                                   1

## Page 2

Supporters

• Phil Sun, Credo
• Yasuo Hidaka, Credo
• Mike Wingrove, Ciena
• Matt Brown, Alphawave Semi
• Priyank Shukla, Synopsys
• Adee Ran, Cisco





                                                              IEEE P802.3dj Task Force, June 2024                                                   2

## Page 3

Review from Part #1

• Eta_0 = 1E-8

                                                                                                             https://www.ieee802.org/3/dj/public/24_05/motions_3dj_2405.pdf• # pre-cursor RXFFE taps (5)





          https://www.ieee802.org/3/dj/public/24_05/lusted_3dj_07_2405.pdf                              https://www.ieee802.org/3/dj/public/24_05/lusted_3dj_07_2405.pdf

                                                              IEEE P802.3dj Task Force, June 2024                                                   3

## Page 4

Proposal – AUI C2M and AUI C2C (1/2)

• For 200G/lane AUI C2M and AUI C2C, set the COM parameter values
 as follows:
    • # RXFFE taps
          • Number of fixed-position taps (N_fix) = 14 (d_w + 1 + 8 fixed-position post-cursor taps)
          • Number of floating tap groups (N_g) = 2
          • Number of taps per floating tap group (N_f) = 4
          • Highest allowed tap index (N_max) = 50
    • A_v = A_fe = 0.413
    • A_ne = 0.45
• Set COM = 3dB for analysis

                                                                 Note: In 178A.1.8.1, “The total number of taps in the feed-forward filter, N_w, is N_fix + N_g*N_f” (P656 L11) and this
                                                         seems to include the precursor taps d_w (e.g., based on Figure 178A–8).

                                                              IEEE P802.3dj Task Force, June 2024                                                   4

## Page 5

Proposal – AUI C2M and AUI C2C (2/2)

• Add editor’s note:
    • “The A_v, A_fe, A_ne, N_fix, N_g, N_f, and N_max parameters values in this
     table are to be confirmed and may change based on further analysis.
     Contributions in this area are encouraged.”





                                                              IEEE P802.3dj Task Force, June 2024                                                   5

## Page 6

Supporting Analysis – C2M





                                                 Data provided by Upen Reddy Kareti
                                                              IEEE P802.3dj Task Force, June 2024                                                   6

## Page 7

Supporting Analysis – C2C





                                                Data provided by Howard Heck and Femi Akinwale
                                                              IEEE P802.3dj Task Force, June 2024                                                   7

## Page 8

Next Steps

• More analysis to confirm the values on slide 3
    • Check the channel space for pass vs. fail
• Fill in the remaining COM parameter values





                                                              IEEE P802.3dj Task Force, June 2024                                                   8

## Page 9

Thanks!





                                                              IEEE P802.3dj Task Force, June 2024                                                   9

## Page 10

Supporting material - Upen





                                                              IEEE P802.3dj Task Force, June 2024                                                  10

## Page 11

IEEE P802.3dj Task Force, June 2024                                                  11

## Page 12

IEEE P802.3dj Task Force, June 2024                                                  12

## Page 13

Supporting material –
Femi/Howard





                                                              IEEE P802.3dj Task Force, June 2024                                                  13

## Page 14

IEEE P802.3dj Task Force, June 2024                                                  14

## Page 15

IEEE P802.3dj Task Force, June 2024                                                  15

## Page 16

These are Mellitz C2C channels


                                                        IEEE P802.3dj Task Force, June 2024                                                  16

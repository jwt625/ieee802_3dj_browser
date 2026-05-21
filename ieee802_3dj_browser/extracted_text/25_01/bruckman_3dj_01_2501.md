# 800GBASE-LR1 Permutation function

## Page 1

800GBASE-LR1
Permutation function
           In support of comment #156
          Leon Bruckman, Nvidia

## Page 2

Lane grouping and Permutation functions





                                                                                                           •  Figure 184-3 implies that the odd/even PCS lanes are assigned to odd/even
                                                                                  pcsla flows
                                                                                                           •   It also implies that the PCS lanes 0-15 are assigned to pcsla flows 0-15 and the
                                                               PCS lanes 16-31 to pclsa flows 16-31
                                                                                                           •  This contradicts the lane grouping definition

## Page 3

Suggested remedies:
     Either delete Figure 184-3 and the reference to it, or replace Figure 184-3 and change
     the text in 184.4.3 as follows:

The lane permutation function shall rearrange the RS-FEC symbols of the pcsla[q, i]                             The lane permutation function shall rearrange the RS-FEC symbols of the pcsla[q, i]
Inner FEC flows to create 32 output flows such that each group of four consecutive                                   Inner FEC flows to create 32 output flows such that each group of four consecutive
symbols on each output flow contains one symbol from each of the four RS-FEC                                symbols on each output flow contains one symbol from each of the four RS-FEC
encoders in the 800GBASE-R PCS as shown in Figure 184–3.                                                  encoders in the 800GBASE-R PCS. Figure 184–3 shows an example of the lane
                                                                                                         permutation function operation.
                                                                       pcsla      RS-FEC in                                                                       pcsla      RS-FEC in
                                                                        flow     0   1   2   3                                                                     flow     0   1   2   3
                                                                    0    D  C  D  C                                                                 0    D  C   A   B
                                                                    1    D  C  D  C                                                                 1    D  C   B   A
                                                                    2    C  D  C  D                                                                 2    C  D   A   B
                                                                    3    C  D  C  D                                                                 3    C  D   A   B
                                                                    4    C  D  C  D                                                                 4    C  D   A   B
                                                                    5    C  D  C  D                                                                 5    C  D   A   B
                                                                    6    D  C  D  C                                                                 6    D  C   A   B
                                                                    7    C  D  C  D                                                                 7    C  D   B   A
                                                                    8    D  C  D  C                                                                 8    D  C   B   A
                                                                    9    D  C  D  C                                                                 9    D  C   B   A
                                                                   10    D  C  D  C                                                                 10    D  C   B   A
                                                                   11    D  C  D  C                  Permutation                          11    D  C   B   A
                                                                   12    C  D  C  D                                                                 12    C  D   B   A
                                                                   13    C  D  C  D                                                                 13    C  D   A   B
                                                                   14    C  D  C  D                                                                 14    C  D   B   A
                                                                   15    D  C  D  C                                                                 15    D  C   A   B
                                                                   16     A   B   A   B                                                                 16     A   B   D  C
                                                                   17    B   A   B   A                                                                 17    B   A   D  C
                                                                   18     A   B   A   B                                                                 18     A   B  C  D
                                                                   19     A   B   A   B                                                                 19     A   B  C  D
                                                                   20     A   B   A   B                                                                 20     A   B  C  D
                                                                   21     A   B   A   B                                                                 21     A   B  C  D
                                                                   22     A   B   A   B                                                                 22     A   B   D  C
                                                                   23    B   A   B   A                                                                 23    B   A  C  D
                                                                   24    B   A   B   A                                                                 24    B   A   D  C
                                                                   25    B   A   B   A                                                                 25    B   A   D  C
                                                                   26    B   A   B   A                                                                 26    B   A   D  C
                                                                   27    B   A   B   A                                                                 27    B   A   D  C
                                                                   28    B   A   B   A                                                                 28    B   A  C  D
                                                                   29     A   B   A   B                                                                 29     A   B  C  D
                                                                   30    B   A   B   A                                                                 30    B   A  C  D
                                                                   31     A   B   A   B                                                                 31     A   B   D  C

                                                                           Figure 184–3—Lane permutation

## Page 4

Backup

## Page 5

Figure 184-3 change from D1.2 to D1.3
• As part of the resolution of comment #422 against D1.2, Figure
 184-3 was changed to make it more general.

                  D1.2                                           D1.3

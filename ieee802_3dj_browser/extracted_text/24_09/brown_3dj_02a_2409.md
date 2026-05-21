# Update (as of 12-Sep-2024)

## Page 1

P802.3dj D1.1
Comment Resolution Agenda





     Matt Brown, Alphawave, P802.3dj Editor-in-Chief
       Gary Nichol, Cisco, Logic Track Lead Editor
      Eugene Opsasnick, Broadcom, Logic Editor
     Adee Ran, Cisco, Electrical Track Lead Editor
    Tom Issenhuth, Huawei, Optical Track Lead Editor





                                IEEE P802.3dj Task Force, September 2024                                                         1

## Page 2

Introduction


❖  This slide package provides the comment agenda for the Draft 1.1 comment
     resolution.
❖  Comment resolution order is shown in the following slides.
❖  The agenda is subject to change as required.
❖  Comments/topics that appear to be converging but require some offline
    consensus building might be “parked” and addressed at a later date in this
   CRG meeting series.
❖  Parallel meetings may be running for the three tracks.
  ➢  Individuals are encouraged to review the topics in each track to
        understand if there are any conflicts.
❖  Electrical comments/topics are likely going to require the entire 4 days to
    complete
  ➢  Any spare time on task force days these topics will have priority.





                                                      IEEE P802.3dj Task Force, September 2024                                                         2

## Page 3

Comment resolution





        Source: https://www.ieee802.org/3/dj/public/24_05/brown_3dj_01_2405.pdf

                                                      IEEE P802.3dj Task Force, September 2024                                                         3

## Page 4

We are here...





587 comments received
22 withdrawn
141 in bucket #1 closed
53 in bucket #2 closed
216 total closed so far
371 to resolve on the floor





                                                          IEEE P802.3dj Task Force, September 2024                                                         4

## Page 5

Comment resolution sequence



   Meeting # and Date                             Topic

                             Online Task force
                            Motion to adopt bucket #1 and bucket #2.
Thursday Sep 5 (online)     May view presentation(s) and/or close a few comments
                             Morning: Task force. Possible motion to adopt bucket #3. Cross-clause (not
                                   optical) comments, electrical comments
                               Afternoon: Task force. Remaining cross-clause comments (until done),
                                    electrical comments
Monday Sep 16               Evening: Electrical track only (if needed)
                              Morning/afternoon: Electrical track, logic track, optical track
Tuesday Sep 17              Evening: Electrical track, logic track, optical track (if needed)
Wednesday Sep 18             Electrical track, logic track, optical track
                     Common (task force) track
Thursday Sep 19            Remaining comments. Prioritized appropriately.





                                                        IEEE P802.3dj Task Force, September 2024                                                         5

## Page 6

Common (task force) #1



              Topic                Clause/Annex                     Comments
Annex reorganization                176A/C/D/E      511


Signaling rate                   Many             118, 367, brown_04


Error ratio, block error ratio method    174A             324, 325, 326, healey_02
Error ratio, block error ratio vs BER     174A, 182        318, 314, mi_01
Error ratio, BERadded values        Many              [137, 143, 361, 166, 164, 165, 316, brown_04]
Error ratio, BERadded context        Many            141, 152
Error ratio, target value               184/185          550, kota_xx slide 3
Error ratio, organization             174A           134
Error ratio, nomenclature           Many             [473,133]
Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





  Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

                                                          IEEE P802.3dj Task Force, September 2024                                                         6

## Page 7

Common (task force) #2



             Topic                Clause/Annex                       Comments
AUI architecture and ILT signaling  176D/E, 176, 177      [516, 508, 357, 478, 224, 225, brown_03]
ILT: General                  176A                  46, [480, brown_03], 481, 482, [483, 484]
ILT: LT types                  176A                  [209, 77, 132]
ILT: Coefficients and presets      176A               184
ILT: Training patterns           176A                  [495, 76], 218
ILT: Precoding                  176A, 176, 177        509, [212, 213, 214, 215, 216, 217]
ILT: Message format            176A                 336, 335
ILT: State diagrams             176A               64
ILT: Timing                   176A                  61, 505
ILT: Extender                 176A                  [492, 493]
Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





  Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

                                                          IEEE P802.3dj Task Force, September 2024                                                         7

## Page 8

Electrical track #1


         Topic              178         179       176D        176E        178A     179ABCD

Reference Rx FFE, eta0     377, 2, 545       1, 546        37, 35, 142,                  567
(10)                                                547

ERL (10)                      [526, 542], [540,             539           [423, 150]                    179B: 444
                             531, 541], 543

MLSD (8)                         [4, 529, 530],      [3, 535, 536]                                  [327        179A: 208
                         363 (CC)                                                     healey_01]

Frequency masks (9)        ran_01, [374,    387, 388, 393                                          179B: 445
                               527], 378, 379,
                         380

A_v, A_ne, A_fe vs. R_d (9) 376, 160, 528    161, 534      162, 410,     163, 573
                                                   538


Tx diff PtP, vf, dvf (7)        523, simms_01   524, 563    139          [416 ran_02] 146,
                                                               570


Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1



 Legend: [##,##,##] or same color = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, Bold = editorial slides,
 italic = technically complete area

                                                         IEEE P802.3dj Task Force, September 2024                                                         8

## Page 9

Electrical track #2


              Topic                   179      176D            176E               179ABCD
ILdd budget, reach (11)                 [460, 461, 189,    33     [115 lusted_04, ghiasi_03, kareti_02]  179A: [519, 521, 522],
                                            mellitz_01,                                                    432, 518
                                             kareti_01], 190
Host channel model and parameters   395, [537 lim_01],          422, 418                          179A: 566, 195
(7)                                193
ILdd equations and figures (4)                                       [420, 148, 196 ran_03]             194
MTF (2)                                                                                      179A: 520
                                                                                              179B: 126
Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





 Legend: [##,##,##] or same color = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, Bold = editorial slides,
 italic = technically complete area

                                                         IEEE P802.3dj Task Force, September 2024                                                         9

## Page 10

Electrical track #3


             Topic               178        179              176E           178A      179ABCD
Rx test details (6)                    [371, 372] 332, 390         154, 158
Rx test multi-lane (3)              334 (CC)                     [155, 157]
C2M link diagram (2)                                               [412, 515 ran_03, ghiasi_04]
DC common mode (2)                                          147, 417
S-parameter frequency range (4)                                                                  [425, 548]  179B: 439, 446
Test fixture spec parameters (3)                                                                   179B: 442, 443, 447
Note that comment resolution order may be readjusted.





 Legend: [##,##,##] or same color = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, Bold = editorial slides,
 italic = technically complete area

                                                         IEEE P802.3dj Task Force, September 2024                                                        10

## Page 11

Electrical track #4


          Topic                178              179        176D      176E      178A  179ABCD
Test fixture delay (4)         532                 [199, 200, 201]              198
CA types, nomenclature (6)                      394, [130, 131], 191                                   179B: 127, 128
AC coupling (9)                [533, 119, 120, 121] [122, 123, 125]                  [114, 413]
Rx test methodology (4)                            [389, 391, 392] (CC)          153
Tx FFE preset (2)                            333 healey_03 (CC)          569 (CC)
Tx AC CM (3)                                    385, 386                   575
Tx jitter (10)                  174, 368 (CC)      383 (CC), 175         176    [177, 178], [179 180]
                                                     calvin_01, 181, zivny_01
VEC (9)                                         564, 577, 561                  [322 Calvin_02],
                                                     calvin_04, 565, 578,             [116, 117], 571
                                            dawe_01
COM (1)                                                                               188
Tx test setup (1)                                                       572
Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





 Legend: [##,##,##] or same color = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, Bold = editorial slides,
 italic = technically complete area

                                                         IEEE P802.3dj Task Force, September 2024                                                            11

## Page 12

Optical track #1


               Topic                  Clause/Annex                     Comments
  TQM                            185, 187:                     [259, 260], issenhuth_01
  Tx optical parameters - coherent   185:                          [353, 552, 554, 555], 553, maniloff_01, kota_02
                                   187:                        463, 464
  Rx optical parameters - coherent   185:                          [354, 551, 558], 556, 557, maniloff_01, kota_02
                                   187:                     465
   Optical channel - coherent         187:                        467, 468
  Power budget - coherent          187:                     466
   Chromatic dispersion             180:                         22, 24, johnson_01
                                   181:                         28, 29, johnson_01
                                   182:                         23, johnson_01
                                   183:                           [18, 19, 93], 20, 21, johnson_01, liu_01
                                   180, 183                     [266, 267], johnson_01
  Channel insertion loss            181:                     39
  Tx optical parameters - IMDD      180:                     312
                                   182:                         86, 168, [320, 321]
                                   183:                           [89, 171], 172
  Note that comment resolution order may be readjusted.





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

                                                        IEEE P802.3dj Task Force, September 2024                                                        12

## Page 13

Optical track #2


               Topic             Clause/Annex                     Comments
  Rx optical parameters - IMDD      180:             [311, 261], 403, 404
                                   182:           169, 262
                                   183:          173
  Power budget - IMDD             180:          66
                                   183:          319
   Optical channel - IMDD            183:          94
  Tap weights (TDECQ)             180:            [202, 68], welch_01
                                   181:            [203, 79], welch_01
                                   182:            [204, 83], welch_01
                                   183:            [205, 96], welch_01
  TDECQ                          182:          167
                                   183:            [170, 88, 90, 91, 92]
                                   182, 183:       [313, 315], mi_02
                                   181, 183         [80, 84, 97]
  TDECQ test setup                180, 181, 182,   [67, 78, 82, 95], ghaisi_01
                                   183:
   Test patterns                     182:          317
  Note that comment resolution order may be readjusted.





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

                                                        IEEE P802.3dj Task Force, September 2024                                                        13

## Page 14

Optical track #3


           Topic                  Clause/Annex                         Comments
  Tx compliance           182:                                 25, 27
   Signal detect             180:                            400
  RIN                     180:                                407, 408, 409
   ILT                      180, 181, 182, 183:                     [98, 103, 105, 106, 111, 113], issenhuth_02
                                                                     [100, 101,102, 108, 109, 110], issenhuth_02
   Test points               180:                                399, issenhuth_02
  MDI                     180, 182:                              [341, 342], dambrosia_02, issenhuth_02
    Jitter                    180:                                402, 562
   Pulled from bucket #1                                          99, 107
  Note that comment resolution order may be readjusted.
  Cyan highlight: pulled from bucket #1





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

                                                        IEEE P802.3dj Task Force, September 2024                                                        14

## Page 15

Logic track #1


           Topic                    Clause/Annex                        Comments
Time sync
- Introductory clauses           174,169,116                            [268, 270, 272]
- Path data delay variables      175,176,177,184,186                    [274, 275, 276, 277, 278, 279, 281, 282, 283, 284, 285, 286]
- Physical layer clause tables    178,179,180,181,182,183,185,187,174, [287, 288, 289, 290, 291, 292, 294, 269, 271, 273]
                                169,116

PTP accuracy (ER1)           171,186                             [254, 255, 256, 301, 302, 303, 356, 457, 458, huber_02]
PMA service interface         176                                    [13, 17, 228, 229, 235, 236, 237, 238, 585]
Features, Symbol lock         176                                    [14, 16], 182, [296, 297]
Deskew                    177                                  [159, 5]
IBSF                      177                                  [359, 469, 470, 471, he_3dj_01_2409]
Delay, Pilot sequence         184                               559, 560, kota_01
Pseudocode                184                                  [243, 244, 245, 246, 247, 249, 250, 252, huber_01]
Convolutional interleaver       184                           50
PMD interface                184,186 (affects 185, 187)           [251, 257, 514]
Payload Type value           186                           253
Summary of functions         186                           56
Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1



   Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

                                                            IEEE P802.3dj Task Force, September 2024                                                        15

## Page 16

Buckets


Bucket #1 (low-controversy T/TR) comments are listed in the following comment
report:
https://www.ieee802.org/3/dj/comments/D1p1/8023dj_D1p1_comments_proposed_bucket1.pdf
The following comments were pulled from bucket #1:
14, 16, 46, 50, 56, 99, 107, 116, 117, 153, 175, 179, 180, 181, 182, 188, 193, 215,
224, 225, 253, 296, 565, 571, 572, 578 (26 comments total)

Bucket #2 (E/ER) comments are listed in the following comment report:
https://www.ieee802.org/3/dj/comments/D1p1/8023dj_D1p1_comments_proposed_bucket2.pdf
No pulls from Bucket #2 will be possible.

The proposed responses for bucket #1 and #2 (with the exception of the
pulled comments listed above) were adopted by Motion #1 on 5 September
2024.





                                                      IEEE P802.3dj Task Force, September 2024                                                        16

## Page 17

Withdrawn


The following comments were withdrawn (so far):
62, 63, 72, 73, 74, 75, 81, 85, 87, 124, 186, 309, 453, 475, 476, 497, 512, 579,
580, 581, 582, 583





                                                      IEEE P802.3dj Task Force, September 2024                                                        17

## Page 18

Electrical track #1 - 2nd alternative


          Topic                                           C178
Reference Rx FFE, eta0 (10) [377, 35, 567], [2, 545], [1, 546], [37, 142, 547]
ERL (10)                       [526, 542], [540, 531, 541, 444], [423, 150], 543, 539
MLSD (8)                      [529, 4, 3, 535], [530, 536], [327 healey_?], 363, 208
A_v, A_ne, A_fe, Tx diff PtP,   [160, 161], 376, [162, 163], 528, 534, [523, 524, 563, 146, 570], [410, 538], 139, 416, 573
vf (17)
Frequency masks (9)          [374, 527], 378, 379, 380, 387, 388, 393, 445 ran_?


Host channel (15)             [395, 537 lim_?, 422], [33 heck_?], [148, 196, 420], 115, 566, [194, 519, 521, 522], 195, 418
ILdd budget (8)                [460, 461, 189], 432, 518, [520, 126], 190
Note that comment resolution order may be readjusted.





 Legend: [##,##,##] or same color = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, Bold = editorial slides,
 italic = technically complete area

                                                         IEEE P802.3dj Task Force, September 2024                                                        18

## Page 19

Electrical track #1 (matt’s suggestion)
                                                                                                    Matt suggests that you drop a few rows
                                                                                                 from this page and increase font size to 12
                         Topic                                                         Comments    so it’s easily readable. Fewer comments
    Reference Rx FFE, eta0 (10)                          178: [377, 2, 545]                                          per page will be less intimidating to the
                                                         179: [1, 546]
                                                                                                          task force. Don’t worry about having too
                                                    176D: [37, 35, 142, 547]
                                                     178A: 567                                     many slides; clarity is key.

   ERL (10)                                             178: [526, 542], [540, 531, 541], 543
                                                    176D: 539                                                                                  I prefer this view over slide 7.
                                                     176E: [423, 150]
                                                     179B: 444                                            However, after discussion with Kent, if the
   MLSD (8)                                            178: [4, 529, 530], 363 (CC)                             comments need to be addressed in groups
                                                         179: [3, 535, 536]
                                                                                            by color, then maybe Adee’s alternate on
                                                     178A: [327 healey_?]
                                                     179A: 208                                                        slide 8 is better.

    A_v, A_ne, A_fe, Tx diff PtP, vf (17)                     178: [160, 376], 528, 523
                                                         179: 534, 524, 563, 161
                                                    176D: [410, 538], 162, 139
                                                     176E: [416 ran_02], 163, 573, 146, 570

    Frequency masks (9) [ran_01]                         178: [374, 527], 378, 379, 380
                                                         179: 387, 388, 393
                                                     179B: 445

    Host channel (16)                                    179: 395, [537 lim_?], 193
                                                    176D: [33 heck_?]
                                                     176E: [148, 196, 420], 418, 422, [115 lusted_01]
                                                     179A: 566, [194, 519, 521, 522], 195

    ILdd budget (8)                                       179: [460, 461, 189], 190
                                                     179A: 432, 518, 520
                                                     179B: 126

    Note that comment resolution order may be readjusted.
   Cyan highlight: pulled from bucket #1



Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

                                                        IEEE P802.3dj Task Force, September 2024                                                        19

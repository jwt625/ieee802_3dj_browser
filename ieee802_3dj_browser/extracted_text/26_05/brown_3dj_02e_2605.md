# Update

## Page 1

P802.3dj D3.0
     Comment Resolution Agenda





                  Matt Brown, Qualcomm, P802.3dj Editor-in-Chief
                  Gary Nicholl, Cisco, Logic Track Lead Editor
                 Eugene Opsasnick, Broadcom, Logic Editor
                Adee Ran, Cisco, Electrical Track Lead Editor
             Tom Issenhuth, Huawei, Optical Track Lead Editor





May 2026                                                      IEEE P802.3dj Task Force                                                               1

## Page 2

Introduction


❖  This slide package provides the comment agenda for the Draft 3.0
    comment resolution.
❖  Comment resolution order is shown in the following slides.
❖  The agenda is subject to change as required.
❖  Comments/topics that appear to be converging but require some oﬄine
    consensus building might be “parked” and addressed at a later date in this
    comment resolution group (CRG) meeting series.
❖  Parallel meetings may be running for the three tracks (logic, electrical, and
     optical).
  ➢  Individuals are encouraged to review the topics in each track to
        understand if there are any conﬂicts.





May 2026                                                      IEEE P802.3dj Task Force                                                               2

## Page 3

Comment resolution procedure

                         Source: https://www.ieee802.org/3/dj/public/24_05/brown_3dj_01_2405.pdf





                         All comment responses closed by the CRG are approved by the task force by a technical
                    motion.
May 2026                                                      IEEE P802.3dj Task Force                                                               3

## Page 4

We are here...




Comment summary (so far):
487 received
388 closed
99 comments to resolve





     May 2026                                                      IEEE P802.3dj Task Force                                                               4

## Page 5

Agenda Grid





Day 1            Day 2                Interim Meeting     Day 3            Day 4            Day 5            Day 6
Tue May 5        Wed May 6         Time Slots         Tue May 12       Wed May 13       Thu May 14            Fri May 15
Online              Online                                      Interim               Interim               Interim               Interim

Single-track           Parallel tracks     AM1                 Single track        2 parallel tracks      single track         Task force
Task force        E+O              (8AM-10AM)         Optical common    O+L

                             AM2
                                     (10:15AM-12:15PM)

x                   x              PM1                 Single track          Single track          single track         x
                                     (1:15PM-3:15PM)     Electrical            Non-optical common
                                                                   (3ds/3dt)             (3ds)
x                   x              PM2                                                                          x
                                     (3:30PM-6:00PM)

x                   x              PM3                 Single track         x                   x                   x
                                  (7PM-9PM)            Electrical
                                                                                                          If needed.





     May 2026                                                      IEEE P802.3dj Task Force                                                               5

## Page 6

Comment resolution summary


            Meeting Date                                         Business and Tracks

                                         Online meeting, single track (Task Force)
                                    Opening business, Bucket #1 motion
Day #1: 2026/5/5 Tuesday (online)      Common topics (slides 7 and 8)

Day #2: 2026/5/6 Wednesday (online)     Online meeting, parallel tracks: Electrical (slide 14), Optical (slides 9, 10, 11)
                                              Brief opening business
                                AM1/AM2: Single track, optical comments (slides 12, 11, 13)
                                PM1/PM2: Single track, electrical comments (slide 14)
Day #3: 2026/5/12 Tuesday (interim)     PM3: Continue with electrical comments (if needed)

                                AM1/AM2: Parallel tracks: Logic (slide 15), Optical (slides 12, 13, 11)
Day #4: 2026/5/13 Wednesday (interim)  PM1/PM2: Single track: Common (slides 8 regardless, 7 if 3ds recessed)
                                AM1/AM2: Single track, optical comments
Day #5: 2026/5/14 Thursday (interim)    PM1/PM2: Single track, optical comments, remaining comments
                                AM1/AM2: Single track (Task Force)
                                          Liaison motions, etc.
                                     Remaining comments
Day #6: 2026/5/15 Friday                 Closing business (~30 minutes)

Note that comment resolution agenda may be readjusted.





  May 2026                                                      IEEE P802.3dj Task Force                                                               6

## Page 7

Common comments
                            Day #5/6 optical-related {15}

              Topic                    Clause/Annex                       Comments
                                                                     [280, 279, 281, 282, 287, 288, 283, 284, 289W, 290W, 285,
APSU: conditions               Many                       286, 278, dambrosia_02]
Reference CRU                  182                          [255]
Reference CRU peaking             179, 180-183                263, 264, 252, 253, 254, 256
Reference receiver                                                       [96, 99, 257]
Error Ratio                          178, 176C, 180               52, 85, 105, 94, [106, maniloff_01]
                                                           ran_3dj_adhoc_01_260421.pdf
                                                            ran_3dj_adhoc_02_260421.xlsx
References                         180, 1                   449

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

 May 2026                                                      IEEE P802.3dj Task Force                                                               7

## Page 8

Common comments
                            Day #5/6 not optical-related {15}


              Topic                 Clause/Annex                       Comments
APSU: State diagram - ﬁxes        178B                 [110, 359], [111, 368, slavick_01], [206, mascitto_01],

APSU: State diagram - timers       178B                29*, 151
APSU: APSU for 800GBASE-LR1      184, 185, 178B      314, brown_04
APSU: APSU for 800GBASE-ER1      185, 187, 178B?     315, 126, 127, 128, nicholl_01
APSU: State diagram - fault handling 178B               109, 205, osorio_01, ran_02
APSU: State diagram - refactor      178B               140, osorio_01, mascitto_02, huber_01 huber_02
APSU: Functions                178B                 [132, 133, 134, 135, 136, 137, huber_01]

                                                        323, 325, 326, 327, 328, 329, 330, 331, 332, 335, 336, 337, 338,
Remove SFP224               Many               339, 340, 341, 342, 343, 344, 345, 346
Deﬁnitions                     1                54
APSU: Service interface             116, 180, 176D      145, 429, 108, 104
APSU: Signal detect              179              379
APSU: Deﬁnitions, nomenclature    178B                 [131*, 358], 247, 194
APSU: Training frame             178B               138, 139
APSU: Functions                178B                62, 201
APSU: Variables                 178B             205
APSU: Management              178B                30, 209, 185
APSU: Terminology               177                  [372, 373, 374, 375]
Error ratio                     174A               241, 421
Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentationNote that comment resolution order may be readjusted.
CyanMayhighlight:2026    pulled from bucket #1                                  IEEE P802.3dj Task Force                                                               8

## Page 9

Optical-Coherent comments
                             Done (Optical Track)

            Topic                Clause/Annex                  Comments
Block Diagram              185                    227, 228
                         187                    231, 232, 234
ETCC                    185A                   235, [237, 236]





Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

 May 2026                                                      IEEE P802.3dj Task Force                                                               9

## Page 10

Optical-IMDD comments
                             Done (Optical Track)

              Topic                    Clause/Annex                       Comments
MDI connector                 180A                       115, 116, 117
OMA_outer test method           180                        218, rodes_03, alloin_01, chayeb_01
Extinction ratio and MPI           180                          [442, 446], 490
OMAouter value                 181                    150
Tx OMA and Rx Sensitivity value     180, 181                       [72, 73, welch_01]
fiber attenuation                 183                    141
RINxxOMA                     180                           [492, 491]
Reference receiver               180                    452
signal_detect hysteresis           180                    437
Block diagram, TP2 patch cord     180                    434
TDECQ - compliance channel      180                     459

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, * = editorial slide

 May 2026                                                      IEEE P802.3dj Task Force                                                              10

## Page 11

Optical-IMDD comments
                            Day #5/6 (Optical Track) {18}

              Topic                     Clause/Annex                       Comments
TDECQ - test pattern             180+                          [390, 388, 389], 455, 457
Test pattern – square wave         180+                       450, 33
Editorial                        180+                       392, [417, 418], 420, 456
TDECQ                            181, 182                     95, 97
PMD service interface             180+                    431
APSU                         180+                    432
Signal ok                       180+                       433, 436
RIN                           180+                    445

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, * = editorial slide

 May 2026                                                      IEEE P802.3dj Task Force                                                                  11

## Page 12

Optical comments
                            Day #5/6 (Common track) {2}

                Topic                    Clause/Annex                          Comments
TDECQ_CER remove                   180, 181, 182, 183       [71, 47, 294, 48, 49, 50]
TDECQ_CER other                     180, 181, 182, 183      120, 38, 479
Rx sensitivity                       180                       [44, 295, cole_01, reimer_01]*, [493]
Rx sensitivity - SEH                     180, 176C/D, 179, 178  93, [226, 296, 106, maniloff_01, rodes_02, wang_01]
Stressed Rx sensitivity - interference    180                 302*
TFSEH remove                     180                     [440, 480]
TFSEH cleanup                    180                       [43, 121, 122, 123, 124, 293, 485, 486, 487, 488, cole_01]*
TFSEH clock recover                180                     25, 481
TFSEH symbol error histograms       180                     [225, 482, 483, 484]
PMD transmit function modes         180+               435
Test pattern                       180+               451

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1, “*” indicates editorial slide





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, “*” editorial slides

 May 2026                                                      IEEE P802.3dj Task Force                                                              12

## Page 13

Optical comments
                            Day #5/6 (Common Track) {48}

            Topic                Clause/Annex                  Comments
Transition time                       180, 181, 182, 183           [319, 443, 320, 321, 322]
                                                                     [248, 265, 441, 489, 249, 266, 250, 267, 251, 268,
Overshoot                           180, 181, 182, 183          ghiasi_01, rodes_01]
                                                                           [20, 180, 224, 391, 463, swenson_01{4,6}], [393,
TDECQ - Reference equalizer       180                      swenson_01], 461*, 462, 465*
TDECQ - noise term               180                            [21, 24, 307, 464, swenson_01]
                                                                     [219, 23],
TDECQ - OMA                   180                            [69, chayeb_01, alloin_01, rodes_03]
                                                                        [220*,alloin_02{3}],
TDECQ - tap weight*              180                           [467], [221*, 469*], [70*, 468*, alloin_02{11,12}], [466*]
TDECQ - calculation              180                         [397, 415], [474, 477], 476,
TDECQ - Ceq                    180                       222, 223
TDECQ - jitter stress                 180, 181, 182, 183           [258, 262, 259, 260, 261, ghiasi_02]
TDECQ - histogram               180                         [308*, 470*], [472*, 473*]
TDECQ - DFE                   180                         91, 394, alloin_02, swenson_01
TDECQ - optimization             180                            [92, 395, 396, 478, swenson_02]
TDECQ / Rx sensitivity - limit        180                         [439, 447]
Power budget                    180                     448*

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1

Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation, “*” = editorial slides

 May 2026                                                      IEEE P802.3dj Task Force                                                              13

## Page 14

Electrical Comments {#}
                             Done
            Topic                     Clause/Annex                                   Comments
TX EQ                          178, 176C                    306
SCMR_CH                      178, 179, 179B                   171, 170
PMD variables               178                         300
ERL                            178, 176C                           [166, 167]
RLM                       179                         303
FOM_ILD                   179B                        348
ILdd ﬁt                         179, 179B                           [238, 13, heck_01] [168, 169]
SNR_ISI                   176D                        274
SNDR                          179, 176D                           [275, 181 calvin_01] , 312
Modal ERL                     178, 179, 176C, 176D, 178A, 179B   [46, 155, 156, 157, 158, 239, 159, 160, 161, 162, 163, 164, 165], [153, 154], mellitz_01
RIT, SEH                   176C                             106, maniloff_01
Jitter                           178, 179, 176D                     [309, 310, 311, 297], [425, 426], [272, 273], 305, [182, 183, 184]
MDI connector                  179, 179B, 179C, 176D             90, 240, 113, [114, 301], 178
Ref pkg                        178, 176C, 176D                   17, 246

C2M ﬁgures                176D                            [107 ran_3dj_03a_2603, 173, 292]
Amplitude tolerance            176D, 176C, 178, 179            179
C2M methodology           176D                             291, [242, 354, 355]
C2M reference channel        176D                             243, 244, 269
C2M specs                 176D                              [174, 175, 12, 298, 245, 276, 277], 313
Pulled from bucket            178                                32, 424
                          179                         88
                         176D                             427, 428
                         179C                        324

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1
Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

 May 2026                                                      IEEE P802.3dj Task Force                                                              14

## Page 15

Logic {3}
                              Done


             Topic                  Clause/Annex                  Comments
Stateless decoder             172                    360*
Syntax                          175, 176                     [74, 53, 75, 77, 78]*, 423*
Timesync                       175, 176                   57, 55
Skew reporting               176                  56
Test pattern                 186                      210, [211, mascitto_03]
Skew                       186                  405
State diagrams               186                  406
Test vectors                186A                     316, gnicholl_02a
AN reported host class        73A                  130
n:n PMA SIL                 176                  147
Inverse Precoding             177                  376
AUI Management                 45, 179, 176C             365*, [142, 363, 299, 318]*
Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1, “*” indicates editorial slide





  Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

   May 2026                                                      IEEE P802.3dj Task Force                                                              15

## Page 16

Bucket #1                        Done


Bucket #1 comments are listed in the following comment report:
https://www.ieee802.org/3/dj/comments/D3p0/8023dj_D3p0_comments_proposed_id_bucket1.pdf
(count 182)

The following comments were pulled from bucket #1 (so far):
32, 33, 88, 95, 97, 130, 139, 147, 185, 194, 201, 241, 324, 373, 376, 392, 417, 418,
420, 421, 424, 427, 428, 431, 432, 433, 434, 436, 445, 450, 456, 457
(count 32)





 May 2026                                                      IEEE P802.3dj Task Force                                                              16

## Page 17

Withdrawn


The following comments have been withdrawn (so far):
270, 271, 289, 290
(count 2)





May 2026                                                      IEEE P802.3dj Task Force                                                              17

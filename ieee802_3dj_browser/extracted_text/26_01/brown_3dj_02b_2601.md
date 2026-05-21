# Update

## Page 1

P802.3dj D2.3
     Comment Resolution Agenda





                  Matt Brown, Qualcomm, P802.3dj Editor-in-Chief
                  Gary Nicholl, Cisco, Logic Track Lead Editor
                 Eugene Opsasnick, Broadcom, Logic Editor
                Adee Ran, Cisco, Electrical Track Lead Editor
             Tom Issenhuth, Huawei, Optical Track Lead Editor





January 2026                                                   IEEE P802.3dj Task Force                                                               1

## Page 2

Introduction


❖  This slide package provides the comment agenda for the Draft 2.3 comment
     resolution.
❖  Comment resolution order is shown in the following slides.
❖  The agenda is subject to change as required.
❖  Comments/topics that appear to be converging but require some offline
    consensus building might be “parked” and addressed at a later date in this
    comment resolution group (CRG) meeting series.
❖  Parallel meetings may be running for the three tracks (logic, electrical, and
      optical).
  ➢  Individuals are encouraged to review the topics in each track to
        understand if there are any conflicts.





January 2026                                                   IEEE P802.3dj Task Force                                                               2

## Page 3

Comment resolution procedure

                        Source: https://www.ieee802.org/3/dj/public/24_05/brown_3dj_01_2405.pdf





                          All comment responses closed by the CRG are approved by the task force by a technical
                     motion.

January 2026                                                   IEEE P802.3dj Task Force                                                               3

## Page 4

We are here...




Comment summary (so far):
158 received
7 withdrawn
28 in bucket
123 total comments to resolve





      January 2026                                                   IEEE P802.3dj Task Force                                                               4

## Page 5

Comment resolution summary


        Meeting Date                                Business and Tracks
                             Opening business
                              Bucket #1 motion
                               Cross-clause comments
Day #1: 2026/1/19 Monday       Optical comments
                                  Optical comments
Day #2: 2026/1/20 Tuesday    May transition to electrical comments if above complete
                                     Electrical comments
Day #3: 2026/1/21 Wednesday  May transition to remaining non-optical if above complete
                                 Liaison motions, etc.
                                 Logic/architecture comments
                           Any other remaining comments
Day #4: 2026/1/22 Thursday     Closing business

Note that comment resolution agenda may be readjusted.





January 2026                                                   IEEE P802.3dj Task Force                                                               5

## Page 6

Cross-clause {#}                 Day #1/2


            Topic                Clause/Annex                  Comments
square wave                176+                92
mask table                 180+                   103, brown_03

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1

    DONE





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

 January 2026                                                   IEEE P802.3dj Task Force                                                               6

## Page 7

Optical Comments, part 1 {#}         Day #1/2


              Topic                    Clause/Annex                       Comments
CRU                          180                    112

DFE tap                        180                    35
TDECQ and jitter                 180                        124, ghiasi_02
TDECQ method                   180-183                      [125, 126, 127, 128, ghiasi_02]
TDECQ_CER                      180-183                        [51, 54, rodes_01], 36
                                                                    37, 38
                                            61W
                                                                    64, 65,
                                                                    66, 67W, 68W, 69, 70, 71, 72, 73
                                                     83
                                                     53
TDECQ and TDECQ_CER           180                    49
TDECQ                        180                          63,

precoding                      180                        101, 102

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

 January 2026                                                   IEEE P802.3dj Task Force                                                               7

## Page 8

Optical Comments {#}             Day #1/2


              Topic                    Clause/Annex                       Comments
ETCC                        185A                   98

OMA value                         181, 183                      [151, 152], [153, 154], he_01
Overshoot                       180-183                      [108, 109, 110, 111, ghiasi_01]
TFSEH                          180-183                            [9, 10, 11, 12, 13, 14, cole_01], 74, 75, 77, 97
                                                                                       [2, maniloff_02]
                                                               129, 130
TFSEH error mask compliance      180                    76
TFSEH - CDR                     180-183                      [117, 119, 121, 123]
TFSEH organization                                             116, 118, 120, 122

Rx Sensitivity                     180-183                        [15, 16, 17, 18, cole_01], 79
Stressed Rx Sensitivity            180                          55, 80
RINxxOMA                     180                    78
OMAouter                      180                          62, 94, ran_04

                                                                                       [1, 4, 50, 52, 157, allion_01], [45, 46, 29, 158, 72, 73],
TDECQ and OMA                180                        issenhuth_01, 156

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1\





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

 January 2026                                                   IEEE P802.3dj Task Force                                                               8

## Page 9

Electrical Comments {26}           Day #2/3

          Topic             Clause/Annex                     Comments
RL masks {2}              178, 179           34 40
channel model {6}        176D                 [58 60 healey_01] 136 137 138 139
COM {2}               178A              39 155
                      178 179 176C 176D   [132 133 134 135]
editorial {6}             176D              19 57
jitter {4}                179                 [105 141] [143 144]
Modal ERL {1}           178                  [41 mellitz_01]
Rx tests {2}             176C              20 96
SCMR {1}               178               42
Test ﬁxtures {1}          179B                 [85 ran_02 mammenga_01]
TX EQ limits {1}          176C              145

Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

 January 2026                                                   IEEE P802.3dj Task Force                                                               9

## Page 10

Logic/Architecture/Common {#}       Day #3/4


            Topic                 Clause/Annex                  Comments
bin counters                177                  150
C2C functional spec         176C                 104
hi_ser                     175                  3
Test vectors               186A                      44, sluyski_01


APSU: ILT/RTS/APSU wording  179+                             [8, 25], [26, 27, 28]
APSU: State diagrams        178B                      21, 146
BLER using PCS            174A                 106
Functional speciﬁcations      178+                 7
MDI connectors              179C, 180A                86, 87, 107, ran_03



Note that comment resolution order may be readjusted.
Cyan highlight: pulled from bucket #1





Legend: [##,##,##] = related comments, ## = pivot comment, [##,##,author_nn] = related presentation

 January 2026                                                   IEEE P802.3dj Task Force                                                              10

## Page 11

Bucket #1                       Day #1


Bucket #1 comments are listed in the following comment report:
https://www.ieee802.org/3/dj/comments/D2p3/8023dj_D2p3_comments_proposed_id_bucket1.pdf
(count 28)

The following comments were pulled from bucket #1 (so far):
53
(count = 1)





 January 2026                                                   IEEE P802.3dj Task Force                                                                  11

## Page 12

Withdrawn


The following comments have been withdrawn (so far):
88, 89, 113, 114, 115, 131, 142
(count 7)





January 2026                                                   IEEE P802.3dj Task Force                                                              12

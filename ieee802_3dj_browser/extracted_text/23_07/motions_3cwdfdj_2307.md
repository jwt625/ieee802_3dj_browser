# Joint TF Session - Motions & Strawpolls

## Page 1

Motions and Straw Polls
IEEE P802.3cw, IEEE P802.3df and P802.3dj Task Force Joint Meeting
                           July 2023 Plenary
                      Kent Lusted, Intel
      John D’Ambrosia, Futurewei, U.S. Subsidiary of Huawei





                                                                                                                         1

## Page 2

Foreword


  • Straw polls related to resolving comments may be found in the
   associated comment response files.
  •  This contribution summarizes motions and straw polls not related to
   comments.
  •  This contribution is not the official minutes of the meeting.


If there is any discrepancy between this contribution and the meeting
minutes, then the minutes take precedence.





                                                                                                                                     2

## Page 3

10 July 2023





                                                                                                                                     3

## Page 4

Motion #1


Move to adopt the proposed responses for P802.3df D2.1 comment
resolution in
https://www.ieee802.org/3/df/comments/D2p1/8023df_D2p1_comm
ents_bucket1_clause.pdf except # 9, 18, 30, 32, 33, 47,53
M: Matt Brown
S: Mike Dudek
Technical (>=75%)
802.3 voters only
Result: passed by unanimous consent. 1:55 p.m.



                                                                                                                                     4

## Page 5

Straw Poll #1


I would support the direction of the RXFFE changes to Annex 93A
(COM) in mellitz_3dj_01a_2307 slides 6, 7, and 8
Results (all): Y: 61, N: 0, NMI: 7,  A: 19





                                                                                                                                     5

## Page 6

Straw Poll #2


I support specifying stateless 64b/66b encode and decode, as defined
in 802.3df D2.1 172.2.4.1.2 and 172.2.5.9.2, as an option in Clause 119
for all 200G/lane PHY/PMDs
Results (all): Y: 66, N: 1, A: 27





                                                                                                                                     6

## Page 7

Straw Poll #3


I would support the proposal of 4x RS codewords interleaving for 200
GbE and 400 GbE using 200G/lane AUIs or PMDs, as shown in slides 4-6
and 10 of he_3dj_02a_2307 and with full deskew on 100G/lane input
AUI lanes.


Results (all): Y: 57, N: 8, A: 33





                                                                                                                                     7

## Page 8

11 July 2023





                                                                                                                                     8

## Page 9

Straw Poll #4


I would support a die-to-die insertion loss <= 40 dB at 53.125 GHz for
the 200G/lane CR PHYs
Results (all): Y: 58, N: 0 , NMI: 7 , A: 25





                                                                                                                                     9

## Page 10

Straw Poll #5


I would support adopting the Cl 73 changes in lusted_3dj_06a_2307
slides 7-15
Results (all): Y: 62, N: 0, NMI: 4, A: 28





                                                                                                                                    10

## Page 11

Straw Poll #6


I support adopting the same inner FEC architecture used for
200GbE/400GbE/800GbE for 1.6TbE SMF optical PMDs (500m/2km)
Results (all): Y: 68  , N: 0  , A: 21





                                                                                                                                    11

## Page 12

Straw Poll #7


I would support the direction of using self-sync technique for inner FEC
as described in page 6 of he_3dj_03a_2307.
Results (all): Y: 60, N: 1, NMI: 4, A: 25





                                                                                                                                    12

## Page 13

Motion #2


Move that the IEEE P802.3df Task Force generate Draft 3.0 from D2.1
and the closed comments
M: Matt Brown
S: Adee Ran
Technical (>=75%)
802.3 Voters Only
Result: passed by unanimous consent 4:00 p.m.





                                                                                                                                    13

## Page 14

Motion #3

Move that the Task Force re-affirm the CSD responses in
https://mentor.ieee.org/802-ec/dcn/21/ec-21-0306-01-ACSD-p802-3df
.pdf and request approval to progress the IEEE P802.3df draft to IEEE
Standards Association ballot


M: Mark Nowell
S:  Piers Dawe
Technical (>=75%)
802.3 voters only
Result: passed by unanimous consent 4:11 p.m.



                                                                                                                                    14

## Page 15

12 July 2023





                                                                                                                                    15

## Page 16

Straw Poll #8:


I would support defining only one DER0 value of 2.67e-5 (equivalent to
measured BER of 4e-5 with precoding ON) as the total allocation for
AUIs within a PHY (BER division between C2C and C2M as well as the
measurement method to be determined later)
Results (all): Y: 83, N: 1, NMI: 2, A:15





                                                                                                                                    16

## Page 17

Straw Poll #9


I would support the direction of a RXFFE based reference RX to the
200G/lane AUI C2M and AUI C2C
Results (all): Y: 61, N: 0, NMI: 10,  A: 26





                                                                                                                                    17

## Page 18

Straw Poll #10:


I believe the maximum IL (die-die) target for 200G per lane AUI C2M
should be:
A. 32 dB
B. 36 dB
C. NMI
D.  abstain


Results (all):  A: 29,  B: 18,  C: 21  , D: 33
Results (802.3 voters)  A: 26 B: 16  C:  16,  D: 22




                                                                                                                                    18

## Page 19

Straw Poll #11


I would support adopting the direction of adding an option to support
only RS544 FEC (aka Bypass Inner FEC) for the single wavelength 500m
and 2km optical PMDs with the mechanism to enable it remaining TBD


Results (all): Y: 69 , N: 15  , A: 15





                                                                                                                                    19

## Page 20

Straw Poll #12


I would support adopting the following as baselines for 800G-LR1 and
800G-ER1:
  • LR1 Logic baseline: kota_3dj_01a_2307.pdf
  • LR1 Optics baseline: maniloff_3dj_01_2307.pdf (slides 7-9)
  • ER1 Logic baseline: nicholl_3dj_02a_2307.pdf
  • ER1 Optics Baseline: williams_3dj_01a_2305.pdf (slides 7-10)


Results (all): Y: 50 , N: 29  , A: 27
Results (802.3 voters): Y: 40, N: 26, A: 19




                                                                                                                                    20

## Page 21

13 July 2023





                                                                                                                                    21

## Page 22

Motion #4


Move to adopt the direction of adding an option to support only RS544
FEC (aka Bypass Inner FEC) for the single wavelength 500m and 2km
optical PMDs with the mechanism to enable it remaining TBD


M:  Brian Welch
S:  Zvi Rechtman
Technical (>=75%)
802.3 voters only
Result: passed by unanimous consent. 8:14 a.m.



                                                                                                                                    22

## Page 23

Straw Poll #13


I would support adoption of BCH FEC as defined in
kota_3dj_01a_2307.pdf slides 6-18 as the baseline FEC specification for
the single wavelength 10 km 800Gb/s optical PMD.


Results (all): Y: 66,  N: 19,  A: 35
results (802.3 voters)  Y: 62, N: 17 A: 20





                                                                                                                                    23

## Page 24

Motion #5

Move to adopt BCH FEC as defined in kota_3dj_01a_2307.pdf slides
6-18 as the baseline FEC specification for the single wavelength 10 km
800Gb/s optical PMD.

M:  Eric Maniloff
S:  Peter Stassar
Technical (>=75%)
802.3 voters only
Result:  Y: 60  , N: 14, A: 20
motion passed 8:35 a.m.





                                                                                                                                    24

## Page 25

Straw Poll #14:


I would support adoption of the O band optical parameters as defined
in maniloff_3dj_01_2307.pdf slides 7-9 as the baseline optical
specification for the single wavelength 10 km 800Gb/s optical PMD


Results (all):   Y:  44, N: 12    , NMI: 30     , A: 30





                                                                                                                                    25

## Page 26

Straw Poll #15

I support the use of the CD_Q methodology (with values TBD) as
described in johnson_3dj_01a_2307 and liu_3dj_01_2307 to specify
chromatic dispersion (CD) for initial baseline specifications for 200G per
lane PAM4 PMDs


A: Yes
B: No, wait for more accurate CD_Q values from ITU-T
C: No, continue to use traditional worst case CD values
D: Abstain
Results (all):  A: 72,  B: 8,  C: 1,  D: 33



                                                                                                                                    26

## Page 27

Motion #6

Move to adopt one DER0 value of 2.67e-5 (equivalent to measured BER
of 4e-5 with precoding ON) as the total allocation for 200Gbps/lane
AUIs within a PHY (BER division between C2C and C2M as well as the
measurement method to be determined later)


M: Adee Ran
S: Tobey P.-R. Li
Technical (>=75%)
802.3 voters only
Result: passed by unanimous consent. 9:19 a.m.



                                                                                                                                    27

## Page 28

Motion #7


Move to adopt a die-to-die insertion loss <= 40 dB at 53.125 GHz for
200GBASE-CR1, 400GBASE-CR2, 800GBASE-CR4 and 1.6TBASE-CR8
PHYs


M: Mike Li
S: Nathan Tracy
Technical (>=75%)
802.3 voters only
Result: passed by unanimous consent. 9:25 a.m.



                                                                                                                                    28

## Page 29

Motion #8


Move to adopt stateless 64b/66b encode and decode, as defined in
opsasnick_3dj_01a_2307.pdf slides 7 and 8, as an option for 200GbE
and 400GbE for all 200G/lane PHY/PMDs


M: Eugene Opsasnick
S: Mark Gustlin
Technical (>=75%)
802.3 voters only
Results: passed by unanimous consent. 9:29 a.m.



                                                                                                                                    29

## Page 30

Motion #9:


Move to adopt the same inner FEC architecture used for
200GbE/400GbE/800GbE for 1.6TbE SMF optical PMDs (500m/2km)


M:  Ali Ghiasi
S:  Kishore Kota
Technical (>=75%)
802.3 voters only
Result: passed by unanimous consent. 9:32 a.m.





                                                                                                                                    30

## Page 31

Motion #10

Move to adopt the 4x RS codewords interleaving for 200GbE and 400
GbE using 200G/lane AUIs or PMDs, as shown in slides 4-6 and 10 of
he_3dj_02a_2307 along with deskew (alignment) to codeword
boundaries for 100G/lane input lanes.


M:  Xiang He
S:  Adee Ran
Technical (>=75%)
802.3 voters only
Result: passed by unanimous consent. 9:38 a.m.



                                                                                                                                    31

## Page 32

Motion #11


Move to adopt the FEC_I sublayer architecture with 200G throughput
convolutional interleaver as shown in slides 6-11 of he_3dj_01_2307
for 200G/400G/800G/1.6TbE


M:  Xiang He
S:  Gary Nicholl
Technical (>=75%)
802.3 voters only
Result: passed by unanimous consent. 9:42 a.m.



                                                                                                                                    32

## Page 33

Motion #12


Motion to adopt using the self-sync technique for inner FEC as
described on page 6 of he_3dj_03b_2307, with exact policy for
determining lock TBD.


M: Xiang He
S: Mark Gustlin
Technical (>=75%)
802.3 voters only
Result: withdrawn at 9:55 a.m.



                                                                                                                                    33

## Page 34

Motion #13


Move to table motion #12


M:  Ali Ghiasi
S: Mike Dudek
 Procedural (>50%)
802.3 voters only
Result:  Yes: 27, N:  34, A: 23
Motion fails 9:54 a.m.




                                                                                                                                    34

## Page 35

Motion #14

Move that the P802.3dj Task Force approve:
 ●IEEE_802d3_to_OIF_3dj_2307_draft_redacted.pdf and
   IEEE_802d3_to_OIF_3cw_2307_draft_redacted.pdf with editorial
   license granted to the Chair (or his appointed agent) as liaison
   communications from the IEEE 802.3 Working Group to OIF.
M: Tom Huber
S:  Eric Maniloff
Technical (>=75%)
802.3 voters only
Results: Passed by unanimous consent. 10:50 a.m.



                                                                                                                                    35

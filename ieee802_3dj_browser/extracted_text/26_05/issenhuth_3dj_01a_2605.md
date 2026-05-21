# Update

## Page 1

802.3dj D3.0
        Comment Resolution
              Optical Topics

            Tom Issenhuth (Huawei), Optical Track Lead Editor
                  Matt Brown (Qualcomm), 802.3dj Chief Editor
                Guangcan Mi (Huawei), Optical Track Editor
                 Roberto Rodes (Coherent), Optical Track Editor





May 2026                                                        IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the various optical-track comments.





May 2026                                                        IEEE P802.3dj Task Force                                                                2

## Page 3

TDECQ related comments


 Comments #465, 466, 70, 468, 221, 469, 220, 472,
                473, 470, 308, 448





May 2026                                                        IEEE P802.3dj Task Force                                                                3

## Page 4

Reference equalizer tap



      #465 Fix the main tap position e.g. at position 4, and add up to 3
      more FFE taps as necessary to preserve the FFE's effectiveness.
     Remove the variable a in Figure 180-10
      🡪change to the tap weight too?

                                                No update needed for this comment





                                                                        18

                                                                 3





              -3
                                              14





   May 2026                                                        IEEE P802.3dj Task Force                                                                4

## Page 5

Table 180–16—Reference equalizer tap coefficients

                                                 Summary of proposed changes





                                                               #466， change limit to 0.9





                                                           Need Discussion
                                                            #70， change to |w(1)/w(0) - w(-1)/w(0)|
                                                                      #468, change to w(1)/w(0) – b(1) - w(-1)/w(0)

                                                          Need Discussion
                                                            #221， change to 0.33 (w/ OMA_TDECQ/2)
                                                                     #469, change to 0.35 w/ OMA_outer/2, or 0.55 w/ OMA_TDECQ/2

                                                            #220， change to OMA_TDECQ/2
   May 2026                                                        IEEE P802.3dj Task Force                                                                5

## Page 6

Histogram spacing and width


Two vertical histograms are measured through the eye diagram, nominally centered at 0.45 UI and 0.55 UI.Each of the
histogram windows spans all of the modulation levels of the eye diagram, as illustrated in Figure 180–11. The precise time
position of the pair of histograms is adjusted to minimize TDECQ while keeping the histograms spaced 0.1 UI apart.



  472: histogram window spacing change to
               a)  0.09375 UI for 32 s/UI
               b)   0.09 UI for 50 s/UI.
  473: histogram window width change to
                c)   1/32 = 0.03125 UI for 32 s/UI
               d)   0.02 UI for 50 s/UI.


  Change "nominally centered at 0.45 UI and 0.55 UI" to
       470: "with histogram windows centered 0.1 UI apart.
       308: “approximately centered at 0.45 UI and 0.55 UI
      Swenson_01a p7: nominally centered at .05 UI before and after sampling phase 𝜙0




  May 2026                                                        IEEE P802.3dj Task Force                                                                6

## Page 7

Power Budget 448



     Power Budget                6.7   7.2               dB

      Operating distance         500              m

     Channel insertion loss       3                     dB

     Maximum discrete           -35                    dB
       reflectance

       Allocation for penalties        3.7   4.2=3.8+0.2+0.2      dB

                        TDECQmax  MPI DGD
  Depending changes:
   ●  Tx OMA_min
                                                                     The channel insertion loss of 3 dB shown in this illustrative link power budget is valid for a
   ●  Rx Sensitivity                                   maximum MPI penalty of 0.1 dB, which depends on the number and value of discrete
   ●  SRS                                                                   reflectances present in the link. This channel insertion loss may be reduced by up to 0.5 dB
                                                                             depending on the discrete reflectances in the link as shown in Table 180–12.
   ●   Footnote b where MPI impacts
        channel insertion loss as shown in
        Table 180-12

May 2026                                                        IEEE P802.3dj Task Force                                                                7

## Page 8

Miscellaneous comments





May 2026                                                        IEEE P802.3dj Task Force                                                                8

## Page 9

SRS sinusoidal amplitude interferer
 Comment I-302                                      For PMDs deﬁned in Clause 180 and 181, the repetition rate of the interleave
                                                            codeword set (4 codewords) is as follows:
                                                            200GBASE-DR1: 9.8 MHz (212.5 GHz / (5440*4))
                                                            400GBASE-DR2: 20 MHz
                                                             800GBASE-DR4/FR4-500: 39 MHz
                                                                1.6BASE-DR8: 78 MHz

                                                                    For PMDs deﬁned in Clause 182 and 183, the repetition rate of the interleave
                                                            codeword set (12 codewords) is as follows:
                                                              200GBASE-DR1-2: 3.2 MHz (212.5 GHz / (5440*12))
                                                              400GBASE-DR2-2: 6.5 MHz
                                                              800GBASE-DR4-2/FR4/LR4: 13 MHz
                                                                  1.6BASE-DR8-2: 26 MHz

                                                           The suggested remedy seems to both increase the lower limit and remove the
                                                                 upper limit.

                                                                   Options for new exception:
                                                                  – “The sinusoidal amplitude interferer may be set at any frequency between 200 MHz
                                                                    and 2 GHz”
                                                                  – “The sinusoidal amplitude interferer may be set at any frequency greater than 200
From 121.8.10                                        MHz”





 May 2026                                                        IEEE P802.3dj Task Force                                                                9

## Page 10

SRS sinusoidal amplitude interferer
 Comment I-302

                                            Text in CL180





May 2026                                                        IEEE P802.3dj Task Force                                                               10

## Page 11

Reference receiver
 Comment I-452





May 2026                                                        IEEE P802.3dj Task Force                                                                    11

## Page 12

Block diagram, TP2 patch cord
 Comment I-434





May 2026                                                        IEEE P802.3dj Task Force                                                               12

## Page 13

Extinction ratio
 Comment I-490





May 2026                                                        IEEE P802.3dj Task Force                                                               13

## Page 14

TFSEH Cleanup


 Comments #43, 121, 122, 123, 124, 293, 481, 485,
                  486, 487, 488





May 2026                                                        IEEE P802.3dj Task Force                                                               14

## Page 15

TFSEH Cleanup
Comments #43, 121, 122, 123, 124, 293, 481, 485, 486, 487, 488





 May 2026                                                        IEEE P802.3dj Task Force                                                               15

## Page 16

TFSEH Cleanup
 Proposed replacement text for 180.9.9 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               16

## Page 17

TFSEH Cleanup
  Proposed replacement text for 180.9.9 - working


180.9.9 Transmitter functional test (TFT)


The transmitter functional test uses a functional receiver (FRx) defined in 180.9.9.1 to measure a transmitter functional symbol error histogram (TFSEH) defined in 180.9.9.2. A
block diagram showing the functional receiver is shown in Figure 180–12. The transmitter under test is connected to the functional receiver by a test fiber which meets the
requirements in 180.9.6.2. Full compliance with 180.9.6.2 requires the test fiber to provide back reflection with polarization state resulting in the greatest RIN. Other test fibers,
including patch cords, may be used for additional tests.
The transmitter under test is configured with precoding set appropriately for the functional receiver being used in the test. The appropriate precoding state may be
communicated via the ILT function or by other means.
The test block error histograms are measured using the method described in 174A.9.3.





 May 2026                                                        IEEE P802.3dj Task Force                                                               17

## Page 18

TFSEH Cleanup
 Proposed replacement text for 180.9.9.1 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               18

## Page 19

TFSEH Cleanup
  Proposed replacement text for 180.9.9.1 - working


180.9.9.1 Functional receiver (FRx) definition


The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver (ORx) that complies with the characteristics in Table 180–8. The VOA and test
fiber approximate the compliance channel as given in Table 180–15. The VOA level is set to the value given by Equation (180–1), in which the first and second terms normalize
differences in test fibers and optical receivers, respectively, so that symbol error counts are repeatable across different conditions.

        VOA_level = Test_fiber_correction + ORx_TECQ_correction – Test_margin
where:
         Test_fiber_correction                   is given by Equation (180–2), and is the difference between the power budget used to determine the transmitter under test
OMAouter (min) and the best estimate of the test fiber power budget
        ORx_TECQ_correction      is the difference between receiver sensitivity (max) as given in Table 180–8 and ORx receiver sensitivity, both at transmitter under test
TECQ, and is given by Equation (180–5)
        Test_margin                             is the additional ORx_OMA, to improve SNR of the transmitter functional test. It equals 1.5 dB, which decreases the required ORx
operating BER to 2.4 × 10–5

         Test_fiber_correction = Tx_DUT_power_budget – Test_fiber_power_budget
where:
        Tx_DUT_power_budget      is the transmitter under test power budget except instead of the TDECQ max value, uses the TDECQ value measured over the test fiber
specified in Table 180–9, and is given by Equation (180–3)
         Test_fiber_power_budget   is the power budget of the test fiber using the best estimates of the test fiber channel insertion loss, MPI and DGD penalties, and TDECQ of
the DUT over the test fiber and is given by Equation (180–4)





 May 2026                                                        IEEE P802.3dj Task Force                                                               19

## Page 20

TFSEH Cleanup
 Proposed replacement text for 180.9.9.1 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               20

## Page 21

TFSEH Cleanup
  Proposed replacement text for 180.9.9.1 - working



        Tx_DUT_power_budget = Channel_insertion_loss + MPI_and_DGD_penalties_allocation + max(DUT_TECQ, DUT_TDECQ)
where:
         Channel_insertion_loss                is the “Channel insertion loss” as given in Table 180–9
        MPI_and_DGD_penalties_allocation             is the allocation for MPI and DGD penalties as given in Table 180–9
       DUT_TECQ                   is the measured TECQ for the transmitter under test
       DUT_TDECQ                  is the measured TDECQ for the transmitter under test

         Test_fiber_power_budget = Test_fiber_loss + Test_fiber_MPI_and_DGD_penalties + Test_fiber_DUT_TDECQ
where:
         Test_fiber_loss               is the best estimate of the actual channel insertion loss of the test fiber
        Test_fiber_MPI_and_DGD_penalties             is the best estimate of the actual MPI and DGD penalties of the test fiber
        Test_fiber_DUT_TDECQ                is the best estimate of the transmitter under test actual TDECQ value over the test fiber. An example estimate is the measured
DUT_TECQ value plus the best estimate of the actual transmitter under test CD penalty over the test fiber

ORx_TECQ_correction = RxS_OMA_max_at_DUT_TECQ – ORx_RxS_OMA_at_DUT_TECQ
where:
       RxS_OMA_max_at_DUT_TECQ                   is the receiver sensitivity OMA (max) spec at the measured TECQ of the transmitter under test
       ORx_RxS_OMA_at_DUT_TECQ                  is the actual ORx receiver sensitivity OMA at the TECQ measured for the transmitter under test





 May 2026                                                        IEEE P802.3dj Task Force                                                               21

## Page 22

TFSEH Cleanup
 Proposed replacement text for 180.9.9.2 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               22

## Page 23

TFSEH Cleanup
  Proposed replacement text for 180.9.9.2 - working


180.9.9.2 Test functional symbol error histogram (TFSEH)


The transmitter functional symbol error histogram mask for each lane is given in Table 180–18 and is measured using the test pattern as given in Table 180–14.

The limit Hmax(k) is calculated using the method in 174A.9.5 using ORx operating BER = 2.4 × 10–5 and p = 1. This operating BER is ORx_RxS BER decreased by amount
corresponding to Test_margin increase of ORx_RxS_OMA. This improves the measurement SNR of the transmitter functional test. ORx and Test_margin are defined in 180.9.9.1.

Minimum measurement time is 60 seconds.

A probable failure is indicated by exceeding the transmitter functional symbol error histogram mask defined in Table 180–18, or by one or more counts in test symbol errors k per
test block with k greater than 8.





 May 2026                                                        IEEE P802.3dj Task Force                                                               23

## Page 24

TFSEH Cleanup
 Proposed replacement text for 180.9.9.2 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               24

## Page 25

TFSEH Cleanup
  Proposed replacement text for 180.9.9.2 - working


180.9.9.2 Test functional symbol error histogram (TFSEH)



Table 180-18 Transmitter functional symbol error mask

Test symbol errors per test block, k (see 174A.9.5)   Probability Hmax(k)
1                                                   1.15 × 10–1
2                                                   7.47 × 10–3
3                                                   3.24 × 10–4
4                                                   1.05 × 10–5
5                                                   2.73 × 10–7
6                                                   5.88 × 10–9
7                                                   1.08 × 10–10
8                                                   1.75 × 10–12

Editor’s note: In “Table 180-14 Mapping of parameters to test patterns and related subclauses” change the parameter name “Transmitter
functional symbol error histogram” to “Transmitter functional test”.





 May 2026                                                        IEEE P802.3dj Task Force                                                               25

## Page 26

TFSEH Cleanup
 Proposed replacement text for 181.9.9 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               26

## Page 27

TFSEH Cleanup
  Proposed replacement text for 181.9.9 - working


181.9.9 Transmitter functional test


The transmitter functional symbol error histogram is measured using the method defined in 180.9.9 with the following exceptions:
        The transmitter under test is connected to the functional receiver by a test fiber which meets the requirements in 181.9.6.1. Full compliance with 181.9.6.1 requires the
test fiber to provide back reflection with polarization state resulting in the greatest RIN. Other test fibers, including patch cords, may be used for additional tests.

where in 180.9.9.1
        The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver (ORx) that complies with characteristics as given in Table 181–6. VOA
and the test fiber approximate the compliance channel as given in Table 181–13.

where in Equation (180–2)
T       x_DUT_power_budget is the transmitter under test power budget for the specific test fiber as given in Table 181–7, except uses measured instead of max TDECQ value
and is given by Equation (180–3).

where in Equation (180–3)
         Channel_insertion_loss is the “Channel insertion loss” as given in Table 181–7.
        MPI_and_DGD_penalties_allocation is the allocation for MPI and DGD penalties as given in Table 181–7.

where in 180.9.9.2
        The transmitter functional symbol error histogram mask per each lane is given in Table 180–18 and is measured using the test pattern as given in Table 181–12.


Editor’s note: In “Table 181-12 Mapping of parameters to test patterns and related subclauses” change the parameter name “Transmitter
functional symbol error histogram” to “Transmitter functional test”.





 May 2026                                                        IEEE P802.3dj Task Force                                                               27

## Page 28

TFSEH Cleanup
 Proposed replacement text for 182.9.9 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               28

## Page 29

TFSEH Cleanup
  Proposed replacement text for 182.9.9 - working


182.9.9 Transmitter functional test


The transmitter functional symbol error histogram is measured using the method defined in 180.9.9 with the following exceptions:
        The transmitter under test is connected to the functional receiver by a test fiber which meets the requirements in 182.9.6.1. Full compliance with 182.9.6.1 requires the
test fiber to provide back reflection with polarization state resulting in the greatest RIN. Other test fibers, including patch cords, may be used for additional tests.

where in 180.9.9.1
        The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver (ORx) that complies with characteristics as given in Table 182–8. VOA
and the test fiber approximate the compliance channel as given in Table 182–15.

where in Equation (180–2)
        Tx_DUT_power_budget is the transmitter under test power budget for the specific fiber under test as given in Table 182–9, except uses measured instead of max
TDECQ value and is given by Equation (180–3).

where in Equation (180–3)
         Channel_insertion_loss is the “Channel insertion loss” as given in Table 182–9.
        MPI_and_DGD_penalties_allocation is the allocation for MPI and DGD penalties as given in Table 182–9.

where in 180.9.9.2
        The transmitter functional symbol error histogram mask per each lane is given in Table 180–18 and is measured using the test pattern as given in Table 182–14.

Editor’s note: In “Table 182-14 Mapping of parameters to test patterns and related subclauses” change the parameter name “Transmitter
functional symbol error histogram” to “Transmitter functional test”.





 May 2026                                                        IEEE P802.3dj Task Force                                                               29

## Page 30

TFSEH Cleanup
 Proposed replacement text for 183.9.9 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               30

## Page 31

TFSEH Cleanup
  Proposed replacement text for 183.9.9 - working


183.9.9 Transmitter functional test


The transmitter functional symbol error histogram is measured using the method defined in 180.9.9 with the following exceptions:
        The transmitter under test is connected to the functional receiver by a test fiber which meets the requirements in 183.9.6.1. Full compliance with 183.9.6.1 requires the
test fiber to provide back reflection with polarization state resulting in the greatest RIN. Other test fibers, including patch cords, may be used for additional tests.

where in 180.9.9.1
        The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver (ORx) that complies with characteristics as given in Table 183–7. VOA
and the test fiber approximate the compliance channel as given in Table 183–15.

where in Equation (180–2)
        Tx_DUT_power_budget is the transmitter under test power budget for the specific fiber under test as given in Table 183–8, except uses measured instead of max
TDECQ value and is given by Equation (180–3).

where in Equation (180–3)
         Channel_insertion_loss is the “Channel insertion loss” as given in Table 183–8.
        MPI_and_DGD_penalties_allocation is the allocation for MPI and DGD penalties as given in Table 183–8.

where in 180.9.9.2
        The transmitter functional symbol error histogram mask per per each lane is given in Table 180–18 and is measured using the test pattern as given in Table 183–14.

Editor’s note: In “Table 183-14 Mapping of parameters to test patterns and related subclauses” change the parameter name “Transmitter
functional symbol error histogram” to “Transmitter functional test”.





 May 2026                                                        IEEE P802.3dj Task Force                                                               31

## Page 32

Receiver Sensitivity
        Receiver Sensitivity - SEH



     Comments #44, 295, 493, 93, 226, 296





May 2026                                                        IEEE P802.3dj Task Force                                                               32

## Page 33

Receiver sensitivity
 Comments #44, 295, 493, 93, 226, 296





May 2026                                                        IEEE P802.3dj Task Force                                                               33

## Page 34

Receiver sensitivity
 Proposed replacement text for 180.9.15 - Clean





May 2026                                                        IEEE P802.3dj Task Force                                                               34

## Page 35

Receiver sensitivity
 Proposed replacement text for 180.9.15 - Clean





May 2026                                                        IEEE P802.3dj Task Force                                                               35

## Page 36

Receiver sensitivity
 Proposed replacement text for 180.9.15 - Clean





May 2026                                                        IEEE P802.3dj Task Force                                                               36

## Page 37

Receiver sensitivity
 Proposed replacement text for 180.9.15 - Clean





May 2026                                                        IEEE P802.3dj Task Force                                                               37

## Page 38

Receiver sensitivity
  Proposed replacement text for 180.9.15 - working


180.9.15 Receiver sensitivity


The receiver sensitivity (OMAouter) of each lane shall be within the limits given in Table 180–8 if measured at the signaling rate given in Table 180–8 using a test pattern for
specified receiver sensitivity in Table 180–14. The conformance test signal applied at TP3 meets the transmitter requirements in Table 180–7 followed by an attenuator.

The TECQ of the conformance test signal is measured according to 180.9.6, except that the test fiber is not used. The measured value of TECQ is then used to calculate the limit
for receiver sensitivity (OMAouter) as specified in Table 180–8.

Precoding (see 176.7.1.2) is enabled if the receiver requests precoding using the ILT function.

The measured receiver sensitivity is the lowest value of OMAouter where the PMD receiver meets the BLER requirements in 180.2, measured at the PMA using the test method in
either 174A.9.5, 174A.9.6, or 174A.9.7 with parameters provided in Table 180–20. The error mask Hmax(k) to be used in the method of 174A.9.5 is provided in Table 180–21.

The Low-stressed Receiver Sensitivity (LRS) conformance test signal at TP3 meets the transmit characteristics given in Table 180–7 except for characteristics in Table 180–19.





 May 2026                                                        IEEE P802.3dj Task Force                                                               38

## Page 39

Receiver sensitivity
  Proposed replacement text for 180.9.15 - working


Table 180-19 LRS conformance test signal exceptions to transmit characteristics

Parameter                        Reference           Value         Unit
TECQ (max)                          180.9.8                1.8         dB
TECQ (min)                          180.9.8                1.4         dB
Overshoot and undershoot (max)     180.9.10            10       %
Extinction ratio (max)                180.9.12               5.5         dB
Extinction ratio (min)                180.9.12               4.5         dB
Transition time (max)                180.9.13               6.5          ps
Transition time (min)                 180.9.13               4.5          ps
ORL tolerance (max)        —                    15.5        dB


NOTE—When measuring receiver sensitivity of a complete PHY at the PCS using the method of 174A.11 (see 180.2), a different value of BERadded is required.

NOTE—If the statistical projection is modeled accurately by a linear fit extrapolation, a means to provide statistical projection of the measured histograms (see174A.9.3) in order
to reduce test time follows. Extrapolate the measured histogram to Hm(i)(16) using a line determined by a linear fit of log10(Hm(i)(k)), for k = 1 to n, where n is the largest value of
k, where all bins from 0 to n have a count greater than 2.





 May 2026                                                        IEEE P802.3dj Task Force                                                               39

## Page 40

Receiver sensitivity
  Proposed replacement text for 180.9.15 - working


Table 180-20 Error ratio parameters

Parameter                         Value

P
      200GBASE-DR1            1
      400GBASE-DR2            2
      800GBASE-DR4            4
      1.6TBASE-DR8             8
BLER limit                           1.45 × 10–11
BERtotal                             2.921 × 10–4
BERadded                              6.4 × 10–5
BERmax                              2.28 × 10–4





 May 2026                                                        IEEE P802.3dj Task Force                                                               40

## Page 41

Receiver sensitivity
  Proposed replacement text for 180.9.15 - working


Table 180-21 Receiver error mask

Test symbol errors per test block, k (see 174A.9.5)           Probability Hmax(k)
                                                 p=1         p=2         p=4         p=8
1                                                             3.6 × 10–1     3.3 × 10–1     2.3 × 10–1     1.3 × 10–1
2                                                             2.2 × 10–1     1.0 × 10–1     3.5 × 10–2     1.0 × 10–2
3                                                             9.2 × 10–2     2.1 × 10–2     3.6 × 10–3     5.1 × 10–4
4                                                             2.8 × 10–2     3.3 × 10–3     2.7 × 10–4     1.9 × 10–5
5                                                             7.0 × 10–3     4.0 × 10–4     1.6 × 10–5     5.5 × 10–7
6                                                             1.4 × 10–3     4.1 × 10–5     8.2 × 10–7     1.3 × 10–8
7                                                             2.5 × 10–4     3.5 × 10–6     3.5 × 10–8     2.7 × 10–10
8                                                             3.9 × 10–5     2.7 × 10–7     1.3 × 10–9     4.7 × 10–12
9                                                             5.2 × 10–6     1.8 × 10-8      4.1 × 10–11    7.1 × 10–14
10                                                            6.4 × 10-7      1.1 × 10-9      1.2 × 10–12    9.6 × 10–16
11                                                            7.1 × 10–8     5.8 × 10–11    3.1 × 10–14    1.2 × 10–17
12                                                            7.2 × 10–9     2.9 × 10–12    7.5 × 10–16    1.3 × 10–19
13                                                            6.7 × 10–10    1.3 × 10–13    1.6 × 10–17    1.2 × 10–21
14                                                            5.8 × 10–11    5.6 × 10–15    3.3 × 10–19    1.1 × 10–23
15                                                            4.7 × 10–12    2.2 × 10–16    6.1 × 10–21    9.1 × 10–26
16                                                            3.8 × 10–13    8.3 × 10–18    1.1 × 10–22    6.9 × 10–28





 May 2026                                                        IEEE P802.3dj Task Force                                                               41

## Page 42

Receiver sensitivity
 Proposed replacement text for 181.9.15 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               42

## Page 43

Receiver sensitivity
  Proposed replacement text for 181.9.15 - working


181.9.15 Receiver sensitivity
The receiver sensitivity (OMAouter) of each lane shall be within the limits given in Table 181–6 if measured at the signaling rate given in Table 181–6 using a test pattern specified
for receiver sensitivity in Table 181–12. The conformance test signal applied at TP3 meets the transmitter requirements in Table 181–5 followed by an attenuator. An optical
demultiplexer may be used to separate the lane having the wavelength for the lane under test as specified in Table 181–6 for calibrating the TECQ.

The TECQ of the conformance test signal is measured according to 181.9.8, except that the test fiber is not used. The measured value of TECQ is then used to calculate the limit
for receiver sensitivity (OMAouter) as specified in Table 181–6.

Precoding (see 176.7.1.2) is enabled if the receiver requests precoding using the ILT function.

The measured receiver sensitivity is the lowest value of OMAouter where the PMD receiver meets the BLER requirements in 181.2, measured at the PMA using the test method in
either 174A.9.5, 174A.9.6, or 174A.9.7 with parameters provided in Table 180–20 and p = 4. The error mask Hmax(k) to be used in the method of 174A.9.5 is provided in Table
180–21 in the column for p = 4.

The Low-stressed Receiver Sensitivity (LRS) conformance test signal at TP3 meets the transmit characteristics given in Table 181–5 except for characteristics in Table 180–19
with references in 181.9.


NOTE—When measuring receiver sensitivity of a complete PHY at the PCS using the method of 174A.11 (see 181.2), a different value of BERadded is required.

NOTE—If the statistical projection is modeled accurately by a linear fit extrapolation, a means to provide statistical projection of the measured histograms (see174A.9.3) in order
to reduce test time follows. Extrapolate the measured histogram to Hm(i)(16) using a line determined by a linear fit of log10(Hm(i)(k)), for k = 1 to n, where n is the largest value of
k, where all bins from 0 to n have a count greater than 2.





 May 2026                                                        IEEE P802.3dj Task Force                                                               43

## Page 44

Receiver sensitivity
 Proposed replacement text for 182.9.15 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               44

## Page 45

Receiver sensitivity
  Proposed replacement text for 182.9.15 - working


182.9.15 Receiver sensitivity
The receiver sensitivity (OMAouter) of each lane shall be within the limits given in Table 182–8 if measured at the signaling rate given in Table 182–8 using a test pattern specified
for receiver sensitivity in Table 182–14. The conformance test signal applied at TP3 meets the transmitter requirements in Table 182–7 followed by an attenuator.

The TECQ of the conformance test signal is measured according to 182.9.6, except that the test fiber is not used. The measured value of TECQ is then used to calculate the limit
for receiver sensitivity (OMAouter) as specified in Table 182–8.

Precoding (see 176.7.1.2) is enabled if the receiver requests precoding using the ILT function.

The measured receiver sensitivity is the lowest value of OMAouter where the PMD receiver meets the BLER requirements in 181.2, measured at the PMA using the test method in
either 174A.9.5, 174A.9.6, or 174A.9.7 with parameters provided in Table 180–20 and p = 4. The error mask Hmax(k) to be used in the method of 174A.9.5 is provided in Table
180–21.

The Low-stressed Receiver Sensitivity (LRS) conformance test signal at TP3 meets the transmit characteristics given in Table 182–7 except for characteristics in Table 180–19
with references in 182.9.


NOTE—When measuring receiver sensitivity of a complete PHY at the PCS using the method of 174A.11 (see 181.2), a different value of BERadded is required.

NOTE—If the statistical projection is modeled accurately by a linear fit extrapolation, a means to provide statistical projection of the measured histograms (see174A.9.3) in order
to reduce test time follows. Extrapolate the measured histogram to Hm(i)(16) using a line determined by a linear fit of log10(Hm(i)(k)), for k = 1 to n, where n is the largest value of
k, where all bins from 0 to n have a count greater than 2.





 May 2026                                                        IEEE P802.3dj Task Force                                                               45

## Page 46

Receiver sensitivity
 Proposed replacement text for 180.9.9.2 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               46

## Page 47

Receiver sensitivity
  Proposed replacement text for 180.9.9.2 - working


Table 182-18 Error ratio parameters

Parameter                         Value

P
      200GBASE-DR1-2           1
      400GBASE-DR2-2           2
      800GBASE-DR4-2           4
      1.6TBASE-DR8-2           8
BLER limit                           1.45 × 10–11
BERtotal                             2.921 × 10–4
BERadded                              6.4 × 10–5
BERmax                              2.28 × 10–4





 May 2026                                                        IEEE P802.3dj Task Force                                                               47

## Page 48

Receiver sensitivity
 Proposed replacement text for 183.9.15 - clean





May 2026                                                        IEEE P802.3dj Task Force                                                               48

## Page 49

Receiver sensitivity
  Proposed replacement text for 183.9.15 - working


183.9.15 Receiver sensitivity
The receiver sensitivity (OMAouter) of each lane shall be within the limits given in Table 183–7 if measured at the signaling rate given in Table 183–7 using a test pattern specified
for receiver sensitivity in Table 183–14. The conformance test signal applied at TP3 meets the transmitter requirements in Table 183–6 followed by an attenuator. An optical
demultiplexer may be used to separate the lane having the wavelength for the lane under test as specified in Table 183–7 for calibrating the TECQ.

The TECQ of the conformance test signal is measured according to 183.9.8, except that the test fiber is not used. The measured value of TECQ is then used to calculate the limit
for receiver sensitivity (OMAouter) as specified in Table 183–7.

Precoding (see 176.7.1.2) is enabled if the receiver requests precoding using the ILT function.

The measured receiver sensitivity is the lowest value of OMAouter where the PMD receiver meets the BLER requirements in 181.2, measured at the PMA using the test method in
either 174A.9.5, 174A.9.6, or 174A.9.7 with parameters provided in Table 182–18. The error mask Hmax(k) to be used in the method of 174A.9.5 is provided in Table 180–21 in the
column for p = 4.

The Low-stressed Receiver Sensitivity (LRS) conformance test signal at TP3 meets the transmit characteristics given in Table 183–7 except for characteristics in Table 180–19
with references in 183.9.


NOTE—When measuring receiver sensitivity of a complete PHY at the PCS using the method of 174A.11 (see 182.2), a different value of BERadded is required.

NOTE—If the statistical projection is modeled accurately by a linear fit extrapolation, a means to provide statistical projection of the measured histograms (see174A.9.3) in order
to reduce test time follows. Extrapolate the measured histogram to Hm(i)(16) using a line determined by a linear fit of log10(Hm(i)(k)), for k = 1 to n, where n is the largest value of
k, where all bins from 0 to n have a count greater than 2.





 May 2026                                                        IEEE P802.3dj Task Force                                                               49

## Page 50

474





May 2026                                                        IEEE P802.3dj Task Force                                                               50

## Page 51

May 2026                                                        IEEE P802.3dj Task Force                                                               51

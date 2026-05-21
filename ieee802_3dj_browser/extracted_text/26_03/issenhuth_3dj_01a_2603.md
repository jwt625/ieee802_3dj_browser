# Transmitter Functional Test Proposal

## Page 1

Proposal for updating text relating to TFSEH                                                             D0.2c
                                                                                            11 March 2026


                                                                                                 1Transmitter Functional Test Proposal                         2
                                                                                                 3
                                                                                                 4
                                                                                                 5
                                                                                                 6
This document is a proposal for updating text relating to TFSEH including potential                                                                                                 7
changes to the transmitter functional symbol error histogram (TFSEH) parameter and          8
method.                                                                                         9
                                                                                                 10
                                                                                                    11
                                                                                                 12
                                                                                                 13
        Tom Issenhuth (Huawei)                                                      14
                                                                                                 15
                                                                                                 16            Chris Cole (Coherent)                                                                                                 17
                                                                                                 18
           Roberto Rodes (Coherent)                                                    19
                                                                                                 20
                                                                                                 21
          Mike Dudek (Marvell)                                                        22
                                                                                                 23
                                                                                                 24
          Guangcan Mi (Huawei)                                                       25
                                                                                                 26
                                                                                                 27
                                                                                                 28
                                                                                                 29
                                                                                                 30
                                                                                                 31
                                                                                                 32
                                                                                                 33
                                                                                                 34
                                                                                                 35
                                                                                                 36
                                                                                                 37
                                                                                                 38
                                                                                                 39
                                                                                                 40
                                                                                                 41
                                                                                                 42
                                                                                                 43
                                                                                                 44
                                                                                                 45
                                                                                                 46
                                                                                                 47
                                                                                                 48
                                                                                                 49
                                                                                                 50
                                                                                                 51
                                                                                                 52
                                                                                                 53
                                                                                                 54

## Page 2

Proposal for updating text relating to TFSEH                                                             D0.2c
                                                                                           11 March 2026


                                                                                                 1
                                                                                                 2
                                                                                                 3
                                                                                                 4
                                                                                                 5
                                                                                                 6
180.9.9 Transmitter functional test (TFT)                                                           7
                                                                                                 8
The transmitter functional test uses a functional receiver (FRx) defined in 180.9.9.1 to measure a transmitter          9
functional symbol error histogram (TFSEH) defined in 180.9.9.2. A block diagram showing the functional         10
receiver is shown in Figure 180–12. The transmitter under test is connected to the functional receiver by a         11
test fiber which meets the requirements in 180.9.6.2. Full compliance with 180.9.6.2 requires the test fiber to         12
provide back reflection with polarization state resulting in the greatest RIN. Other test fibers, including         13
patch cords, may be used for additional tests.                                                            14
                                                                                                 15
The transmitter under test is configured with precoding set appropriately for the functional receiver being         16
used in the test. The appropriate precoding state may be communicated via the ILT function or by other         17
means.                                                                                           18
                                                                                                 19
The test block error histograms are measured using the method described in 174A.9.3.                           20
                                                                                                 21
                                                                                                 22
                                                                                                 23
                                                                                                 24
                                                                                                 25                                              Functional receiver (FRx)
                                                                                                 26
                                                                                                 27                                                                      Optical receiver (ORx)
                                                                                                 28
                                                    PMA receive function                        29
                                                                                                 30
                                                                           PRBS31                                                   Variable                                                                                                                                                                                                                                         function                                                                                                       block                   31                                                            PAM4                                                     Optical                           Test     PMD Tx                                  fiber                 Attenuator                         decoder           error                   32
                                           (VOA)                                          checker                                                                                                                                                                                                            receive                                           33
                                                                                       PMD                                           34             TP2                                                                                 35
                                                                                                 36
                                                                                                 37
                                                                                                 38
                                                                                             Histogram
                                                                                                              calculation                 39
                                                                                                 40
                Figure 180–12—Transmitter functional test block diagram                         41
                                                                                                 42
                                                                                                 43
                                                                                                 44
                                                                                                 45
180.9.9.1 Functional receiver (FRx) definition                                                                                                 46
                                                                                                 47
The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver (ORx)                                                                                                 48
that complies with the characteristics in Table 180–8. The VOA and test fiber approximate the compliance                                                                                                 49
channel as given in Table 180–15. The VOA level is set to the value given by Equation (180–1), in which                                                                                                 50
the first and second terms normalize differences in test fibers and optical receivers, respectively, so that                                                                                                 51
symbol error counts are repeatable across different conditions.                                                                                                 52
                                                                                                 53
  VOA_level = Test_fiber_correction + ORx_TECQ_correction – Test_margin                  (180–1)                                                                                                 54

## Page 3

Proposal for updating text relating to TFSEH                                                             D0.2c
                                                                                            11 March 2026


  where:                                                                                         1
  Test_fiber_correction       is given by Equation (180–2), and is the difference between the power budget          2
                          used to determine the transmitter under test OMAouter (min) and the best             3
                             estimate of the test fiber power budget                                          4
                                                                                                 5
  ORx_TECQ_correction     is the difference between receiver sensitivity (max) as given in Table 180–8
                                                                                                 6
                         and ORx receiver sensitivity, both at transmitter under test TECQ, and is
                                                                                                 7
                           given by Equation (180–5)
                                                                                                 8
  Test_margin                  is additional ORx_OMA, to improve SNR of the transmitter functional test. It           9
                            equals 1.5 dB, which decreases the required ORx operating BER to 2.4 × 10–5         10
                                                                                                    11
  Test_fiber_correction = TX_DUT_power_budget – Test_fiber_power_budget                  (180–2)         12
                                                                                                 13
where:                                                                                                 14
  TX_DUT_power_budget         is the transmitter under test power budget for the specific test fiber as            15
                        given in Table 180–9, except uses measured instead of max TDECQ value and is         16
                        given by Equation (180–3)                                                     17
  Test_fiber_power_budget        is the power budget of the test fiber using the best estimates of the test           18
                             fiber channel insertion loss, MPI and DGD penalties, and TDECQ of the DUT           19
                       and is given by Equation (180–4)                                                20
                                                                                                 21
  Tx_DUT_power_budget = Channel_insertion_loss + MPI + DGD_penalty_allocation +                       22
  max(DUT_TECQ,DUT_TEDCQ)                                                         (180–3)         23
                                                                                                 24
where:                                                                                           25
  Channel_insertion_loss            is “Channel insertion loss” as given in Table 180–9                          26
  MPI + DGD_penalty_allocation is “MPI DGD penalty allocation” as given in Table 180–9                    27
                                                                                                 28
  DUT_TECQ                    the TECQ measured for the transmitter under test
                                                                                                 29
  DUT_TDECQ                   the TDECQ measured for the transmitter under test                          30
                                                                                                 31
  Test_fiber_power_budget = Test_fiber_loss + Test_fiber_MPI+DGD_penalty +                              32
Test_fiber_DUT_TDECQ                                                                  (180–4)                                                                                                 33
                                                                                                 34where:
                                                                                                 35
  Test_fiber_loss                      is best estimate of the actual channel insertion loss of the test fiber                                                                                                 36
  Test_fiber_MPI+DGD_penalty  is best estimate of the actual MPI and DGD penalty of the test fiber             37
  Test_fiber_DUT_TDECQ         is best estimate of the transmitter under test actual TDECQ over the test         38
                             fiber (equals DUT_TECQ + best estimate of the transmitter under test CD               39
                          penalty over the test fiber )                                                     40
                                                                                                 41
  ORx_TECQ_correction = RxS_OMA@DUT_TECQ – ORx_RxS_OMA@DUT_TECQ           (180–5)         42
                                                                                                 43
where:                                                                                           44
  RxS_OMA@DUT_TECQ          is the receiver sensitivity OMA (max) spec at the TECQ measured for           45
                          the transmitter under test                                                       46
                                                                                                 47
  ORx_RxS_OMA@DUT_TECQ   is the actual ORx receiver sensitivity OMA at the TECQ measured for
                                                                                                 48
                          the transmitter under test
                                                                                                 49
                                                                                                 50
180.9.9.2 Test functional symbol error histogram (TFSEH)
                                                                                                 51
                                                                                                 52
The transmitter functional symbol error histogram mask for each lane is given in Table 180–18 and is
                                                                                                 53measured using the test pattern as given in Table 180–14.
                                                                                                 54

## Page 4

Proposal for updating text relating to TFSEH                                                             D0.2c
                                                                                           11 March 2026


                                                                                                 1
The limit Hmax(k) is calculated using the method in 174A.9.5 using ORx operating BER = 2.4 × 10–5 and            2
p = 1. This operating BER is ORx_RxS BER decreased by amount corresponding to Test_margin increase of          3
ORx_RxS_OMA. This improves the measurement SNR of the transmitter functional test. ORx and                  4
Test_margin are defined in 180.9.9.1.                                                                   5
                                                                                                 6
Minimum measurement time is 60 seconds.                                                              7
                                                                                                 8
A probable failure is indicated by exceeding the transmitter functional symbol error histogram mask defined          9
in Table 180–18, or by one or more counts in test symbol errors k per test block with k greater than 8.              10
                                                                                                    11
                                                                                                 12
                                                                                                 13
                                                                                                 14
                  Table 180–18—Transmitter functional symbol error mask                        15
                                                                                                 16
                                                                                                 17
                  Test symbol errors per test block, k (see 174A.9.5)           Probability Hmax(k)                                                                                                 18
                                    1                                       1.15 × 10–1                       19
                                                                                                 20
                                    2                                       7.47 × 10–3                                                                                                 21
                                    3                                       3.24 × 10–4                       22
                                                                                                 23
                                    4                                       1.05 × 10–5                                                                                                 24
                                    5                                       2.73 × 10–7                       25
                                                                                                 26
                                    6                                       5.88 × 10–9                                                                                                 27
                                    7                                      1.08 × 10–10                       28
                                                                                                 29
                                    8                                      1.75 × 10–12                                                                                                 30
                                                                                                 31
                                                                                                 32
                                                                                                 33
                                                                                                 34
                                                                                                 35
                                                                                                 36
                                                                                                 37
                                                                                                 38
                                                                                                 39
                                                                                                 40
                                                                                                 41
                                                                                                 42
                                                                                                 43
                                                                                                 44
                                                                                                 45
                                                                                                 46
                                                                                                 47
                                                                                                 48
                                                                                                 49
                                                                                                 50
                                                                                                 51
                                                                                                 52
                                                                                                 53
                                                                                                 54

## Page 5

Proposal for updating text relating to TFSEH                                                             D0.2c
                                                                                           11 March 2026


181.9.9 Transmitter functional test                                                                1
                                                                                                 2
The transmitter functional symbol error histogram is measured using the method defined in 180.9.9 with the          3
following exceptions:                                                                               4
 —  The transmitter under test is connected to the functional receiver by a test fiber which meets the          5
       requirements in 181.9.6.1. Full compliance with 181.9.6.1 requires the test fiber to provide back          6
        reflection with polarization state resulting in the greatest RIN. Other test fibers, including patch          7
       cords, may be used for additional tests.                                                           8
                                                                                                 9
where in 180.9.9.1                                                                                  10
                                                                                                    11
 —  The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver
                                                                                                 12
      (ORx)  that complies with  characteristics as given  in Table 181–6. VOA and the  test  fiber
                                                                                                 13
       approximate the compliance channel as given in Table 181–13.
                                                                                                 14
                                                                                                 15
where in Equation (180–2)
                                                                                                 16
 —  Tx_DUT_power_budget is the transmitter under test power budget for the specific test fiber as given         17
        in  Table 181–7,  except  uses  measured  instead  of max TDECQ  value  and  is  given  by         18
       Equation (180–3).                                                                            19
                                                                                                 20
where in Equation (180–3)                                                                           21
 —  Channel_insertion_loss is “Channel insertion loss” as given in Table 181–7.                             22
 —  MPI_DGD_penalty_allocation is “MPI DGD penalty allocation” as given in Table 181–7.                 23
                                                                                                 24
where in 180.9.9.2                                                                                  25
                                                                                                 26
 —  The transmitter functional symbol error histogram mask per each lane is given in Table 180–18 and
                                                                                                 27
         is measured using the test pattern as given in Table 181–12.
                                                                                                 28
 —                                                                                             29
 —                                                                                             30
 —                                                                                             31
                                                                                                 32
 —
                                                                                                 33
 —                                                                                             34
 —                                                                                             35
 —                                                                                             36
                                                                                                 37
 —
                                                                                                 38
 —                                                                                             39
 —                                                                                             40
 —                                                                                             41
                                                                                                 42
 —
                                                                                                 43
 —                                                                                             44
 —                                                                                             45
 —                                                                                             46
                                                                                                 47
 —
                                                                                                 48
 —                                                                                             49
 —                                                                                             50
                                                                                                 51
                                                                                                 52
                                                                                                 53
                                                                                                 54

## Page 6

Proposal for updating text relating to TFSEH                                                             D0.2c
                                                                                           11 March 2026


182.9.9 Transmitter functional test                                                                1
                                                                                                 2
The transmitter functional symbol error histogram is measured using the method defined in 180.9.9 with the          3
following exceptions:                                                                               4
 —  The transmitter under test is connected to the functional receiver by a test fiber which meets the          5
       requirements in 182.9.6.1. Full compliance with 182.9.6.1 requires the test fiber to provide back          6
        reflection with polarization state resulting in the greatest RIN. Other test fibers, including patch          7
       cords, may be used for additional tests.                                                           8
                                                                                                 9
where in 180.9.9.1                                                                                  10
                                                                                                    11
 —  The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver
                                                                                                 12
      (ORx)  that complies with  characteristics as given  in Table 182–8. VOA and the  test  fiber
                                                                                                 13
       approximate the compliance channel as given in Table 182–15.
                                                                                                 14
                                                                                                 15
where in Equation (180–2)
                                                                                                 16
 —  Tx_DUT_power_budget is the transmitter under test power budget for the specific fiber under test as         17
       given in Table 182–9, except uses measured instead of max TDECQ value and  is given by         18
       Equation (180–3).                                                                            19
                                                                                                 20
where in Equation (180–3)                                                                           21
 —  Channel_insertion_loss is “Channel insertion loss” as given in Table 182–9.                             22
 —  MPI_DGD_penalty_allocation is “MPI DGD penalty allocation” as given in Table 182–9.                 23
                                                                                                 24
where in 180.9.9.2                                                                                  25
                                                                                                 26
 —  The transmitter functional symbol error histogram mask per each lane is given in Table 180–18 and
                                                                                                 27
         is measured using the test pattern as given in Table 182–14.
                                                                                                 28
 —                                                                                             29
 —                                                                                             30
 —                                                                                             31
                                                                                                 32
 —
                                                                                                 33
 —                                                                                             34
 —                                                                                             35
 —                                                                                             36
                                                                                                 37
 —
                                                                                                 38
 —                                                                                             39
 —                                                                                             40
 —                                                                                             41
                                                                                                 42
 —
                                                                                                 43
 —                                                                                             44
 —                                                                                             45
 —                                                                                             46
                                                                                                 47
 —
                                                                                                 48
 —                                                                                             49
 —                                                                                             50
 —                                                                                             51
                                                                                                 52
                                                                                                 53
                                                                                                 54

## Page 7

Proposal for updating text relating to TFSEH                                                             D0.2c
                                                                                           11 March 2026


183.9.9 Transmitter functional test                                                                1
                                                                                                 2
The transmitter functional symbol error histogram is measured using the method defined in 180.9.9 with the          3
following exceptions:                                                                               4
 —  The transmitter under test is connected to the functional receiver by a test fiber which meets the          5
       requirements in 183.9.6.1. Full compliance with 183.9.6.1 requires the test fiber to provide back          6
        reflection with polarization state resulting in the greatest RIN. Other test fibers, including patch          7
       cords, may be used for additional tests.                                                           8
                                                                                                 9
where in 180.9.9.1                                                                                  10
                                                                                                    11
 —  The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver
                                                                                                 12
      (ORx)  that complies with  characteristics as given  in Table 183–7. VOA and the  test  fiber
                                                                                                 13
       approximate the compliance channel as given in Table 183–15.
                                                                                                 14
                                                                                                 15
where in Equation (180–2)
                                                                                                 16
 —  Tx_DUT_power_budget is the transmitter under test power budget for the specific fiber under test as         17
       given in Table 183–8, except uses measured instead of max TDECQ value and  is given by         18
       Equation (180–3).                                                                            19
                                                                                                 20
where in Equation (180–3)                                                                           21
 —  Channel_insertion_loss is “Channel insertion loss” as given in Table 183–8.                             22
 —  MPI_DGD_penalty_allocation is “MPI DGD penalty allocation” as given in Table 183–8.                 23
                                                                                                 24
where in 180.9.9.2                                                                                  25
                                                                                                 26
 —  The transmitter functional symbol error histogram mask per each lane is given in Table 180–18 and
                                                                                                 27
         is measured using the test pattern as given in Table 183–14.
                                                                                                 28
 —                                                                                             29
 —                                                                                             30
 —                                                                                             31
                                                                                                 32
 —
                                                                                                 33
 —                                                                                             34
 —                                                                                             35
 —                                                                                             36
                                                                                                 37
 —
                                                                                                 38
 —                                                                                             39
 —                                                                                             40
 —                                                                                             41
                                                                                                 42
 —
                                                                                                 43
 —                                                                                             44
 —                                                                                             45
 —                                                                                             46
                                                                                                 47
 —
                                                                                                 48
 —                                                                                             49
 —                                                                                             50
                                                                                                 51
                                                                                                 52
                                                                                                 53
                                                                                                 54

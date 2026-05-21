# Update

## Page 1

802.3dj D2.2
        Comment Resolution
              Optical Track


            Tom Issenhuth (Huawei), Optical Track Lead Editor
                Matt Brown (Alphawave Semi), 802.3dj Chief Editor
                                   <others>





November 2025                                                   IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the various optical-track comments.





November 2025                                                   IEEE P802.3dj Task Force                                                                2

## Page 3

Tx FRx

            Numerous Comments





November 2025                                                   IEEE P802.3dj Task Force                                                                3

## Page 4

<Tx FRx, D2.2 180.9.9.1>





November 2025                                                   IEEE P802.3dj Task Force                                                                4

## Page 5

<Tx FRx, D2.2 180.9.9.1>





November 2025                                                   IEEE P802.3dj Task Force                                                                5

## Page 6

<Tx FRx, Proposed D2.3 180.9.9>


180.9.9 Transmitter functional symbol error histogram

In 180.9.9 change the last sentence from
“The transmitter functional symbol error histogram is measured using the test pattern defined in Table 180–14.”
To
“The transmitter functional symbol error histogram is measured using the test pattern as given in Table
180–14.”





 November 2025                                                   IEEE P802.3dj Task Force                                                                6

## Page 7

<Tx FRx, Proposed D2.3 180.9.9.1>

181.9.9.1 Functional receiver (FRx) definition

The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver
(ORx) that complies with characteristics as given in Table 180–8. VOA level is given by Equation
(180–27). The transmitter under test is connected to the FRx by a test fiber, which meets the transmitter
compliance channel specifications as given in Table 180-15

VOA_level = Tx_DUT_power_budget – Test_fiber_power_budget – ORx_TECQ_allocation –
Test_margin (180–27)

where:
—Tx_DUT_power_budget is the transmitter under test power budget as given in Table 180-9, except
using measured instead of maximum TDECQ, and is given by Equation (180–28)
—Test_fiber_power_budget is the sum of estimates of the test fiber channel insertion loss, MPI, DGD
and transmitter under test chromatic dispersion (CD) penalties, and is given by Equation (180–29)
—ORx_TECQ_allocation is the difference between ORx_RxS@DUT_TECQ and RxS_OMA@TECQ=0
and is given by Equation (180–30)
—Test_margin is additional ORx_OMA which reduces operating BER and equals 1.5dB

    November 2025                                                   IEEE P802.3dj Task Force                                                                7

## Page 8

<Tx FRx, Proposed D2.3 180.9.9.1>


Tx_DUT_power_budget = Channel_insertion_loss + MPI_DGD_penalty_allocation +
max(DUT_TDECQ, DUT_TECQ) (180–28)

where:
—Channel_insertion_loss is “Channel insertion loss” as given in Table 180–9
—MPI_DGD_penalty_allocation is “MPI DGD penalty allocation” as given in Table 180–9
—DUT_TDECQ is the TDECQ measured for the transmitter under test
—DUT_TECQ is the TECQ measured for the transmitter under test





    November 2025                                                   IEEE P802.3dj Task Force                                                                8

## Page 9

<Tx FRx, Proposed D2.3 180.9.9.1>

Test_fiber_power_budget = Test_fiber_loss + Test_fiber_MPI+DGD_penalty + Test_fiber_DUT_CD
(180–29)

where:
— Test_fiber_loss is an estimate of the actual channel insertion loss of the test fiber
— Test_fiber_MPI+DGD_penalty is an estimate of the actual MPI and DGD penalty of the test fiber
— Test_fiber_DUT_CD is an estimate of the transmitter under test actual CD penalty over the test fiber

ORx_TECQ_allocation = ORx_RS@DUT_TECQ – RxS_OMA@TECQ=0 (180–30)

where:
— ORx_RS@DUT_TECQ is the ORx receiver sensitivity at the TECQ measured for the transmitter
under test
—RxS_OMA@TECQ=0 is the receiver sensitivity OMA for TECQ >= 0.9 dB, as given in Table 180–8,
extrapolated down to TECQ = 0 dB (-4.3 dBm)





    November 2025                                                   IEEE P802.3dj Task Force                                                                9

## Page 10

<Tx FRx, D2.2 181.9.9>





November 2025                                                   IEEE P802.3dj Task Force                                                               10

## Page 11

<Tx FRx, Proposed D2.3 181.9.9>

  181.9.9 Transmitter functional symbol error histogram

  The transmitter functional symbol error histogram mask for each lane is given in Table 180–18. The
  transmitter functional symbol error histogram is measured using the method defined in 180.9.9 with
  the following exceptions:

 — The transmitter functional symbol error histogram is measured using the test pattern as given in
  Table 181–12.
 — The Functional Receiver (FRx) is a variable optical attenuator (VOA) followed by an Optical
  Receiver (ORx) that complies with characteristics as given in Table 181–6. The VOA level is given
  by Equation (180–27). The transmitter under test is connected to the FRx by a test fiber which
  meets the transmitter compliance channel specifications as given in Table 181–13





November 2025                                                   IEEE P802.3dj Task Force                                                                    11

## Page 12

<Tx FRx, Proposed D2.3 181.9.9>


where in Equation (180–27)
— Tx_DUT_power_budget is the transmitter under test power budget as in Table 181-7, except using
measured instead of maximum TDECQ, and is given by Equation (180–28)

where in Equation (180–28)
— Channel_insertion_loss is “Channel insertion loss” as given in Table 181–7
— MPI_DGD_penalty_allocation is “MPI DGD penalty allocation” as given in Table 181–7

where in Equation (180–30)
— RxS_OMA@TECQ=0 is the receiver sensitivity OMA for TECQ >= 0.9 dB, as given in Table 181–6,
extrapolated down to TECQ = 0 dB (-4.1 dBm).





   November 2025                                                   IEEE P802.3dj Task Force                                                               12

## Page 13

<Tx FRx, D2.2 182.9.9>





November 2025                                                   IEEE P802.3dj Task Force                                                               13

## Page 14

<Tx FRx, Proposed D2.3 182.9.9>


182.9.9 Transmitter functional symbol error histogram

The transmitter functional symbol error histogram mask for each lane is given in Table 180–18. The transmitter
functional symbol error histogram is measured using the method defined in 180.9.9 with the following
exceptions:

— The transmitter functional symbol error histogram is measured using the test pattern defined in Table
182–14.
— The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver (ORx)
that complies with characteristics in Table 182–8. The VOA level is given by Equation (180–27). The VOA level
is given by Equation (180–27). The transmitter under test is connected to the FRx by a test fiber which meets
the transmitter compliance channel specifications in Table 182–15





 November 2025                                                   IEEE P802.3dj Task Force                                                               14

## Page 15

<Tx FRx, Proposed D2.3 182.9.9>


where in Equation (180–27)
Tx_DUT_power_budget is the transmitter under test power budget as in Table 182-9, except using measured
instead of maximum TDECQ, and is given by Equation (180–28)

where in Equation (180–28)
— Channel_insertion_loss is “Channel insertion loss” given in Table 182–9
— MPI_DGD_penalty_allocation is “MPI DGD penalty allocation” as given in Table 182–9

where in Equation (180–30)
— RxS_OMA@TECQ=0 is the receiver sensitivity OMA for TECQ >= 0.9 dB, as given in Table 182–8,
extrapolated down to TECQ = 0 dB (-5.3 dBm).





 November 2025                                                   IEEE P802.3dj Task Force                                                               15

## Page 16

Tx FRx, D2.2 183.9.9>





November 2025                                                   IEEE P802.3dj Task Force                                                               16

## Page 17

<Tx FRx, Proposed D2.3 183.9.9>

183.9.9 Transmitter functional symbol error histogram

The transmitter functional symbol error histogram mask for each lane is given in Table 180–18. The
transmitter functional symbol error histogram is measured using the method defined in 180.9.9 with the
following exceptions:

— The transmitter functional symbol error histogram is measured using the test pattern as given in
Table 183–14.
— The functional receiver (FRx) is a variable optical attenuator (VOA) followed by an optical receiver
(ORx) that complies with characteristics as given in Table 183–7. The VOA level is given by Equation (180–27).
The transmitter under test is connected to the FRx by a test fiber which meets the transmitter compliance
channel specifications as given in Table 183–15





  November 2025                                                   IEEE P802.3dj Task Force                                                               17

## Page 18

<Tx FRx, Proposed D2.3 183.9.9>

where in Equation (180–27)
— Tx_DUT_power_budget is the transmitter under test power budget as given in Table 183-8, except using
measured instead of maximum TDECQ, and is given by Equation (180–28)

where in Equation (180–28)
— Channel_insertion_loss is “Channel insertion loss” as given in Table 183–8
— MPI_DGD_penalty_allocation is “MPI DGD penalty allocation” as given in Table 183–8

where in Equation (180–30)
— RxS_OMA@TECQ=0 is the receiver sensitivity OMA for TECQ >= 0.9 dB for 800GBASE-FR4 and TECQ >=
1.4 dB for 800GBASE-LR4, as given in Table 183–7, extrapolated down to TECQ = 0 dB (-4.6 dBm for
800GBASE-FR4, -6.9 dBm for 800GBASE-LR4).





  November 2025                                                   IEEE P802.3dj Task Force                                                               18

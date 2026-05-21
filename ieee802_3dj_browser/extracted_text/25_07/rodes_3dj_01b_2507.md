# Experimental Post-FEC Results to Validate Functional test Margin Parameters

## Page 1

Experimental Post-FEC Results to Validate
Functional test Margin Parameters


Roberto Rodes, Coherent





                                                      P802.3dj Task Force July 2025 Plenary,
                                                             rodes_3dj_01_2507

## Page 2

Outline

• Functional Receiver (FRx) OMA Calculation – Step-by-Step
• Post-FEC Analysis for Determining Functional Test Margin

## Page 3

Functional Receiver (FRx) OMA Calculation – Step-by-Step





                                                 TDECQ                  Example Parameters                                    TECQ
                                          ▪TECQ = 1.5 dB
                                          ▪TDECQ = 2.5 dB
                                                          ▪Dispersion Penalty = 1.0 dB
                                            ▪FRx Sensitivity Margin = 1.5 dB
                                           ▪OMAmin Spec Margin = 0 dB





                                           FRx RxS @ 1.5 dB TECQ

## Page 4

Step 1: Calibrate for Dispersion Penalty


FRx_OMA = Tx DUT OMA – Dispersion Penalty




                                                  TDECQ                       Apply dispersion penalty to the Tx DUT B2B                                     TECQ
                                   dispersion                                     measurement.
                                   penalty
                                                                         This calibration ensures the Tx test setup
                                                               accounts for optical dispersion.





                                            FRx RxS @ 1.5 dB TECQ

## Page 5

Step 2: Calibrate FRx to Minimum Spec


FRx_OMA = Tx DUT OMA – Dispersion Penalty – FRx Correction




                                                                     Adjust FRx sensitivity (based on block error
                                                  TDECQ                                     TECQ                                                                                     ratio) upward by its margin to align with the
                                   dispersion
                                   penalty                                      spec limit.

                                                                        This is equivalent to attenuating the signal
                                                                    before it reaches the receiver.

                                                Now both the transmitter and receiver are
                                                                         calibrated for dispersion and worst-case
                               FRx                                                                                sensitivity performance.
                                     correction

## Page 6

Step 3: Include Maximum Link Budget Losses


FRx_OMA = Tx DUT OMA – Dispersion Penalty – FRx Correction – Max Channel Loss – Max MPI/DGD Allocation




                                                        Add the maximum allowed optical channel
                                                  TDECQ                                     TECQ                                                                              loss, and worst-case contributions from
                                   dispersion
                                   penalty                                      MPI and DGD



                  Max channel loss +
                 max MPI&DGD allocation

## Page 7

Step 4: Evaluate Near Typical Operating Point


FRx_OMA = Tx DUT OMA – Dispersion Penalty – FRx Correction – Max Channel Loss – Max MPI/DGD Allocation + Fn_test_margin




                                                                     Increase receive input power into FRx to
                                                  TDECQ                                     TECQ                                                                              test closer to the typical operating point
                                   dispersion
                                   penalty                                             instead of at the SNR limit

                                                                     Evaluate performance against the block
                                                                              error mask corresponding to random error
               Increase                      by                          Fn_test_margin                                   and                                 BER of 2.4e-5 (Functional Mask)             measure                          at Functional                              Mask

## Page 8

PostFEC results - Example 1                                                                                                                  *Testing individual lane of an 800G module using
                                                                                             a Viavi ONT in 4x200G mode, configured in optical
                                                                                                  loopback with variable optical attenuation





With attenuation set to the Rx sensitivity limit, the 1.5 dB functional_test_margin crosses the Functional Mask
around 1e-18 probability.

## Page 9

PostFEC results - Example 2





With attenuation set to the Rx sensitivity limit, the 1.5 dB functional_test_margin crosses the
Functional Mask around 1e-18 probability.

## Page 10

PostFEC results - Example 3





Although this transmitter had some Tx OMA margin, it still crosses the functional mask before reaching a
probability of 1e-18, even with a 1.5 dB functional_test_margin applied.

## Page 11

Summary


▪Recommendation: Use 1.5 dB as the Functional Test Margin

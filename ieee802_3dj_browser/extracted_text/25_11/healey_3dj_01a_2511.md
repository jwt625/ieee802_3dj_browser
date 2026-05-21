# Rpeak Specifications

## Page 1

Rpeak specifications
     (comments #143, #200, #232, #360)


      Adam Healey, Broadcom Inc.
       Adee Ran, Cisco Systems Inc.
       Howard Heck, TE Connectivity
IEEE P802.3dj Task Force, November 2025 (r3)

## Page 2

Introduction

• Multiple comments have observed that the current 𝑅𝑝𝑒𝑎𝑘limits in the draft need to
  be updated
•  It is proposed that the 𝑅𝑝𝑒𝑎𝑘limits be based on the values produced by the models
  used for the calculation of Channel Operating Margin (COM)
• This would ensure that implementations are consistent with the calculations used
  to evaluate cable assemblies and the chip-to-module COM reference model





IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                            2

## Page 3

Host transmitter signal measurements

                                                                             • TP2 test fixture (HCB) is included in host transmitter signal
                                                   measurements
                                                                             • Assume TP2 test fixture loss is corrected to the reference
                                                               loss




                                                         Center of the edge
                                                           connector pad




                                                                    TP2 test fixture     AC-
                      Host under test                                                                   Test equipment
                                                                         (HCB)        coupling




                                                                       TP2 or TP1a (reference plane
                                                                         of the coaxial connector)





IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                            3

## Page 4

Cable assembly evaluation

                                                                                 • Cable assembly test fixture(s) are included in cable assembly
                                                      measurements
                                                                                 • Assume cable assembly test fixture loss is corrected to the
                                                               reference loss




                                                                Mating point of
                TP0d                                            the MDI connector




   Transmitter         Device        Partial host      Cable assembly
                                                                                                Cable assembly under test
     device           package          channel      test fixture (MCB)




                                         TP1 (reference plane of
                                         the coaxial connector)


• Cable assembly COM is computed using equation-based models of a host transmitter device, device package, and a partial
  host channel
• The cable assembly test fixture becomes part of the host model
• Note that the transmitter device model includes the device termination model and the input rise time filter




      IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                            4

## Page 5

Model of the host used for cable assembly evaluation


• Requirements for the host transmitter signal should be consistent with the conditions under which cable assemblies are
  evaluated and the chip-to-module reference model
• Assuming test fixture losses is corrected to the reference losses, transmitter signal requirements can be derived from a
  model based on the COM equation-based host components and the reference mated test fixture (MTF) insertion loss



                                                                                                   Test equipment emulation                                                       Mating point of    Center of the edge
                                                                       =
                TP0d                                 the MDI connector    connector pad




   Transmitter                       Partial host     Cable assembly    TP2 test fixture     2x50 Ohm      Fourth-order Bessel-
                       Package
      device                            channel      test fixture (MCB)        (HCB)         termination   Thomson filter (60 GHz)




                                         TP1 (reference plane of                TP2 (reference plane of
                                         the coaxial connector)                 the coaxial connector)



                                                            Mated test fixture (MTF)
                                                            reference insertion loss



                                                                                              HCB reference insertion loss



                                                     MCB reference insertion loss


      IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                            5

## Page 6

Module transmitter signal requirements


                                                                                 • MCB is identical to the cable assembly test fixture with
                                                                the same reference insertion loss
                                                                                  • Assume MCB loss is corrected to the reference loss
                                                                                  • Note that AC-coupling is within the module under test



                                                           Mating point of
                                                          the MDI connector




              Test equipment                        MCB                     Module under test





                                    TP4 (reference plane of
                                    the coaxial connector)





IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                            6

## Page 7

TP4d
   Module channel loss

                                                                                                                                                                  Module
                                                                                                                                                                 package
• COM reference model is used to calibrate the test
  channel for interference/jitter tolerance tests
• Assumes the module channel consists of HCB and                                                             3.8 dB      2.1 dB                                                                                                                                                            5.9 dB
  a device package model
• This is inconsistent with the reference insertion loss
  budget illustrated in Figure 176D-6
• Assume module channel loss is consistent with the
  model used for test channel calibration





        IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                            7

## Page 8

Model of module transmitter used in COM reference model


• Requirements for the module transmitter signal should be consistent with the COM reference model
• Assuming the MCB loss is corrected to the reference loss, module transmitter signal requirements can be derived from a
  model based on the COM transmitter device model and the reference mated test fixture (MTF) insertion loss




                    Test equipment emulation                    Mating point of
                                                               the MDI connector




               Fourth-order Bessel-      2x50 Ohm                                               Device         Transmitter
                                                             MCB                HCB
             Thomson filter (60 GHz)   termination                                             package           device





                                         TP4 (reference plane of                                          TP4d
                                          the coaxial connector)



                                                            Mated test fixture (MTF)
                                                            reference insertion loss


•  Again, note that the transmitter device model includes the device termination model and the input rise time filter




      IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                            8

## Page 9

Simplification of test fixture reference insertion loss

  𝐼𝐿𝑟𝑒𝑓𝑓= 𝑏0 + 𝑏0.5 𝑓+ 𝑏1𝑓+ 𝑏1.5𝑓1.5 + 𝑏2𝑓2

•  Draft 2.2 specifies reference insertion loss using an equation
   with the form shown above
• These equations include a 𝑓1.5 term and negative polynomial
   coefficients
• The 𝑓1.5 term can be removed and coefficients constrained to
   positive values
• The resulting equations are practically identical to the originals
  and are more amenable to a physical interpretation
•   It is straightforward to determine a causal phase from the re-fit
  equations for use in time-domain modeling



 Coefficient     Draft 2.2                      Re-fit

                 HCB             MCB             HCB             MCB

 b0              -0.015          -0.0269         0               1.097E-01
 b0.5              0.28            0.5829         3.073E-01       3.729E-01
 b1               0.03495        -0.0841         1.172E-02       1.031E-02
 b1.5             -0.00495         0.016
 b2               0.00065         0              3.321E-04       9.123E-04


  IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                            9

## Page 10

Summary of results
      TP0d-to-TPx insertion loss                                      Pulse response                                             Step response





             Differential reference
             impedance is 92.5 Ohms




 Case          Package               Partial host          Mated test fixture    TP0-to-TPx IL, dB [2]   𝒑𝒎𝒂𝒙, V    𝒗𝒇, V       𝑹𝒑𝒆𝒂𝒌

               Class   Length, mm   Length, mm [1]        IL, dB                Calculated   Target

 HL            A       8            22                    9.75                  12.78        12.75      0.162       0.388       0.418

 HN            B       15           83                    9.75                  17.75        17.75      0.122       0.384       0.318

 HH            B       45           74                    9.75                  22.79        22.75      0.098       0.378       0.259

 C2M host      B       45           260                   9.75                  32.03        32         0.061       0.372       0.164

 C2M module    A       10           n/a                   9.75                  11.82        n/a        0.171       0.388       0.441


[1] Partial host channel trace lengths needed to be increased relative to the values in draft 2.2 to reach target insertion loss values.
[2] TPx represents either TP2 for Clause 179 hosts (HL, HN, HH), TP1a for Annex 176D hosts (C2M host), or TP4 for Annex 176D modules (C2M module).

IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                           10

## Page 11

Comment #232


• Comment #232 suggests a reallocation of the loss budget to
  account for reductions to connector (and via) loss
•  It proposes to reduce the cable assembly test fixture (MCB)
  and Clause 179 host loss allocations by 1 dB
• A new cable assembly test fixture reference insertion loss is
  defined by scaling the original equation
• The mated test fixture reference insertion loss is still the sum
  of the individual test fixture reference insertion losses




  Coefficient     Draft 2.2 re-fit               MCB loss reduced by 1 dB

                  HCB             MCB             HCB             MCB

  b0              0               1.097e-01       0               9.12e-02
   b0.5             3.073e-01       3.729e-01       3.073e-01       3.102e-01
  b1              1.172e-02       1.031e-02       1.172e-02       8.578e-03
  b2              3.321e-04       9.123e-04       3.321e-04       7.59e-04





      IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                           11

## Page 12

Results with loss budgets modified per comment #232
      TP0d-to-TPx insertion loss                                      Pulse response                                             Step response





             Differential reference
             impedance is 92.5 Ohms




 Case          Package               Partial host          Mated test fixture    TP0-to-TPx IL, dB [2]   𝒑𝒎𝒂𝒙, V    𝒗𝒇, V       𝑹𝒑𝒆𝒂𝒌

               Class   Length, mm   Length, mm [1]        IL, dB                Calculated   Target

 HL            A       8            22                    8.75                  11.78        11.75      0.171       0.389       0.44

 HN            B       15           83                    8.75                  16.75        16.75      0.128       0.385       0.332

 HH            B       45           74                    8.75                  21.8         21.75      0.102       0.379       0.269

 C2M host      B       45           280                   8.75                  32.02        32         0.06        0.372       0.161

 C2M module    A       10           n/a                   8.75                  10.82        n/a        0.179       0.389       0.46


[1] Partial host channel trace lengths needed to be increased relative to the values in draft 2.2 to reach target insertion loss values.
[2] TPx represents either TP2 for Clause 179 hosts (HL, HN, HH), TP1a for Annex 176D hosts (C2M host), or TP4 for Annex 176D modules (C2M module).

IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                           12

## Page 13

Summary and recommendations

• 𝑅𝑝𝑒𝑎𝑘 values produced by the models used to compute cable assembly COM, and used
  in the chip-to-module COM reference model, were computed
• These values should be used as the basis for 𝑅𝑝𝑒𝑎𝑘 limits for hosts and modules
•  If these limits are found to be difficult to meet in practice, then it may be necessary to
  revisit the host (or module) model used for COM
•  It was shown that the partial host channel trace lengths should be adjusted for the host
  channel model to agree with the budgeted loss values
•  It was shown that the steady-state voltage limits are not being met by the models
• The lower end of the 𝑣𝑓 limit should be adjusted accordingly
• Values were computed with and without the loss adjustments suggested in comment #232
•  It was shown that the reference insertion loss polynomials could be simplified with no
  meaningful change to the loss values
• These simplifications should be considered for the next draft
• There appears to be a discrepancy between the module reference insertion loss and the
  interference/jitter tolerance test channel calibration procedure

IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                           13

## Page 14

Summary of proposed changes





Case          Draft 2.2                                     No change to loss budgets                     Comment #232 accepted

              Partial host 𝒛𝒑, mm     𝒗𝒇, V      𝑹𝒑𝒆𝒂𝒌      Partial host 𝒛𝒑, mm     𝒗𝒇, V      𝑹𝒑𝒆𝒂𝒌      Partial host 𝒛𝒑, mm     𝒗𝒇, V      𝑹𝒑𝒆𝒂𝒌

HL            9                       0.4        0.456      22                      0.388      0.418      22                      0.389      0.44

HN            70                      0.4        0.345      83                      0.384      0.318      83                      0.385      0.332

HH            60                      0.4        0.234      74                      0.378      0.259      74                      0.379      0.269

C2M host      250                     0.4        0.123      260                     0.372      0.164      280                     0.372      0.161

C2M module    n/a                     0.4        0.456      n/a                     0.388      0.441      n/a                     0.389      0.46





       IEEE P802.3dj Task Force, November 2025 (r3)                                                                                                           14

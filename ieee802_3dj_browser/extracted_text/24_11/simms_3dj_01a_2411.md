# Reduction in Vf (max) and Associated Parameters

## Page 1

Reduction in Vf (max) and Associated Parameters
(Comments 345-360)

Bill Simms
NVIDIA





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                 1

## Page 2

Supporters




• Vishnu Balan, NVIDIA
• Matt Brown, Alphawave Semi
• Dave Cassan, Alphawave Semi
• John Calvin, Keysight
• Piers Dawe, NVIDIA
• Mike Dudek, Marvell
• Ali Ghiasi, Ghiasi Quantum
• Tom Palkert, Samtec
• Hossein Shakiba, Huawei
• Priyank Shukla, Synopsys
• Pavel Zivny, Independent





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                         2

## Page 3

Reduction in Vf Max and Associated Parameters
                                            Purpose


• Propose reduction of Vf(max) from 600mV to 500mV:
    • Associated Differential peak-to-peak values 1.2V to 1.0V
    • Associated COM parameters Av, Ane, Afe to appropriate scaled values for impedance
   mismatch

• Why now
    • Reduction in XTALK improves link performance in COM
    • Potential system power and radiated noise savings
    • Silicon process nodes are becoming less tolerant of high voltages
    • Removal of attenuators and limiters reduces noise in the receive chain





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                         3

## Page 4

Proposed Changes to Draft

• In Sections:
    • 178. Physical Medium Dependent (PMD) sublayer and medium, type 200GBASE-KR1, 400GBASE-KR2, 800GBASE-
     KR4, and 1.6TBASE-KR8
    • 179. Physical Medium Dependent (PMD) sublayer and medium, type 200GBASE-CR1, 400GBASE-CR2, 800GBASE-
     CR4, 1.6TBASE-CR8
    • Annex 176C: Chip-to-chip Attachment Unit Interfaces 200GAUI-1 C2C, 400GAUI-2 C2C, 800GAUI-4 C2C, and
     1.6TAUI-8 C2C
    • Annex 176D: Chip-to-module Attachment Unit Interfaces 200GAUI-1 C2M, 400GAUI-2 C2M, 800GAUI-4 C2M, and
     1.6TAUI-8 C2M
• Comments # 356
    • Reduce Transmitter steady-state voltage Vf (max) to 0.5V (down from 0.6V)
• Comments #354, 348
    • Reduce Transmitter steady-state voltage Vf range 0.4V to 0.5V (down from 0.4 to 0.6V)
• Comments #352, 359, 346, 351
    • Reduce Ane from 0.578V to 0.482V (0.481) to be consistent with Vf (max) of 0.5V
• Comments #353, 355, 345, 347,
    • Reduce Differential pk-pk voltage (max) to 1.0V to be consistent with Vf (max) of 0.5V
• Comments #357, 358, 360, 349, 350,
    • Reduce Amplitude tolerance to 1.0V (down from 1.2V)


                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                         4

## Page 5

Impact of changes

• Improvements to receiver designs
   • Lowers the dynamic range of the signal seen at the front end
   • Reduces need for an additional limiter or attenuator for low-voltage silicon designs
   • Improves linearity of the system by not stressing the extremes of process voltage
   • May reduce need for RX to request amplitude reduction from remote TX
   • Reduces ESD complexity for low-power designs
   • Improves ENOB and reduces noise translated into RxFFE and DFE/MLSE
• Improvements to transmitter designs
   • Improves TX linearity and lowers probability of clipping
   • Improved P-N wave-shape matching lowers common-mode conversion and radiated
    emissions
   • Reduced amplitude for all transmitters reduces XTALK for the system





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                         5

## Page 6

Industry Trend

• Aligns Ethernet with other SERDES standards like PCI Express
    • 5.0 spec all data rates 1200mV Differential peak to peak voltage (max) (2019)
    • 6.01 spec all data rates 1000mV Differential peak to peak voltage (max) (2022)
    • 36dB pad to pad loss in 5.0 and 32dB for 6.0
• Industry recognized that 50% margin on the nominal voltage was problematic
    • Process nodes no longer support higher voltages
    • Reducing the range from 50% to 25% better bounds the solution space and implementations
    • Calibration circuits from decades ago are greatly improved to allow better control and matching





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                         6

## Page 7

Challenges of 0.6V Vf max support in current silicon



• Silicon process technologies have reduced voltage supplies over the last several node
 generations
    • Future technology nodes are unlikely to reverse this trend
• Many current RX designs cannot tolerate high TX Differential peak to peak voltage (max) and
 require use of swing control to request reduction
    • Overdriving the receiver front end can lead to linearity problems which impact accurate PAM4 recovery
    • Failure to respond to swing reduction request can lead to electrical overstress
• In short channel applications, RX will typically reduce Differential peak to peak voltage (max) to
 save power and reduce crosstalk





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                         7

## Page 8

COM Simulations for CR



                                                                    • Example Case showing improvement of reducing the
                                                          xtalk terms
                                                                    • Simulations of marginal passing and marginal failing CR
                                                   channels (Case 1 vs Case 2)
                                                                    • Channels run with A_ne .6V and then 0.5V mV
                                                                    • Improvements noted in COM by reducing A_ne relative to
                                                    other parameters
                                                                    • Further investigation may show additional improvements
                                                     of other COM parameters


                                                                    • This example:
                                                                                • uses akinwale_3dj_01_2311, 22dB channel vendor X
                                                                                • COM4.6



0.3dB and 0.17 dB COM improvements




                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                           8

## Page 9

Summary



• Reducing Vf max from 0.6V to 0.5V
    • Reduces complexity of receiver design
    • Enables lower power supply SERDES
    • Enables current and future silicon process nodes
    • Increases compatibility with other SERDES Specifications
    • Reduces system power and noise





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                         9

## Page 10

Thank You





                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                            10

## Page 11

Backup
                                    Comments

        Sub-
         clause   Line #Comment                                              Proposed Change
                          Table 178-6 has the Differential pk-pk voltage (max) Transmit enabled Reduce Differential pk-pk
                       as 1.2V. This should be reduced to 1.0V to be consistent with Vf of    voltage (max) to 1.0V when
345      178.9.2  18    0.500                                                               Transmitter enabled
                          Table 178-13 has Ane set to 0.578V which is consistent with 0.6Vf but
346      178.10.1 12    should be reduced to 0.482 to match Vf of 0.5V                  Reduce Ane to 0.482
                          Table 179-7 has the Differential pk-pk voltage (max) Transmit enabled Reduce Differential pk-pk
                       as 1.2V. This should be reduced to 1.0V to be consistent with Vf of    voltage (max) to 1.0V when
347      179.9.4  40    0.500                                                               Transmitter enabled
                          Table 179-7 has Transmitter steady-state voltage, Vf (range) 0.4 to 0.6 change Transmitter steady-
                             V. This range should be reduced to 0.4 to 0.5 to be consistent with Vf state voltage, Vf (range) to
347      179.9.4  51     of 0.500                                                            0.4 to 0.5V
                          Table 179-10 has the Amplitude tolerance set to 1.2V. This should be Change Amplitude tolerance
349      179.9.5  40    reduced to 1.0V to be consistent with Vf reduced to 0.5V               to 1.0V
                         Amplitude tolerance set to 1.2V. This should be reduced to 1.0V to be Change Amplitude tolerance
350      179.9.5.2 4     consistent with Vf reduced to 0.5V                                       to 1.0V
          179.11.7.       Table 179-17 has Ane set to 0.578V which is consistent with 0.6Vf but
351     1       34    should be reduced to 0.482 to match Vf of 0.5V                  Reduce Ane to 0.482
                          Table 176C-7 has Ane set to 0.578V which is consistent with 0.6Vf but
352      176C.5.1 9     should be reduced to 0.482 to match Vf of 0.5V                  Reduce Ane to 0.482



                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                         11

## Page 12

Backup
                                      comments

        Sub-
         clause   Line #Comment                                              Proposed Change
                          Table 176D-1 has the Differential pk-pk voltage (max) Output enabled Reduce Differential pk-pk
                       as 1.2V. This should be reduced to 1.0V to be consistent with Vf of    voltage (max) to 1.0V when
353      176D.5.3 24    0.500                                                               Transmitter enabled
                          Table 176D-1 has Transmitter steady-state voltage, Vf (range) 0.4 to  change Transmitter steady-
                          0.6 V. This range should be reduced to 0.4 to 0.5 to be consistent with state voltage, Vf (range) to
354      176D.5.3 34    Vf of 0.500                                                         0.4 to 0.5V
                          Table 176D-2 has the Differential pk-pk voltage (max) Output enabled Reduce Differential pk-pk
                       as 1.2V. This should be reduced to 1.0V to be consistent with Vf of    voltage (max) to 1.0V when
355      176D.5.4 19    0.500                                                               Transmitter enabled
                                                                               change Transmitter steady-
                          Table 176D-2 has Transmitter steady-state voltage, Vf (max) 0.6 V.   state voltage, Vf (range) to
356      176D.5.4 31    This should be reduced to 0.5 to be consistent with Vf of 0.500        0.4 to 0.5V
                          Table 176D-3 has the Amplitude tolerance set to 1.2V. This should be Change Amplitude tolerance
357      176D.5.5 27    reduced to 1.0V to be consistent with Vf reduced to 0.5V               to 1.0V
                          Table 176D-4 has the Amplitude tolerance set to 1.2V. This should be Change Amplitude tolerance
358      176D.5.6 17    reduced to 1.0V to be consistent with Vf reduced to 0.5V               to 1.0V
                          Table 176D=6 has Ane set to 0.578V which is consistent with 0.6Vf
359      176D.6.2 9     but should be reduced to 0.482 to match Vf of 0.5V               Reduce Ane to 0.482
                         Amplitude tolerance set to 1.2V. This should be reduced to 1.0V to be Change Amplitude tolerance
360      176D.7.1136    consistent with Vf reduced to 0.5V                                       to 1.0V


                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                          12

## Page 13

• 178. Physical Medium Dependent (PMD) sublayer and medium, type 200GBASE-KR1, 400GBASE-KR2, 800GBASE-
 KR4, and 1.6TBASE-KR8
• 179. Physical Medium Dependent (PMD) sublayer and medium, type 200GBASE-CR1, 400GBASE-CR2, 800GBASE-
 CR4, 1.6TBASE-CR8
• Annex 176C: Chip-to-chip Attachment Unit Interfaces 200GAUI-1 C2C, 400GAUI-2 C2C, 800GAUI-4 C2C, and 1.6TAUI-
 8 C2C
• Annex 176D: Chip-to-module Attachment Unit Interfaces 200GAUI-1 C2M, 400GAUI-2 C2M, 800GAUI-4 C2M, and
  1.6TAUI-8 C2M





                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                        13

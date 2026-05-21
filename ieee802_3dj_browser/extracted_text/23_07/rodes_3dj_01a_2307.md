# Towards an 800G-LR4 IMDD Specification Consensus - July 2023 update

## Page 1

Towards an 800G-LR4 IMDD Specification Consensus
                       - July 2023 update





       Roberto Rodes, Coherent

      Maxim Kuschnerov, Huawei

       Frank Chang, Source Photonics

       Rangchen (Ryan) Yu, SiFotonics

      Mark Kimber, Semtech

        Vipul Bhatt, Coherent

       Xiang Liu, Huawei

       Kazuhiko Naoe, Lumentum

       John Johnson, Broadcom


                                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                      1
                                                                    Ethernet Task Force

## Page 2

Introduction


This presentation is a status update on the 800GBASE-LR4 proposed specs in rodes_3dj_01_2305


This presentation reviews the specs that have consensus among the authors, and outlines the specs
  with work that is underway


We propose this specification as a baseline for 800GBASE-LR4 with further refinements based on
  contributions from the Task Force





                                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                      2
                                                                     Ethernet Task Force

## Page 3

Status Report
List of specs we have consensus on:
Wavelength grid based on LWDM4
Operating Distance 10km
Use of Type 2 FEC based on patra_3dj_01b_2303
Optical link budget= 6.3dB
Tx and Rx specs achievable without APDs or SOAs:
   Tx OMAmin @ maxTDECQ= 4.4dBm
   SRS = -3dBm
TDECQ max= 3.9dB
Stronger receiver equalizer than 100G/Lane LR. rodes_3dj_01_2305
Additional penalty allocations:
   DGD=0.7 dB kuschnerov_3df_01b_221012
   MPI = 0.4 dB kuschnerov_3df_02a_221012
  FWM = 0 dB liu_3dj_01_2303, johnson_3dj_01a_230206
Consider Statistical Approach for worst case chromatic dispersion (CDq) liu_3dj_optx_01_230427

                                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                        3
                                                                       Ethernet Task Force

## Page 4

Status Report

Specs with work underway and more consensus is needed:
Current effort in ITU-T SG15 Q5 and IEC 86A WG1 to gather data from fiber vendors to support
   statistical model of chromatic dispersion.
    Interim values for CDq are proposed in liu_3dj_01_2307, pending more detailed calculation from ITU-T
    Are CDq limits for power budget and TDECQ compliance testing the same? Or additional allocation is need?
TDECQ reference equalizer
    Is an FFE-only reference receiver enough to equalize CDq limits?
    If not, should we include DFE or MLSE in the receiver? Stojanovic_3dj_01_2307
Exact pre-FEC BER for optical PMD is pending further analysis from the task force


Even the specs with consensus are subject to change if needed based on new analysis and
measurement data from the task force





                                                        IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                        4
                                                                       Ethernet Task Force

## Page 5

Transmit Characteristics

Description                                                         800G-LR4 proposal    Unit

Signaling rate, each lane (range)                                          113.4375          GBd                                                                          Receive Characteristics

Modulation format                                         PAM4                                                                                                                         Description                                                     800G-LR4 proposal     Unit

                                                                       1294.6 to 1296.6
                                                                                                                                   Signaling rate, each lane (range)                                      113.4375           GBd
                                                                       1299.1 to 1301.1
Lane wavelengths (range)                                                 nm
                                                                       1303.6 to 1305.6                          Modulation format                                      PAM4
                                                                       1308.1 to 1310.1
                                                                                                            Lane wavelengths (range)                                            1294.6 to 1296.6     nm
Side-mode suppression ratio (SMSR), (min)                               30                dB                                                                                     1299.1 to 1301.1
                                                                                                                                                                                   1303.6 to 1305.6
Total average launch power (max)                                            11.5             dBm
                                                                                                                                                                                   1308.1 to 1310.1
Average launch power, each lane (max)                                         5.5             dBm
                                                                                              Damage threshold, each lane                                              6.5              dBm
Average launch power, each lane (min)                                            -0.9             dBm
                                                                                                              Average receive power, each lane (max)                                   5.5              dBm
Outer Optical Modulation Amplitude (OMAouter), each lane (max)              5.7             dBm
                                                                                                              Average receive power, each lane (min)                                     -8               dBm
Outer Optical Modulation Amplitude (OMAouter), each lane (min)
for TDECQ <1.4 dB                                                             1.9             dBm                 Receive power (OMAouter), each lane (max)                               5.7              dBm
for 1.4 dB ≤ TDECQ ≤ 3.9 dB                                           0.5+TDECQ        dBm
                                                                                                                           Difference in receive power between any two lanes (OMAouter) (max)      3.3                 dB
Difference in launch power between any two lanes                         3                 dB
                                                                                                                        Receiver reflectance (max)                                              -26                 dB
Transmitter and dispersion eye closure for PAM4 (TDECQ), each lane (max) *     3.9                dB
                                                                                                                        Receiver sensitivity (OMAouter), each lane (max)
Transmitter eye closure for PAM4 (TECQ), each lane (max)                       3.2                dB                                                                                                                                    for TECQ <1.4 dB                                                              -5.5              dBm
                                                                                                                                    for 1.4 dB ≤ TECQ ≤ 3.9 dB                                                    -6.9 + TECQ         dBm|TDECQ-TECQ| (max)                                                          2.5                dB

Over/under-shoot (max)                                              22            %                    Stressed receiver sensitivity (OMAouter), each lane (max)                   -3               dBm

Transmitter power excursion (max)                                             3.1                                         Conditions of stressed receiver sensitivity test:

Extinction ratio, each lane (min)                                                3.5                dB                    Stressed eye closure for PAM4 (SECQ), lane under test *                    3.9                 dB

Transmitter transition time (max)                                       13                   ps                OMAouter of each aggressor lane                                         1.3              dBm

Average launch power of OFF transmitter, each lane (max)                      -16             dBm            *Measured with a TBD reference equalizer

                                                                                  dB/H
RIN15.6OMA (max)                                                         -139                                                                                                            z

Optical return loss tolerance (max)                                           15.6               dB

Transmitter reflectance (max)                                                -26                dB
*Measured with a TBD reference equalizer                         IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                           5
                                                                          Ethernet Task Force

## Page 6

Tx & Rx specs                                  Link Power Budget

                                                                                                                               800G-LR4
                                                                                                 Parameter                                            Unit
                                                                                                                                           proposal

                                                                                Power budget (for maximum TDECQ)                  11.3         dB

                                                                                                    Operating Distance                        10        km

                                                                                             Channel insertion loss                           6.3          dB

                                                                        Maximum discrete reflectance                      -35          dB

                                                                                                Allocation for penalties (for maximum TDECQ) *             5          dB

                                                                        *DGD=0.7dB and MPI= 0.4dB , kuschnerov_3df_01b_221012, kuschnerov_3df_02a_221012


                                                             Transmitter compliance channel specifications

                                                                                                              Dispersion*
                                                                                                           Max mean DGD
                                                                          Minimum             Maximum

                                                                                                       -19.6 ps/nm               +3 ps/nm                1.36 ps

                                                                                * liu_3dj_01_2307





                                                           IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                          6
                                                                          Ethernet Task Force

## Page 7

Conclusion



We have presented a status report on the consensus effort to propose an 800GBASE-LR4 baseline
   The consensus baseline proposal has TBD on:
       Length of linear reference equalizer
       Pre-FEC BER
    Interim values for CDq min and max



We expect further refinement as the task force progresses and more data comes available





                                                       IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s
                                                                                                                                       7
                                                                      Ethernet Task Force

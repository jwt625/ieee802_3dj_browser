# Baseline Proposal for Optical Link Training "OLT"

## Page 1

Baseline Proposal for Optical Link Training “OLT”


                              Ali Ghiasi – Ghiasi Quantum/Marvell
                        Vasu Parthasarathy – Broadcom
                           Roberto Rodes – Coherent
                                Chris Cole – Quintessent
                           Mike Dudek – Marvell
                        Whay Lee – Marvell
                          Matt Brown – Alphawave
                          Leon Bruckman – Huawei
                            Adee Ran - Cisco


                                IEEE 802.3dj Task Force
                                   Interim Meeting
                                Annapolis, Maryland


                          May 13, 2024

## Page 2

List of Contributors               List of Supporters


Matt Brown – Alphawave                Matt Brown – Alphawave
Adam Healey – Broadcom                                     David Cassan – Alphawave
Vasu Parthasarathy – Broadcom                                    Henry Wong – Alphawave
Adee Ran – Cisco                                         Jeff Slavick - Broadcom
Gary Nicholl – Cisco                                         Cedric Lam – Google
Roberto Rodes – Coherent
                                      Xiang Zhou – Google
Ulf Parkholm - Ericsson
                                      Xiang He – HuaweiAli Ghiasi – Ghiasi Quantum/ Marvell
                                     Arash Farhoodfar – MarvellKent Lusted – Intel
                                      Lenin Patra – MarvellMike Dudek – Marvell
Whay Lee – Marvell                    Drew Guckenberger – Maxlinear
Chris Cole – Quintessent                      Sridhar Ramesh – Maxlinear
Frank Chang – Source Photonics               Zvi Rechtman – Nvidia.



Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            2

## Page 3

Scope of OLT Proposal


❑Baseline proposal to to use CL176A AUI link training for optical link training OLT
❑OLT baseline provides following function:
   – Use the same training frame as CL176A structure
   – OLT baseline is based on CL176A but with some of fields changed to reserved
   – OLT uses relevant state diagram from CL176A (one not related to coefficient update)
           • For example, we don’t need coefficient update state diagram
   – Propagating RTS (Ready to Send) status from PCS-AUI-optical-AUI-PCS
   – Precoder enable/disable
           • Transmitter pre-coder is mandatory to implement but optional to enable using OLT
❑Follow Control Function of Clause 179.8.9 PMD for optical clauses implementation
   – Applies to all FECo and FECi relevant PMD clauses: CL 180, CL 181, CL 182, CL 183.





Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            3

## Page 4

Use CL176A Control/Status Field Structure for OLT
Use Table 176A-2 and 176A-3 with number of fields changed to reserved
    –  Highlighted rows indicated items changed to reserved.

          Table 176A-2 Control field structure with modification highlighted                             Table 176A-3 Status field structure with modification highlighted

Bit(s)           Name                                      Description                                                                             Bit(s)           Name                                     Description

15:14               Reserved                                 Transmit as 0, ignore on receipt                                       15                   Receiver ready                         1 = Training is complete and the receiver is ready for data
                                                                                                                                                                              0 = Request for training to continue
13:11               Reserved                                 Transmit as 0, ignore on receipt
                                                                                                                        14               One                                     Transmit as 1

                                                                                                                        13                  Reserved                                 Transmit as 0, ignore on receipt

                                                                                                                                    12:10               Modulation and precoding status          9 8 7
                                                                                                                                                                              1 1 1 = PAM4 free-running PRBS31 with precoding
                                                                                                                                                                              1 0 1 = Reserved
10                  Reserved                                 Transmit as 0, ignore on receipt                                                                                              1 1 0 = PAM4 free-running PRBS13 with precoding
                                                                                                                                                                              1 0 0 = PAM4 PRBS13
                                                                                                                                                                              0 1 1 = PAM4 free-running PRBS31
9:7                 Modulation and precoding request         9 8 7                                                                                                                   0 1 0 = PAM4 free-running PRBS13
                                                       1 1 1 = PAM4 free-running PRBS31 with precoding                                                                               0 0 1 = PAM2 free-running PRBS31
                                                       1 0 1 = Reserved                                                                                                          0 0 0 = PAM2 PRBS13
                                                       1 1 0 = PAM4 free-running PRBS13 with precoding
                                                                                                                       9                    Receiver frame lock                     1 = Frame boundaries identified                                                       1 0 0 = PAM4 PRBS13
                                                                                                                                                                              0 = Frame boundaries not identified                                                       0 1 1 = PAM4 free-running PRBS31
                                                       0 1 0 = PAM4 free-running PRBS13                                                                                                                       8                   Reserved                                 Transmit as 0, ignore on receipt
                                                       0 0 1 = PAM2 free-running PRBS31
                                                       0 0 0 = PAM2 PRBS13
                                                                                                                       7                      Parity                                 Even parity bit
6:5                 Reserved                                 Transmit as 0, ignore on receipt
                                                                                                                       6                  Extended Training (RTS)                 1 = No data is available, continue training
4:2                 Reserved                                 Transmit as 0, ignore on receipt                                                                                                                                                                              0 = Switch to data when training is completed

                                                                                                                                              5:3                 Reserved                                 Transmit as 0, ignore on receipt





                                                                                                                                              2:0                 Reserved                                 Transmit as 0, ignore on receipt
1:0                 Reserved                                 Transmit as 0, ignore on receipt





       Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            4

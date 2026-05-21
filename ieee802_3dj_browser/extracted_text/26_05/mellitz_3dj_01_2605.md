# Modal ERL Proposed Comment Overview Addressing D3.0 modal ER Comments

## Page 1

Modal ERL Proposed Comment Overview
Addressing D3.0 modal ERL Comments i-46, i-239, i-153 to i-165
Richard Mellitz, Samtec               Mike Dudek, Marvell
Adam Gregory, Samtec               Mike Li, AMD
Brandon Gore, Samtec
Timothy Wig, Samtec

IEEE P802.3dj joint electrical/optics/logic ad hoc teleconference, 21 April 2026





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Supporters
  ❑Howard Heck, TE Connectivity
  ❑Xu Jiang, LUXSHARE-ICT
  ❑Rick Rabinovich, Keysight
  ❑Noam Kutscher, Marvell
  ❑Tom Palkert, Samtec
  ❑Nathan Tracy, TE Connectivity
  ❑Geoff Zhang, AMD

Contributors
  ❑Adee Ran, Cisco


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Table of Contents

❑Modal ERL Computation
❑Modal ERL Documentation Example
❑Locations of modified tables and references
❑Respective modal ERL entries
❑Summary
❑Backup – Modal ERL Document





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Modal ERL Computation

Reference in mellitz_3dj_01b_2603.pdf
  Implement with editorial license
Includes:
❑Update for modal s-parameter references in 178A.1.2
❑Proposal for a new section 178A.3 for Modal Effective Return Loss
  computation





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

Modal ERL Documentation Example
                      Implement with editorial license

                                 ❑Rename modal
                                                  return loss entries
                                                  to point to table
                                            178D-8a referenced
                                                         in 178D.8.4





  Common-mode to common-mode return loss                     176D.8.4    Table 176D-8a

  Common-mode to differential-mode return loss                   176D.8.4    Table 176D-8a





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

Modify 176D.8.4 and add Table 176D-8a


The common-mode to common-mode return loss specification is satisfied by either meeting the requirement of Equation (179-15) or
having ERLCC value higher than the specification in Table 176D-8a.
The common-mode to differential-mode return loss specification is satisfied by either meeting the requirement of Equation (179-16)
or having ERLDC value higher than the specification in Table 176D-8a.
The differential-mode to common-mode return loss specification is satisfied by either meeting the requirement of Equation (179-23)
or having ERLCD value higher than the specification in Table 176D-8a.
Table 176D-8a shows which equations and modal ERL specifications are required for the return loss specifications. ERLCC, ERLDC, and
ERLCD are computed using the procedure in annex 178A.3 with the values in Table 176D–7 and Table 176D–8, with differential
reference impedance equal to 92.5 Ω, common mode impedance of 23.125 Ω, and with Tfx equal to twice the test fixture delay. Tfx is
provided by the test fixture provider. For host input and output, the test fixture delay is defined as the propagation delay between
the coaxial connector on the test fixture and the host-facing connection, excluding the mating interface discontinuity. For module
input and output, the test fixture delay is defined as the propagation delay between the coaxial connector on the test fixture and the
first discontinuity of the AUI-C2M connector.



Table 176D-8a

 Specification                  RL mask equation              RL mask figure                Modal ERL type               Modal ERL minimum
Common-mode to common-     Equation (179–15)                Figure 179–4                    ERLCC                        2 dB
mode
Common-mode to differential-   Equation (179–16)                Figure 179–5                    ERLDC                       17 dB
mode
 differential-mode to common-   Equation (179–23)                Figure 179–7                    ERLCD                       17 dB
mode


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

Implement with editorial license
applied from slide 5 and 6 to these
references





                                                                                       tx                                              rx                              channel tx or rx
                                                 RLcc         Rldc         Rlcd        RLcc         Rldc         Rlcd        RLcc         Rldc         Rlcd
178.9.2 Transmitter characteristics
178.9.3 Receiver characteristics
178.10 Channel characteristics                                                                                                                                  table 178-13
179.9.4 Transmitter characteristics                   table 179-7  table 179-7
179.9.5 Receiver characteristics                                                                                        table 179-11
179.11 Cable assembly characteristics                                                                                                table 179-16               table 179-16
176C.6.3 Transmitter characteristics
176C.6.4 Receiver characteristics
176C.7 Channel characteristics                                                                                                                                 table 176C-8
176D.6.4 Host output characteristics                 table 176D-2 table 176D-2
176D.6.5 Module output characteristics              table 176D-3 table 176D-3
176D.6.6 Host input characteristics                                                                                     table 176D-4
176D.6.7 Module input characteristics                                                                                   table 176D-5
179B.4.5 MTF DC                                                                                                                                              p. 914
179B.4.3 MTF CC                                                                                                                                p. 913


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

Adopt the data in the proposal
 mellitz_3dj_03a_2603 slide 3 with exceptions
 below
    I M P L E M E N T W I T H E D I T O R I A L L I C E N S E



section                                                                          tx                                           rx                             channel tx or rx
                                                ERLcc      ERLdc      ERLcd      ERLcc      ERLdc      ERLcd      ERLcc      ERLdc      ERLcd
178.9.2 Transmitter characteristics
178.9.3 Receiver characteristics
178.10 Channel characteristics                                                                                                                  17 dB
179.9.4 Transmitter characteristics (CR Host)            2 dB       17 dB
179.9.5 Receiver characteristics (CR Host)                                                                       17 dB
179.11 Cable assembly characteristics                                                                                      2 dB                   17 dB
176C.6.3 Transmitter characteristics
176C.6.4 Receiver characteristics
176C.7 Channel characteristics                                                                                                                  17 dB
176D.6.4 Host output characteristics                   2 dB       17 dB
176D.6.5 Module output characteristics                2 dB       17 dB
176D.6.6 Host input characteristics                                                                            17 dB
176D.6.7 Module input characteristics                                                                          17 dB
179B.4.5 MTF DC                                                                                                                  17 dB
179B.4.3 MTF CC                                                                                                        2 dB


  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

Summary

Ref to straw poll #13 in
https://www.ieee802.org/3/dj/public/26_03/motions_3dj_2603.pdf





Apply modal ERL as described in this presentation which corrects and
clarifies mellitz_3dj_03a_2603, slides 2 and 3.



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 11

Backup – Modal ERL Document


S E E M E L L I T Z _ 3 D J _ 0 2 _ A D H O C _ 2 6 0 4 2 1 . P D F F O R A C L E A R E R V I E W





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

14

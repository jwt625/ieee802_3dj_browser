# IEEE802.3dj Modal ERL Proposal

## Page 1

IEEE802.3dj Modal ERL Proposal


Addressing d2.3 comments 40, 41, 42

Richard Mellitz, Samtec
Adam Gregory, Samtec
Brandon Gore, Samtec
Timothy Wig, Samtec

March 2026, Vancouver, BC, Canada IEEE P802.3dj Plenary





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Supporters

❑Howard Heck, TE Connectivity
❑Xu Jiang, LUXSHARE-ICT
❑Kevin Mammenga, Wilder Technologies
❑Rick Rabinovich, Keysight
❑Upen Reddy Kareti, Cisco Systems Inc.
❑Noam Kutscher, Marvel
❑Toshiaki Sakai, Socionext
❑Steve Sekek, Wilder Technologies
❑Bill Simms, NVIDIA
❑Scott Sommers, Molex
❑Nathan Tracy, TE Connectivity
❑Jeff Zhang, AMD
❑Pavel Zivny, Multilane


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Agenda

Slides are overview bullets with detailed text to right
❑Update s-parameter reference in 178A.1.2
❑Propose new section 178A.3 for Modal Effective Return Loss
❑Modal ERL Requirements





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Update for 178A.1.2

                                                    178A.1.2 Channel        DD               CD

                                      S11   S12   S13   S14                                  Each  signal  path and modal parameter  of  the channel  is measured
                                                                              according to the guidance given in 178A.1.3 to obtain the differential-mode
                                      S21   S22   S23   S24
                                                                                        scattering matrix S(f), common-mode scattering matrix Scc(f), common-
                                      S31   S32   S33   S34                               mode to differential-mode scattering matrix Scd(f),  differential-mode to
                                                              common-mode scattering matrix Sdc(f), defined by Equation (178A–1) at                                      S41   S42   S43   S44
                                                                           each measurement frequency f.

        DC                CC                                                                                            𝑠11 𝑓    𝑠12 𝑓                                  𝑆𝑓=                                                  (178A-1a)
                                                                                          𝑠22 𝑓   𝑠22 𝑓

                                                                                                𝑠𝑐𝑐11 𝑓    𝑠𝑐𝑐12 𝑓❑Define modal S-parameters             𝑆𝐶𝐶𝑓=                                               (178A-1b)
                                                                                                𝑠𝑐𝑐22 𝑓    𝑠𝑐𝑐22 𝑓
  (SDD SCC SCD SDC) in 178A.1.2 to
                                                                                           𝑠𝑐𝑑11 𝑓   𝑠𝑐𝑑12 𝑓
                                           𝑆𝐶𝐷𝑓=                                                (178A-1c)  support referencing for                                          𝑠𝑐𝑑22 𝑓   𝑠𝑐𝑑22 𝑓
   calculations of modal ERL/SCMR                                                                                           𝑠𝑑𝑐11 𝑓   𝑠𝑑𝑐12 𝑓
                                           𝑆𝐷𝐶𝑓=                                                (178A-1c)
                                                                                           𝑠𝑑𝑐22 𝑓   𝑠𝑑𝑐22 𝑓
❑Using S(f) as SDD(f)for backward
                                                                                Adjust 178A.1.2 for modal references
   compatibility

   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

Add section to 178A for Modal ERL

❑Define names for modal

                                            178A.3 Modal Effective Return Loss  ERL parameters

                                                  Modal Effective Return Loss (ERLCC, ERLCD, ERLDC) are figures of merit for the modal electromagnetic
                                                  wave reflections from a device or a channel input or output. Where:

                                                     ERLCC        is common-mode to common-mode effective return loss, derived from the return loss
                                                                       measurement SCC11(f)

                                                    ERLCD        is common-mode to differential-mode effective return loss, derived from the return
                                                                                         loss measurement SCD11(f)

                                                    ERLDC        is common-mode to common-mode effective return loss, derived from the return loss
                                                                       measurement SDC11(f)

                                                    ERLCC, ERLCD, and ERLDC shall be calculated using the method described in this annex.

                                                   The parameters used to calculate ERLCC, ERLCD, ERLDC are listed in Table 178A–14. The values assigned
                                                                    to these parameters are defined by the Physical Layer specification that invokes the modal ERL method.





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

Modal Pulse Time-Domain Reflection (PDTR)

❑Define names for

                                              178A.3.1 Pulse time-domain reflection signals  modal PTDR

                                               ERLCC, ERLCD, and ERLDC are derived respectively from unity pulse time-domain reflection signals   signals, like PTDR
                                                   PTDRCC(t), PTDRCD(t), and PTDRDC. PTDRCC(t), PTDRCD(t), and PTDRDC are defined at the test points
                                                      defined in the Physical Layer specification that invokes the modal ERL method. PTDRCC(t), PTDRCD(t), and  used for ERL
                                         PTDRDC may be acquired directly from an appropriately filtered time domain reflectometer (TDR), or
                                                      derived mathematically from measured scattering parameters S(f),Scc(f), Scc(f), and Scc(f), cascaded with❑Reference modal                                                           transmitter and receiver filters, according to the procedure in this subclause. See 178A.1.2 for scattering
                                                     parameters measurement recommendations including frequency step, start frequency, and stop frequency.  S-parameter naming
  as defined in
  178A.1.2





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

Modal ERL parameters

❑Add parameter definitions
  needed for modal ERL, using
  ERL parameters as the basis





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

Modal Pulse Time-Domain Reflections

❑Using the filtered return loss
  functions compute modal PTDR
  using ERL PTDRas the basis
❑Reference modal S-parameter
  naming as defined in 178A.1.2





             PTDR





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

Effective modal reflection waveforms

❑Compute effective
  modal reflection
  waveforms, Reff(t),from
  modal PTDRusing 93A
  gating functions (Grr and
   Gloss)



             Reff(t)




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

Sample Variances


❑Compute reflection variance for
  each reflection sample offset
        





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

Computing the Effective Reflection at a Probability

                        Probability Density Function             Cumulative Distribution            X-Quantile Amplitude
                                                                    Function
                                                                            x%

                                                                  CDF
                              PDF

❑Use the reflection sample
   with the worst variance
❑Compute the reflection PDF,
  then statistically integrate to
   get the reflection CDF.
❑Determine the reflection
  amplitude corresponding to
   the x-quantile
     • the point where the CDF
      equals x%
     •  I.e. x% is the      probability                DER0


    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

Report Modal ERL in dB

❑Modal ERL is the dB of
  the reflection amplitude





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

Modal ERL Requirements: Overview


❑The modal return-loss mask shall remain informative in this draft
   revision.
❑A minimum modal ERL requirement is proposed for inclusion in the
  corresponding normative tables of the relevant clause sections.
❑Subsequent slides provide the detailed informative notes and
  proposed normative requirements





 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Propose Informative Notes in
Respective Table Sections


                  section                                                                  tx                                    rx                      channel tx or rx
                                                        ERLcc     ERLdc    ERLcd    ERLcc    ERLdc     ERLcd    ERLcc    ERLdc    ERLcd
                 178.9.2 Transmitter characteristics        ✓
                 178.9.3 Receiver characteristics                                       ✓
                178.10 Channel characteristics                                                         ✓
                 179.9.4 Transmitter characteristics        ✓     ✓
                 179.9.5 Receiver characteristics                                       ✓
                179.11 Cable assembly characteristics                                          ✓          ✓
                 176C.6.3 Transmitter characteristics       ✓     ✓
                 176C.6.4 Receiver characteristics                                      ✓
                176C.7 Channel characteristics                                                         ✓
                 176D.6.4 Host output characteristics       ✓     ✓
                 176D.6.5 Module output characteristics      ✓     ✓
                 176D.6.6 Host input characteristics                                     ✓
                 176D.6.7 Module input characteristics                                    ✓

                                    key
                    At note to respecive table that "The mask is
                                    informative"                           Proposal for informative notes—not normative
                                                    requirements—to be inserted into the
                                                         respective tables across the IEEE 802.3dj draft.


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Propose Minimum Modal ERL
Requirement for Respective Sections

 Aligned to data in mellitz_3dj_01b_2601, mellitz_3dj_adhoc_01a_251030, & mellitz_3dj_adhoc_01a_250829





                                               Proposal for minimum modal ERL requirements—to
                                        be added as table entries into the respective tables
                                                            across the IEEE 802.3dj draft.


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     15

## Page 16

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

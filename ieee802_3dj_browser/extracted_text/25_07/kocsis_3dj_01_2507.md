# MTF FOM Alignment Proposal

## Page 1

MTF FOM Alignment Proposal


               Sam Kocsis, Hansel D’Silva   Amphenol

                                        July 2025

                        Related to comments #604, 605





P802.3dj                                                                                           Jul 2024                                                                         1

## Page 2

Motivation





•  All references in Annex179B are related to normative MTF FOM calculations





  P802.3dj                                                                                     JulyJul 20242025                                                                         2

## Page 3

Context





     IEEE Project   COM Transmitter Transition Time – Tt   FOM Transition Time - Tt, Tr, Tnt, Tft       Delta Time
                                          (ps)                                         (ps)                         (%)

       802.3ck                    6                                7.5* (Tt for ERL)                  25

        802.3dj                     4                                         6, 5, 4.25                  TBD


• The basis for the FOM transition time is often the COM transition time





  P802.3dj                                                                                     JulyJul 20242025                                                                         3

## Page 4

Determining a Practical Transition Time



                           MTF FOM calculations will be
                                         applied to TP1-TP2 measurements





• What is the fastest rise time that we could see at TP1?





  P802.3dj                                                                                     JulyJul 20242025                                                                         4

## Page 5

Determining a Practical Transition Time


1. Start with HL case,
  PKG= 8 mm
  BRD= 9 mm                    Target

2. Reduce loss to
   informative minimum

3. Observe transition time
   at MDI connector input




      IEEE Project   COM Transmitter Transition Time – Tt   FOM Transition Time - Tt, Tr, Tnt, Tft       Delta Time
                                          (ps)                                         (ps)                         (%)

        802.3ck                    6                                7.5* (Tt for ERL)                  25

        802.3dj                     4                                 5                       25




  P802.3dj                                                                                     JulyJul 20242025                                                                         5

## Page 6

Proposal




                                                                              TtTt == 5ps5ps





                                                                                                                                                                    5

                                                                                                                                                                    5



• Set the transition times for MTF FOM calculations to the same value





  P802.3dj                                                                                     JulyJul 20242025                                                                         6

## Page 7

Proposal – Compliance Requirements




                                                                              TtTt == 5ps5ps


                                       0.1750.175 dBdB





                                                                                                                                                                   500500

                                                                                                                                                                   500500

                                                                                                                                                                    5

                                                                                                                                                                    5





                                                                                                                                                                                          3.23.2

                                                                                                                                                                                          1.21.2

                                                                                                                                                                                          3.43.4
• Set the transition times for MTF FOM calculations to the same value





  P802.3dj                                                                                     JulyJul 20242025                                                                         7

## Page 8

Summary

• D2P0 while technically complete has some in consistencies related to the
 FOM calculations in Annex 179B
• Other metrics may be considered for Annex 179B, but if there is no
  consensus to remove/replace metrics we should clean up the current
  methods
• Propose to adopt the changes to the transition time, parameter settings,
  and compliance criteria on Slide 7





  P802.3dj                                                                                     JulyJul 20242025                                                                         8

# MTF Performance Evaluation

## Page 1

MTF Performance Evaluation


               Sam Kocsis, Hansel D’Silva   Amphenol

                          November 2025

                      Related to comments #232, 301, 302





P802.3dj                                                                                           Jul 2024                                                                         1

## Page 2

ERL – Comment #301





P802.3dj                                                             NovJul 20242025                                                                         2

## Page 3

ERL – Comment #301

     X              X              • ERL computations for MTF and CA
                                  have different reference points
                                            • Same fixture Pass CA, but Fail MTF




  X      X





P802.3dj                                                             NovJul 20242025                                                                         3

## Page 4

ERL – Comment #301





        Coax Conn.          0.15ns                                                Coax Conn. 0.09ns


         Cabled-based Fixture                   PCB-based Fixture

• The issue persists for multiple implementation styles
• A   of 0.15ns should fully remove effects of coaxial connector     Tfx




  P802.3dj                                                             NovJul 20242025                                                                         4

## Page 5

ERL – Comment #301





• Issue #1 – It is not clear how the effects of differences between the
  insertion loss of an actual fixture and the reference insertion loss are to
  be accounted for





  P802.3dj                                                             NovJul 20242025                                                                         5

## Page 6

Version 01a aligns with Eq179B-1 and Eq179B-2 in related heck and healey contributions

             ERL – Comment #301





      TP2 or TP3 Fixture “HCB”            CA Test Fixture “MCB”

       Sample Delta IL = ~0.5dB              Sample Delta IL = ~1.0dB

  Ildd_tfref obtained by open circuit HCB measurement          Ildd_catfref obtained by MTF-HCB calculation
           described in kocsis_3dj_01_2509



P802.3dj                                                             NovJul 20242025                                                                         6

## Page 7

Summary – ERL, Comment #301

                                               •  If we are to remove/add insertion
                                           loss/delay to the test fixture
                                    measurements, it is difficult to do so
                                        while maintaining the defined
                                        reference planes
                                               • De-embedding algorithms exist to
                                      support removal of the coaxial
                                      connector
                                               • Removing the coaxial connector
                                   from the reference plane would
                                make apply models more consistent





P802.3dj                                                             NovJul 20242025                                                                         7

## Page 8

Summary – ERL, Comment #301

• ERL results typically do not correlate with COM results
• Different ERL reference planes makes interpretation of results difficult
• Propose to allow a   of 0.15ns in Table 179B-1 (for MTF)                          Tfx
• Consider interest in enabling de-embedding for future Draft





 Artificial discontinuity
 at coaxial connector




  P802.3dj                                                             NovJul 20242025                                                                         8

## Page 9

RLcc – Comment #302





• Issue #1 – This is the only mask in 179B that doesn’t extend to 67GHz
• Issue #2 – The mask may be overly constraining for the use cases





  P802.3dj                                                             NovJul 20242025                                                                         9

## Page 10

RLcc – Comment #302





                                     MTF Requirement TP1-TP2





P802.3dj                                                             NovJul 20242025                                                                       10

## Page 11

RLcc – Comment #302





    CA Requirement TP1-TP4                MTF Requirement TP1-TP2
  C2M Requirement @TP1a/TP4





P802.3dj                                                             NovJul 20242025                                                                       11

## Page 12

Version 01a updates options for Eq179B-7

     Equation Options – RLcc, Comment #302





                                      Option A





                                      Option B





                                      Option C





P802.3dj                                                             NovJul 20242025                                                                       12

## Page 13

Summary – RLcc, Comment #302

• Mask needs to be extended to 67GHz
• The observed compliance issue primarily exists on TP1 measurements
• The MCB allocation was reduced by 1dB (assumed with Comment #232)
• Propose to separate RLcc mask for TP1 and TP2 (e.g. Option B/A)
  OR
• Relax mask to match Equation 179-12 (e.g. Option B or Option C)
  OR
• Transition to Modal ERL requirement





  P802.3dj                                                             NovJul 20242025                                                                       13

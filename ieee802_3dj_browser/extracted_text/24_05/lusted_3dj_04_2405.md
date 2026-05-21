# COM Reference RX Progress Update v4.5 – 13 May 2024

## Page 1

COM Reference RX Progress
Update v4.5 – 13 May 2024
Kent Lusted, Intel Corporation, IEEE P802.3dj Task Force Electrical Track
                               Chair
                        Rich Mellitz, Samtec





                                                  IEEE P802.3dj Task Force, May 2024                                                    1

## Page 2

Review: Adopted COM Ref
 RX Framework
  • At the January 2024 interim
   meeting, the TF adopted (related
   to COM):
       • New reference RX framework of
      RXFFE+1DFE
       • New MMSE coefficient
       optimization procedure




https://www.ieee802.org/3/dj/public/24_01/healey_3dj_01_2401.pdf





                                                                  IEEE P802.3dj Task Force, May 2024                                                    2

## Page 3

Review: Adopted MLSE Equation for
 Evaluation of Channels
  • At the January 2024 interim
   meeting, the TF adopted (related
   to COM) the MLSE Eq U1.c for
   evaluation
       • Implementation penalty = TBD
  • Note: No commitment to use
   MLSE effect in COM for any
    electrical interface or PMD



https://www.ieee802.org/3/dj/public/24_01/shakiba_3dj_01b_2401.pdf



                                                                  IEEE P802.3dj Task Force, May 2024                                                    3

## Page 4

COM Work Item List

Implemented and in Task Force test/use:
• RXFFE + 1 DFE framework and MMSE coef optimization   Thank you to Adam Healey
                                                                                               for the thorough review of
• FFE Floating taps                                     COM v4.4 that identified
                                                                                          several bugs• MLSE Eq U1.c – initial capability in place

In the queue:





                                                              IEEE P802.3dj Task Force, May 2024                                                    4

## Page 5

Observations with COM v4.5

• COM release v4.4 focused on fixes to the RXFFE + 1 DFE framework and MMSE coef
  optimization and initial implementation of FFE floating tap and MSLE U1.c
     • Code available at: https://www.ieee802.org/3/dj/public/tools/index.html
• COM development (pre-release) v4.5beta3 has several more important fixes to v4.4
     • Code available at: https://www.ieee802.org/3/dj/public/adhoc/COM/index.html
• Commit requests (e.g. changes) are posted and reviewed
     • https://www.ieee802.org/3/dj/public/adhoc/COM/index.html
• Current COM usage notes:
     • Do not use MLSE yet.  Still not complete nor fully tested
     •  If floating taps are used, then
             •  RXFFE FLOAT CTL = FOM (or not specified)
     • Increasing Tx FFE beyond 1 tap will greatly increase run time
     •  Full grid searching is recommended
             •  Local search = 0 (or not specified)
             •  sample_adjustment = [ -16 16 ]


                                                              IEEE P802.3dj Task Force, May 2024                                                    5

## Page 6

List of Commit Requests (1/2)


Commit         Submitter       Description                                    Disposition
Request #
4p4_1            Rich Mellitz      Error in implementing method of computing    Accept
                      COM with Rx FFE
4p4_2            Rich Mellitz     Reduce execution time when using Tx FFE      Accept
4p4_3            Rich Mellitz     Change name of MLSE function in code to      Accept
                                      align with adopted shakiba_3dj_01b_2401
                             and adjust PSDs
4p4_4            Rich Mellitz      Floating taps algorithm ISI method gives better  Revise. Overtaken by
                                      results than FOM method when 3 or more      events.
                                groups are used





                                                              IEEE P802.3dj Task Force, May 2024                                                    6

## Page 7

List of Commit Requests (2/2)


Commit Request #  Submitter       Description                                    Disposition
4p4_5          Adam Healey    Correct errors in function MMSE_FOM()        Accept
4p4_6          Adam Healey    Indexing error in function get_PSDs()           Accept
4p4_7          Adam Healey    Sampling time search does not minimize       Accept
                                mean-squared error
4p4_8          Adam Healey    Incorrect value of sigma_N assigned in         Accept
                                     function Create_Noise_PDF()


        With these changes [4p4_1 : 4p4_8], COM v4.5beta3 = COM 4.5





                                                              IEEE P802.3dj Task Force, May 2024                                                    7

## Page 8

Summary

• Participants are asked to review COM code changes to ensure alignment with P802.3dj
  Annex 178A
     • Need a few volunteers to cross check a few channel analysis results
• We must get the adopted framework and functionality correct FIRST … then work on
  improving run time and adding the new adopted features
     • Other requests/changes/improvements/features/etc are not being considered at this time until
      the backlog is cleared
     • Create COM configuration spreadsheets after more baseline COM parameter values are adopted
• Please start using COM v4.5 in channel analysis and consider contributions for the
  electrical ad hoc meetings and the July Plenary
     • Floating taps may yield sub-optimal results. Caution urged here.
     •  Initial U1.c MLSE function (U0 EQ also still in the code)
• The COM code may need to change because of comment resolution on D1.0
• Send bug reports or functional issues or change requests to Kent and Rich
     • Or bring them to the COM ad hoc


                                                              IEEE P802.3dj Task Force, May 2024                                                    8

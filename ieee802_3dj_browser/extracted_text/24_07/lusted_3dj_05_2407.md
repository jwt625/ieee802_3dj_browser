# COM Reference Update v4.6 – July 2024

## Page 1

COM Reference Update v4.6
       – July 2024
Kent Lusted, Intel Corporation, IEEE P802.3dj Task Force Electrical Track
                               Chair
                        Rich Mellitz, Samtec





                                                  IEEE P802.3dj Task Force, July 2024                                                    1

## Page 2

List of Commit Requests (1/2)


Commit Request #  Submitter       Description                               Proposed Disposition
4p5_1              Rich Mellitz       •  Implement function for MLSD described in   Accept
                                 Annex 178A
                                             •  Remove access to untested MLSE code
                                             •  And subsequent reporting requirements
                                             •  Add new config parameters to support
                              MLSE
4p5_2          Adam Healey     •  The location of the cursor sample (or the    Accept
                               number of channel pre-cursor samples 𝑑𝑑ℎ),
                                                      is not always correctly identified in
                                        functions MMSE() and get_PSDs().





                                                              IEEE P802.3dj Task Force, July 2024                                                    2

## Page 3

List of Commit Requests (3/3)


Commit Request #  Submitter       Description                               Proposed Disposition
4p5_3           Upen Reddy      •  The NEXT lengths and voltage values for     Accept
                      Kareti and Ali      the package is supposed to come from the
                     Ghiasi              receiver package. However, the current
                                        version of COM takes lengths from the
                                         transmitter package (this is incorrect) and
                                     the voltages from the receiver (this is
                                          correct)
                                             •  Minimal impact observed. ~0.2dB
4p5_4           Upen Reddy      •  The reported location of floating taps does   Accept
                      Kareti and Ali      not match the locations of the reported
                     Ghiasi               coefficient values





                                                              IEEE P802.3dj Task Force, July 2024                                                    3

## Page 4

Summary

• Participants are asked to use 4.6 COM code going forward
    • Includes commit requests 4p5_1 to 4p5_4
• Switching gears to COM configuration definitions
    • Initial AUI C2M contribution provided by Rich and located on the COM ad hoc
    webpage
• Send bug reports or functional issues to Kent and Rich
    • Or bring them to the COM ad hoc





                                                              IEEE P802.3dj Task Force, July 2024                                                    4

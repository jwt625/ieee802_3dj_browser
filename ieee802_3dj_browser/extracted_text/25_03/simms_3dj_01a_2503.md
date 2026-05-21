# Updated proposal Electrical Parameters of DME

## Page 1

Updated proposal Electrical Parameters of DME
(1D4 Comment 219)

Bill Simms, Piers Dawe
NVIDIA
March 2025 802.3 Plenary Meeting





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                 1

## Page 2

Supporters




        • Matt Brown Alphawave Semi
        • John Calvin - Keysight
        • Mike Dudek – Marvell
        • Ali Ghiasi – Ghiasi Quantum LLC





March 2025                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                                  2

## Page 3

References




        • Proposed update Electrical Parameters of DME
              • Shared Jan 9th 802.3dj Optics Joint with Electrical and Logic ad hoc
              • https://www.ieee802.org/3/dj/public/adhoc/optics/0125_OPTX/simms_3dj_optx_02a_250109.pdf
        • Updated proposal Electrical Parameters of DME
              • Shared Feb 20th 802.3dj Optics Joint with Electrical and Logic ad hoc
              • https://www.ieee802.org/3/dj/public/adhoc/optics/0225_OPTX/simms_3dj_adhoc_01_250220.pdf





March 2025                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                                  3

## Page 4

Review of Comment 219 draft 1.4





March 2025                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                                  4

## Page 5

Review of DME discussion




        • Suggestion to reduce DME differential peak-to-peak output voltage from 1200mV to 1000mV to align
              • Applying to existing PMD types would be out of scope due to backward compatibility (requires Maintenance to update)
              • Suggestion to reduce only for 200G/Lane devices
              • Make new limit forward looking: for 200G/Lane and higher rates
              • Discussion to reduce for TX only
              • AUIs do not use AN but CR and C2M share the same connector styles so interconnection between them is likely


        • Current table shown





March 2025                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                                  5

## Page 6

Updated proposed change to Table 73-1 [Proposal A]
                The Extended Technology Ability Field in Table 73A–1a is for 200G/lane CR and KR


      Table 73-1 DME electrical characteristics
        • Black existing: Blue proposal


                          Parameter                    Min Value     Technology Ability Group     Units
                                                                  0           1
                                                           Max Value    Max Value
          Transmit differential peak-to-peak output voltage       600        1200        1000     mV
           Receive differential peak-to-peak input voltage        200        1200        1200     mV



       0 When not indicating a technology in the Extended Technology Ability Field

       1 When indicating one or more technologies in the Extended Technology Ability Field





March 2025                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                                  6

## Page 7

Updated proposed change to Table 73-1 [Proposal B]
                The Extended Technology Ability Field in Table 73A–1a is for 200G/lane CR and KR


      Table 73-1 DME electrical characteristics
        • Black existing: Blue proposal


                          Parameter                    Min Value            Technology Ability Group            Units
                                                                  0           1           2
                                                           Max Value    Max Value    Max Value
          Transmit differential peak-to-peak output voltage       600        1200        1000        1000     mV
           Receive differential peak-to-peak input voltage        200        1200        1200        1000     mV



        When indicating one or more technologies in the Technology Ability Field and not indicating a
       0
           technology in the Extended Technology Ability Field
        When indicating one or more technologies in the Technology Ability Field and one or more
       1
           technologies in the Extended Technology Ability Field
        When indicating one or more technologies in the Extended Technology Ability Field and not
       2
            indicating a technology in the Technology Ability Field



March 2025                                   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                                  7

## Page 8

Thank You





                                          IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, 1.6 Tb/s Ethernet Task Force                                                                                                                                                                             8

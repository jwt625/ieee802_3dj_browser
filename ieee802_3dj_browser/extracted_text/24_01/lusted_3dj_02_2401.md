# Baseline Proposal for In-band training functions for 200 Gb/s per lane Electrical Interfaces

## Page 1

Baseline Proposal for In-band training
     functions for 200 Gb/s per lane
             Electrical Interfaces
                          Adee Ran, Cisco
                             Kent Lusted, Intel





2024                                                          IEEE P802.3dj January 2024 Interim                                                    1

## Page 2

Introduction

• Link Training (LT) continues to be a key tool to maximize electrical SERDES
 performance
• LT in use since 10G/lane rates for backplane and copper cables
     • LT on AUI C2C starting at 50G/lane
• Many contributions on electrical link training, including but not limited to:
     • lusted_3dj_02a_2303
     • ghiasi_3dj_01_230116
     • mehta_3dj_elec_01a_230831
     • ran_3dj_elec_01a_240104
     • Straw Poll from 4 January 2024 Electrical ad hoc showed support
• We are not discussing the “optical link training” topic



2024                                                          IEEE P802.3dj January 2024 Interim                                                    2

## Page 3

Agenda

• Brief description of the PMD control function defined in clause 136
  (with additional updates in clause 162)
• Lay out the benefit of in-band training on electrical interfaces
• Propose adopting the Cl 162 PMD control function as the basis of the
  baseline for backplane and copper cable PMDs
    • All the pieces are there. Update as needed in D1.x
• Propose defining an in-band PMA training function as the basis of the
  baseline for electrical interfaces at 200 Gb/s per lane





2024                                                          IEEE P802.3dj January 2024 Interim                                                    3

## Page 4

Benefits of in-band training

• Enables optimization of joint performance of the transmitter, receiver, and
  channel.
• Allows a wide range of receiver implementations.
• Provides well-defined startup process and conditions for detection of a
  valid signal.
• Enables decentralized optimization of SerDes without requiring pervasive
 management
     • Providing shorter power-up time.
     • Simplifying software development and system integration.
• An established method is available (clause 136 PMD control)
     • The training frame structure (Figure 136-3) can be re-used.


2024                                                          IEEE P802.3dj January 2024 Interim                                                    4

## Page 5

PMD Control Function Usage

• The PMD control function is currently specified for use with most of
 the backplane and passive copper cable PHYs (e.g., 50GBASE-CR,
 800GBASE-KR8, etc.)
    • P802.3dj should follow the same approach for these types of PHYs
• Some AUI C2C (e.g. Annex 120D, Annex 120F, etc.) provide a method
  to configure by management a transmit equalizer using a set of
  control and status variables based on the PMD Control Function
    • No training frames are used
    • P802.3dj could follow the same approach for these types of electrical
      interfaces
• Not used (to date) in IEEE on AUI C2M interfaces



2024                                                          IEEE P802.3dj January 2024 Interim                                                    5

## Page 6

Elements of the Cl 136 PMD Control Function

• Exchange training frames
  consisting of
    • Marker, used for alignment
    • Message portion – control and
      status field, using Differential
     Manchester Encoding (DME)
    • Training pattern
• Asynchronous
 request/acknowledge messaging
• “Link-up” process defined by
  state diagrams



2024                                                          IEEE P802.3dj January 2024 Interim                                                    6

## Page 7

Control and status fields (Clause 162, 802.3ck)





2024                                                          IEEE P802.3dj January 2024 Interim                                                    7

## Page 8

Clause 136 state diagrams





2024                                                          IEEE P802.3dj January 2024 Interim                                                    8

## Page 9

For Backplane and Copper Cable PMDs

• IEEE Std. 802.3ck-2022, Cl
 162.8.11 can be used as the
  training baseline for 200G/lane
 Backplane and Copper Cable
 PMDs
    • Some changes will likely be
     required, e.g. max_wait_timer value
    • But this is a good starting point.





   2024                                                          IEEE P802.3dj January 2024 Interim                                                    9

## Page 10

For AUI C2M and C2C – PMA Training

• Ethernet links defined in this project typically consist of multiple segments
     • Optical links: optical (PMD to PMD) and electrical (AUI) segments
     • Electrical links can also be segmented with AUI-C2C
• Optimization of the electrical output signal on each of these segments has proven
  to be beneficial even at existing rates
     • IEEE Std. 802.3ck-2022 introduced “AUI-S” and “AUI-L”
     • OIF is adding CMIS Support for Host-Module Link Training on 112G links
• AUI C2M, in particular, are much more challenging that in the past
     • 3bs: Annex 120E ~13 dB (die-to-die)
     • 3ck: Annex 120G ~= 22dB (die-to-die)
     • 3dj: discussing the range of 30-36 dB (die-to-die)
• We should consider in-band PMA training
     • Or “PMA output control function”



2024                                                          IEEE P802.3dj January 2024 Interim                                                   10

## Page 11

Reuse for PMA output control function

• The PMD control function has a great architecture for the PMA output
  control function
• Establishes:
     • Commonality across electrical PMDs and electrical interfaces
     • Reusable building blocks within implementations, which increases interoperability
• All PMAs with physically instantiated interfaces (AUIs) at 200 Gb/s per lane
  (within type 1/2 PHYs and extenders) should use the same definitions.
• Propose to adopt the Cl 136-3 Training Frame structure as the basis of the
 PMA output control function
     • Control Field and Status Field bit definitions may need modifications.



2024                                                          IEEE P802.3dj January 2024 Interim                                                   11

## Page 12

Necessary updates for in-band PMA training
(training over AUIs)
• Operation across multiple segments
     • The PMD training function does not address segmented links
• Consideration of different segment types
     • AUIs in the link may be of different speeds, with/without support for in-band training
     • Unknown number of AUIs on each side of the link
     • Optical segments may or may not have a training function
• Considerations of out-of-band management, e.g., CMIS
     • Detection of module type, control of PMD output, etc.
     • Observability, debugging
• Effects on electrical specification methodology
• All these are future work items that should be addressed during the project.
     • There may be others, based on contributions.


2024                                                          IEEE P802.3dj January 2024 Interim                                                   12

## Page 13

Summary                                                        Straw Poll results from 4 January 2024 Electrical ad hoc:

• Reviewed existing PMD control function
• In-band PMA training has a lot of potential
  benefits
     • There is a good starting point (PMD control
       function)
     • Some changes may be required for PMAs, e.g.
      message content and state diagrams
• Recommend to adopt link training based on
  IEEE Std. 802.3ck-2022, Cl 162.8.11 as the
  baseline for 200G/lane Backplane and
  Copper Cable PMDs
• Recommend to adopt in-band training
  based on the clause 136 training frame
  structure (Figure 136-3) for all AUI segments
  with electrical interfaces at 200 Gb/s per
                                                                                                   https://www.ieee802.org/3/dj/public/adhoc/electrical/24_0104/3dj_elec_adhoc_Straw_Polls_240104.pdf  lane.


2024                                                          IEEE P802.3dj January 2024 Interim                                                   13

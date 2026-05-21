# Update - 28 Jul

## Page 1

802.3dj D2.0
        Comment Resolution
         Common Track


                Matt Brown (Alphawave Semi), 802.3dj Chief Editor
            Adee Ran (Cisco), 802.3dj Electrical Track Lead Editor
                         Leon Bruckman (Nvidia)





July 2025                                                        IEEE P802.3dj Task Force                                                                1

## Page 2

Introduction


  ●  This slide package was assembled by the 802.3dj editorial team to provide
     background and detailed resolutions to aid in comment resolution.
  ●  Specifically, these slides are for the various common-track comments.





July 2025                                                        IEEE P802.3dj Task Force                                                                2

## Page 3

Sub-clause Heirarchy





July 2025                                                        IEEE P802.3dj Task Force                                                                3

## Page 4

Also the hierarchy 174A.9.1 and 174A.10.1 are unnecessary. These can be removed, the underlying
                                                           headings promoted. Some rewording is necessary. 174A – Subclause hierarchy

                                                               Current hierarchy: Comment #403
                                                             174A.8 Error ratio tests for 200 Gb/s per lane ISLs <reword this one>
                                                                 174A.8.1 Block error ratio test methods using PMA-based measurements <delete this one>
                                                                   174A.8.1.1 PMA block error ratio test configurations <promote heading level>
                                                                   174A.8.1.2 PMA block error counters <promote heading level>
                                                                   174A.8.1.3 PMA error histogram measurement <promote heading level>
                                                                   174A.8.1.4 Convolution of error histograms <promote heading level>
                                                                   174A.8.1.5 Error mask test method using PMA-based measurements <promote heading level>
                                                                   174A.8.1.6 Block error ratio method for all lanes using PMA-based measurements <promote heading level>
                                                                   174A.8.1.7 Block error ratio method for a single lane using PMA-based measurements <promote heading level>
                                                             174A.9 Error ratio tests for 800GBASE-LR1 ISLs <reword this one>
                                                                 174A.9.1 Block error ratio test methods using Inner FEC measurements <delete this one>
                                                             174A.10 Error ratio tests for a PHY <reword this one>
                                                                174A.10.1 Block error ratio method using PCS-based measurements <delete this one>



                                                        Proposed hierarchy:
                                                             174A.8 Error ratio tests for 200 Gb/s per lane ISLs using PMA measurements
                                                                 174A.8.1 PMA block error ratio test configurations
                                                                 174A.8.2 PMA block error counters
                                                                 174A.8.3 PMA error histogram measurement
                                                                 174A.8.4 Convolution of error histograms
                                                                 174A.8.5 Error mask test method using PMA measurements
                                                                 174A.8.6 Block error ratio method for all lanes using PMA measurements
                                                                 174A.8.7 Block error ratio method for a single lane using PMA measurements
                                                             174A.9 Error ratio tests for 800GBASE-LR1 ISLs using Inner FEC measurements
                                                                 174A.9.1 Block error ratio test methods using Inner FEC measurements
                                                             174A.10 Error ratio tests for a PHY
                                                                174A.10.1 Block error ratio method using PCS measurements


July 2025                                                        IEEE P802.3dj Task Force                                                                4

## Page 5

Error Ratio Figures





July 2025                                                        IEEE P802.3dj Task Force                                                                5

## Page 6

174A — Error ratio figures
 Comment #106, 292





#292 and #106 propose adding figures to help
understand the context for each of the error ratio
allocations.
Note also, that #590 (in bucket #1) proposes to rename
“network path” to “mac-to-mac path”.





July 2025                                                        IEEE P802.3dj Task Force                                                                6

## Page 7

174A — Error ratio figures
 Proposed generalized figure for MAC-to-MAC path
 Relevant to 174A.3, 174A.4, 174A.5 (excluding 800GBASE-ER1/ER1-20)





                        xMII Extender            PHY                                PHY                  xMII Extender





                             AUI(s),                      AUI(s),                                               AUI(s),                      AUI(s),
                MII                         MII                             Electrical or optical medium                         MII                         MII                                                                                  (RS-FEC)     etc.                   (RS-FEC)                                                                                                                                                                                         (RS-FEC)     etc.       PMD                                               PMD     etc.                   (RS-FEC)                                     (RS-FEC)     etc.                   (RS-FEC)                            MAC/RS                                                                                                                                                                                                                                                                                                                                                                                                                  MAC/RS
                     XS            XS                                                                                   XS            XS                                                                     PCS                                                                                           PCS




                       XS-to-XS                              PHY-to-PHY (PCS-to-PCS)                                XS-to-XS
                  FLR < 0.1E-11                              FLR < 6E-11                              FLR < 0.1E-11


                                                 MAC-to-MAC path (Ethernet network path)
                                                        FLR < 6.2E-11




July 2025                                                        IEEE P802.3dj Task Force                                                                7

## Page 8

174A — Error ratio figures
   Proposed generalized figure for MAC-to-MAC path
   Relevant to 174A.3, 174A.4, 174A.5 (for 800GBASE-ER1/ER1-20)





For 800GBASE-ER1/ER1-20…
Option #2 (above) was adopted in Draft 1.5.
    -    Requires different figure
D2.0 comment #xxx proposes to adopt option # (right)
    -   Can use same figure as previous slide, if adopted
These options were proposed in the following contribution:
https://www.ieee802.org/3/dj/public/25_03/brown_3dj_04a_2503.pdf
     July 2025                                                        IEEE P802.3dj Task Force                                                                8

## Page 9

174A — Error ratio figures
  Comment #585





Comment #585 proposes to change the FLR budgeting for 800GBASE-LR1.
The appropriate diagram can be used once that decision is made.
Shown here for reference.





     July 2025                                                        IEEE P802.3dj Task Force                                                                9

## Page 10

174A — Error ratio figures
 Proposed figure for optical PHY types

                     PHY                                              PHY




                C2C AUI      C2M AUI                  Optical fiber           C2M AUI      C2C AUI               MII              MII     (RS-FEC)  PMA                     PMA                       PMA    PMD                            PMD    PMA                       PMA                     PMA     (RS-FEC)                   MAC/RS                                                                                                                                                                                                                                                                                                                                                        MAC/RS
                   PCS                                                                                                                                                         PCS


                                                                             FEC                                      FEC
                C2C AUI      C2M AUI                 Optical fiber           C2M AUI      C2C AUI               MII              MII     (RS-FEC)  PMA                     PMA                     PMA       PMD                            PMD       PMA                     PMA                     PMA     (RS-FEC)                   MAC/RS                                                                                                           Inner                                                               Inner                                                                                                                                MAC/RS
                   PCS                                                                                                                                                         PCS



                C2C link      C2M link           PMD link            C2M link      C2C link          BER limits assume errors
             BER < 0.08E-4  BER < 0.24E-4        BER < 2.28E-4        BER < 0.24E-4  BER < 0.08E-4           are uncorrelated


                                                       PCS-to-PCS
                                      CER < 1.45E-11, BER < 2.92E-4



July 2025                                                        IEEE P802.3dj Task Force                                                               10

## Page 11

174A — Error ratio figures
 Proposed figure for electrical PHY types





                       PHY                                 PHY





                                                                Electrical medium                       C2C AUI                               C2C AUI               MII                            MII     (RS-FEC)  PMA                     PMA  PMD     (backplane, cable)      PMD  PMA                     PMA     (RS-FEC)                                               MAC/RS                                                                                                                                                                                                                                                        MAC/RS
                                 PCS                                                                                                         PCS



                       C2C link          PMD link              C2C link         BER limits assume errors
                    BER < 0.08E-4       BER < 2.76E-4          BER < 0.08E-4          are uncorrelated


                                             PCS-to-PCS path
                               CER < 1.45E-11, BER < 2.92E-4





July 2025                                                        IEEE P802.3dj Task Force                                                                    11

## Page 12

DATA/TRAINING mode
Comments 191, 190, 192, 193, 195, 196,
           198, 163, 166, 177





July 2025                                                        IEEE P802.3dj Task Force                                                               12

## Page 13

DATA/TRAINING mode
 Comments 191, 190, 192, 193, 195, 196, 198, 163, 166, 177





July 2025                                                        IEEE P802.3dj Task Force                                                               13

## Page 14

DATA/TRAINING mode
 Comments 191, 190, 192, 193, 195, 196, 198, 163, 166, 177




Suggested change in 179.8.2
                                                                          Suggested change in 179.8.9





Similar paragraphs should be added in other “PMD transmit function”
subclauses 180.5.2, 181.5.2, 182.5.2, and 183.5.2.
Example in 180.5.2:


                                                                                         Similar changes should be made in all instances of “DATA mode”.





If ILT is added to coherent PMDs (175 and 187) then changes should be applied in 185.5.2
and 187.5.2 too.

Note that, in these PMDs, TRAINING mode does not use a PAM4 symbol stream; it has a
different effect (send local_pattern). Appropriate modifications should be made.

 July 2025                                                        IEEE P802.3dj Task Force                                                               14

## Page 15

ILT state diagrams
   Comments 459, 626





July 2025                                                        IEEE P802.3dj Task Force                                                               15

## Page 16

ILT state diagrams
 Comments 459, 626





July 2025                                                        IEEE P802.3dj Task Force                                                               16

## Page 17

ILT state diagrams
 Comments 459, 626





                                                                            Problem:

                                                                                        training_status is defined as a per-interface
                                                                                       variable (in 178B.14.2.1), but it appears in both
                                                                                   per-lane and per-interface state diagrams.
                                                                                Formally there needs to be more than one
                                                                                           variable.

                                                                        Note that the value READY is assigned only be
                                                                                  the per-interface state diagram; READY is
                                                                                    equivalent to (all lanes are IN_PROGRESS) and
                                                                                              (local_rts is true).




    Per-lane state diagram                     Per-interface state diagram



July 2025                                                        IEEE P802.3dj Task Force                                                               17

## Page 18

ILT state diagrams
  Comments 459, 626

 Proposed changes:
 Define a new variable in 178B.14.3.1 (Per-lane variables): lane_training_status





Use this new variable in the per-lane state diagrams instead of training_status.


 For the per-interface variable training_status:

Option A: keep it as a state diagram variable and change its          Option B: delete its assignment from the per-interface state diagram
definition as follows:                                                   (Figure 178B-8), making it a non-state-diagram variable, and use the
                                                                          following definition:





   July 2025                                                        IEEE P802.3dj Task Force                                                               18

## Page 19

ILT 178B — Adjacent service interface
        Comment #123, 448





July 2025                                                        IEEE P802.3dj Task Force                                                               19

## Page 20

ILT 178B — Adjacent service interface
 Comment #123, 448





                                                                                   There is only one service interface on an AUI component
                                                                                                 or PMD, so it is not necessary to qualify it with the word
                                                                                                     “adjacent”.

                                                                                                        In fact, the word adjacent is used to reference the AUI
                                                                               component or PMD on the other side of a retimer.

                                                                          Change the note in 178B.14.2.1 to:                                                                                                                                                                    retimer
                                                                 NOTE — For a PMD or an AUI component below a PMA,
                                                                     SIGNAL_OK is received via the IS_SIGNAL.request primitive
                                                                                                        of the service interface above the PMD or AUI component. For
                                                                                            an AUI component above a PMA, the SIGNAL_OK is received
                                                                                                           via the IS_SIGNAL.indication primitive of the service interface                                                                                                                                                                      retimer                                      below the AUI component.

                                                                          Change other references of “adjacent service interface” to
                                                                                                   “service interface”.



July 2025                                                        IEEE P802.3dj Task Force                                                               20

## Page 21

174A – terminology
     Comment #52





July 2025                                                        IEEE P802.3dj Task Force                                                               21

## Page 22

174A – terminology                                                     A related presentation has not been requested (yet).
 Comment #52                                        However,The diagramthiscapturesslide providesthe variousan figure,entitiesupdateas definedsince presentedfor ILT in D2.0.to the ad hoc.
                                                                       Provided to the editorial team by John D’Ambrosia.
                                                                          This diagram is provided as a reference for discussion and as a proposed diagram to add
                                                                                       into Annex 178B.

                                                            As shown, the diagram includes two path types: XS-to-XS in an xMII extender and
                                                              PCS-to-PCS across a pair of PHYs and the medium between.





July 2025                                                        IEEE P802.3dj Task Force                                                               22

## Page 23

July 2025                                                        IEEE P802.3dj Task Force                                                               23

## Page 24

Comments #421
      Leon Bruckman, Nvidia





July 2025                                                        IEEE P802.3dj Task Force                                                               24

## Page 25

Comment





July 2025                                                        IEEE P802.3dj Task Force                                                               25

## Page 26

D2.0





July 2025                                                        IEEE P802.3dj Task Force                                                               26

## Page 27

Proposed response – Option 1


NOTE – For the purpose of adjacent_signal_ok, the
                                                       DTE XS
adjacent interface of a PMD in a PHY attached to an
xMII extender is the service interface of the PHY XS;              PMA
and the adjacent interface of the AUI component
                                                             GAUI-n                     Extender
above the PHY XS is the service interface of the
PMD.
                                                    PMA

                                                      PHY XS

                                                   adjacent_signal_ok
                                                              XGMII              adjacent_signal_ok


                                                       PCS

                                                    PMA           PHY

                                                   PMD

                                                          MDI


                                                      MEDIUM


July 2025                                                        IEEE P802.3dj Task Force                                                               27

## Page 28

Proposed response – Options 2 and 3

●Option 2
   ○ILT is done separately on extenders, and RTS is not communicated to
       the RS-to-RS link – such that extenders create separate paths
   ○As can be interpreted from D2.0 text
●Option 3
    ○Either Option 1 or Option 2 is allowed (left open for implementation)





July 2025                                                        IEEE P802.3dj Task Force                                                               28

## Page 29

ILT overview

     Comments 220, 290, 374, 498, 553, 116





July 2025                                                        IEEE P802.3dj Task Force                                                               29

## Page 30

ILT overview - text in question





The overview is short and focuses on training frames.
It does does not point to 178B.5 where the path
start-up aspects are described in more detail.





                                             More details in 178B.5.1 through 178B.5.3




   July 2025                                                        IEEE P802.3dj Task Force                                                               30

## Page 31

ILT overview
 Comments 220, 290, 374, 498, 553, 116


220   The overview of ILT is confusing. ILT has two aspects - there is per-ISL training, and there is the end-to-end path startup behavior. These
      need to be more clearly separated in the overview text. The "continuous exchange of fixed-length training frames" is not entirely accurate -
        that may be what happens during the training phase, but is certainly not what happens once the training is completed.
290   The term inter-sublayer link training (or ILT) by name defines a protocol over an intersublayer link (or ISL). Each ISL is one of several possible
       physical links between a pair of MAC sublayers. It is possible only a subset of the ISLs supports ILT. Annex 178B also defines a path start-up
       protocol which uses the outcome of ILT on each of the physical links, where supported, to determine when the path between a pair of PCSs
       or between a pair of extender suppliers is ready, allowing for some ISLs that do not support ILT.
      However, the combination of these two layers of functionality are references only as ILT. This is confusing!
374   3 major functions are included in the ILT: Electrical LT, Optical LT, and inter-sublayer link signal or RTS. Designating everting as ILT is rather
       confusing throughout the draft.

424   There should be a distinction between "ILT", which is a protocol on a single ISL, and the end-to-end (RS-to-RS) path bring-up procedure. The
         latter is an ability that is enabled by the former, but is system-level result, while ILT is a local mechanism.
       Additional terminology may be helpful, e.g. "Physical layer startup procedure".
498   Change "in a ISL or multi-ISL paths" to "in a ISL path or multi-ISL paths"
553   The description "ILT supports these functions through the continuous exchange of fixedlength training frames between peer interfaces in an
       ISL" indicates training frames are continuously exchanged. The presumed purpose to be contiuous would be for the AUI components to
      update their equalization coeficients yet there is no desription of returning to training such as with recovered clock while continuing to carry
        real traffic nor is there status indicators that updated training is occurring.
116   Replace: "ILT enables independent ISL training in a multi-ISL path that includes AUI components and PMDs. It also supports operation over
       paths that include ISLs that do not implement ILT".
       With "ILT supports independent training of ISLs in a multi-ISL path. ILT also operates over paths that include ISLs that do not support ILT".





July 2025                                                        IEEE P802.3dj Task Force                                                               31

## Page 32

ILT overview
 Comments 220, 290, 374, 498, 553, 116

Suggested rewrite of 178B.2:

178B.2 Overview

ILT  is an internal function of physically instantiated interfaces (PMDs and AUI components) that controls the establishment of
communication with a peer interface within an inter-sublayer link (ISL).

ILT functions in each sublayer utilize service interface primitives to communicate the status of each ISL to adjacent sublayers. Through
 this communication, ILT creates a well-defined path start-up process for paths that include one or more ISLs. Initially all ISLs are in
TRAINING mode, in which the data sent to the peer is generated locally by each interface. The ILT function provides coordinated
 transition of all ISLs to DATA mode, in which data is communicated across interfaces between the endpoints of the path.

For interfaces that use PAM4 signaling, ILT includes a training protocol, used in TRAINING mode, that facilitates clock and data
recovery and enables control of peer transmitter settings by exchange of fixed-length training frames between peer interfaces. Two
 versions of the training protocol are defined, E1 and O1. ILT can also establish communication between interfaces that do not use a
 training protocol.

Terminology used by ILT is defined in 178B.3. The behavior of ILT within a specific interface is described in 178B.4. The path startup
 process is described in 178B.5. 178B.6 through 178B.13 specify the E1 and O1 training protocols for PAM4 interfaces. The state
diagrams in Figure 178B–7 and Figure 178B–8, and their associated variables defined in 178B.14, apply for all interfaces that include an
ILT function, with or without a training protocol.


July 2025                                                        IEEE P802.3dj Task Force                                                               32

## Page 33

ILT overview
 Comments 220, 290, 374, 498, 553, 116

Suggested change in 178B.5:

178B.5 Path start-up process

ILT enables establishment of communication independently in each ISL within a path consisting of one of more ISLs, that can include
AUI components and PMDs, and includes a training protocol that enables optimization of transmitter settings. The path can include ISLs
 that do not use a training protocol.

The status of each ISL is communicated to adjacent sublayers using service interface primitives. This enables start-up of the whole path
by coordinated transition of all interfaces in the path from TRAINING mode to DATA mode.

Path start-up is achieved as follows:

< existing text >




Additional editorial changes in 178B.3 through 178B.5 (which are all introductory subclauses)
may be beneficial.
Implement with editorial license.

July 2025                                                        IEEE P802.3dj Task Force                                                               33

## Page 34

July 2025                                                        IEEE P802.3dj Task Force                                                               34

## Page 35

Comment #405                                        Current text in Draft 2.0.





     Proposed updates in yellow highlight:

      174A.8.1.7 Block error ratio method for a single lane using PMA-based measurements
      This test method permits measurement of the performance of each physical lane in a PMD or AUI component with p lanes using error checkers and
       counters in the PMA. If this test passes for all p lanes, then the PHY or xMII Extender will meet the expected codeword error ratio.

      Determine the block error ratio for lane i as follows:
       a) Measure the error histogram Hm(i)(k) (see 174A.8.1.3).
       b) Calculate the error histogram Ha(k) for the added BER using Equation (174A–5) with BER = BERadded.
       c) Initialize He(k), the composite error histogram, with Ha(k).
       d) For p times, iteratively assign the result of hconv(He(k) , Hm(i)(k)) (see 174A.8.1.4) to He(k).
       e) The measured block error ratio for lane i is equal to He(16).
     The expected block error ratio is met for lane i if the measured value on lane i is less than the codeword error ratio limit specified in 174A.4 for an
     xMII Extender or 174A.5 for a PHY-to-PHY link.

July 2025                                                        IEEE P802.3dj Task Force                                                               35

## Page 36

July 2025                                                        IEEE P802.3dj Task Force                                                               36

## Page 37

Comment #593, etc., page 1
 Shortened tests for rx sensitivity





                                                                          Contribution he_m_3dj_01_2507 shows that a block error histogram measured over a short
                                                                       time frame can be extrapolated with reasonable accuracy.

                                                                However, the method to determine compliance to the block error ratio is not in line with the
                                                                   methodologies in Annex 174A.





July 2025                                                        IEEE P802.3dj Task Force                                                               37

## Page 38

Comment #593, etc., page 2
 Shortened tests for rx sensitivity





                                                                         Histograms can be measured according to 174A.8.1.3.
                                                                              This seems to be consistent with he_m_3dj_01_2507.
                                                                The key is that the extrapolated histogram can be used for H_m(i)(k).

                                                                                        Let’s assume a single lane 200GBASE-DR1.
                                                                 Then there is one lane and only H_m(1)(k). Which again is the measured histogram,
                                                                                extrapolated to H_m(1)(16).





July 2025                                                        IEEE P802.3dj Task Force                                                               38

## Page 39

Comment #593, etc., page 3
 Shortened tests for rx sensitivity





                                                              The block error ratio can be directly calculated using the method in 174A.8.1.6.
                                                                               H_m(1)(k) would be the extrapolated histogram from the previous slide.
                                                                        H_a(k) is calculated using the BER_added from 180.2.
                                                            BER_added is 6.4E-5 for these PHY types.

                                                              The block error ratio estimate is H_e(16).





July 2025                                                        IEEE P802.3dj Task Force                                                               39

## Page 40

Comment #593, etc., page 4
 Shortened tests for rx sensitivity





July 2025                                                        IEEE P802.3dj Task Force                                                               40

## Page 41

Comment #593, etc., page 5
 Shortened tests for rx sensitivity


                Editor’s suggested changes:

              Delete footnote c in Table 180-8.

                In 180.9.12 "Receiver sensitivity" and 180.9.13 "Stressed receiver sensitivity", add the
                following:

               Receiver sensitivity is measured with conformance test signal at TP3 (see 180.8). The measured
                 [stressed] receiver sensitivity is the lowest value of OMA_outer where the receiver meets the
               requirements in 180.2 using the test method in either 174A.8.1.5 or 174A.8.1.7.

          NOTE -- To reduce test time, a means to provide statistical projection of the measured histograms
                 (see 174A.8.1.3), if the statistical projection is modelled accurately by a linear fit extrapolation,
                follows. Extrapolate the measured histogram to h_m(i)(16) using a line determined by a linear fit of
                log(h_m(i)(k)), for k = 1 to n, where n is the largest value of k, where all bins from 0 to n have a
               count greater than 2.





July 2025                                                        IEEE P802.3dj Task Force                                                               41

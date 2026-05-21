# Making Sense of Annex 178B

## Page 1

Making sense of Annex 178B


                       Matt Brown (Alphawave Semi)
                       Marco Mascitto (Nokia)
                               Jeff Slavick (Broadcom)
                   Eugene Opsasnick (Broadcom)
                    Tom Huber (Nokia)
          John D’Ambrosia (Futurewei a US subsidiary of Huawei)
                        Kent Lusted (Synopsys)
                  Adam Healey (Broadcom)
                           David Law (HPE)



September 2025                                                        IEEE 802.3dj Task Force                                                           1

## Page 2

Supporters

•   Kapil Shrikhande (Marvell)                        •   Jose Galan, MaxLinear
•   Xiang He (Huawei)                             •   Eric Maniloff, Ciena
•  Guangcan Mi (Huawei)                          •   David Malicoat, Senko/Independent
•  Adee Ran (Cisco)                              •   Andras De Koos, Microchip
•   Gary Nicholl (Cisco)                             •   Nathan Tracy, TE
•   Leon Bruckman (Nvidia)                          •   Mark Nowell, Cisco
•   Mike Dudek, Marvell                            •  Norm Swenson, Norman Swenson Consulting/Nokia &
•    Ali Ghiasi, Ghiasi Quantum                                   Point2
                                              •   John Calvin, Keysight•   Eric Bernier, Huawei
                                              •   Mike Wingrove, Ciena•   Yuanjie Chen, Marvell
                                              •  Tom Palkert, Samtec•  James Weaver, Arista
                                              •  Howard Heck, TE•   Pavel Zivny, MultiLane
                                              •   Jerry Pepper, Keysight•   Mau-Lin Wu, MediaTek
•   Paul Hong, MaxLinear




   September 2025                                                        IEEE 802.3dj Task Force                                                           2

## Page 3

Introduction


  •  There has been mixed views on what is ILT, path start-up, etc., as
    defined in Annex 178B in Draft 2.1
  This contribution...
  •  Walks through some of the current definitions
  •  Proposes reallocations of functions differentiating between the link
     training on physical interfaces and the orderly start-up of a the
     physical links a pair of MAC sublayers.
  •  Does not go into deep function details but rather looks at the
     architecture top down.




September 2025                                                        IEEE 802.3dj Task Force                                                           3

## Page 4

Some definitions in Draft 2.1





September 2025                                                        IEEE 802.3dj Task Force                                                           4

## Page 5

Inter-Sublayer Link (ISL) definition in Draft 2.1





September 2025                                                        IEEE 802.3dj Task Force                                                           5

## Page 6

AUI component is equivalent to a PMD sublayer





xAUI-n                                                               xAUI-n





    September 2025                                                        IEEE 802.3dj Task Force                                                           6

## Page 7

“Path” definition in IEEE 802.3-2022





   The term “path” is already defined above in IEEE 802.3-2022. It is effectively a network
   connection from MAC sublayer at one end to the MAC at the other end. Within the physical layer
    this would be RS to RS.





September 2025                                                        IEEE 802.3dj Task Force                                                           7

## Page 8

Path as defined in Clause 178B Draft 2.1





September 2025                                                        IEEE 802.3dj Task Force                                                           8

## Page 9

What to do...





September 2025                                                        IEEE 802.3dj Task Force                                                           9

## Page 10

Intended “Path” in Annex 178B is RS to RS





Although this is effectively the same as the general definition in 1.4.455, it might be helpful to rephrase it in the
context of ILT and path start-up:

Path -- The sequence of ISLs and intermediate sublayers providing the connectivity between two Reconciliation
Sublayers. See Figure 178B–1.

 September 2025                                                        IEEE 802.3dj Task Force                                                          10

## Page 11

ILT and RTS function definitions

• The Inter-Sublayer Link Training (ILT) Function provides optimization of data
  signaling and coordinates the transition to data mode on an ISL.
• The Ready to Send (RTS) Function is defined as the controlled transfer of the
 RTS signal (that is necessary to support the Path Start-Up (PSU) process)
  across ISLs and sublayers.
• Note: The ILT function defined in Annex 178B includes a means of supporting
  the RTS function by means of an RTS status bit in the training frame.
• ISLs that are not specified to support ILT/RTS as defined in this standard may
  include equivalent capabilities however this is beyond the scope of this
  standard.





  September 2025                                                        IEEE 802.3dj Task Force                                                          11

## Page 12

ILT and RTS specifications

• PMD types defined in clause 178 through 183 are specified to support the ILT
  function and the RTS function (as defined on the previous slide).
• The xAUI-n (the AUI component) defined in annexes 176C and 176D are
  specified to support the ILT function and the RTS function (as defined on the
  previous slide).
• The PCS (clauses 119, 172, 175), PMA (clauses 120, 173, 176), Inner FEC
  (clause 177), and DTE/PHY XS (clauses 118, 171) sublayers are specified to
  support the RTS function via the inter-sublayer service interface SIGNAL_OK
  parameter.
• Note: The task force has expressed interest in defining support for the RTS
  function for 800GBASE-LR1, 800GBASE-ER1, and 800GBASE-ER1-20 PHY
  types but no proposal has been adopted.




  September 2025                                                        IEEE 802.3dj Task Force                                                          12

## Page 13

Functional separation of RTS and ILT


                   peer interfaces             adjacent interfaces        peer interfaces


                                                       Retimer


        AUI component             AUI component             PMD                PMD
                                                                                                                                                                                                                                        sublayers                                                function                                                                                                                                                                     function                                                                             function       function                                                                                function       function                                                              function                              Channel                                      function                                                                                                                                                                                                                                                                             Channel                                                                                                                                 other                       ILT                              ILT                                                                                                                                    ILT                  RTS                                                              RTS                             RTS   ILT                                                                                                                                          RTS
                         ISL
                                                                          ISL


                                RTS signaling using      RTS signaling using ILT             RTS signaling using ILT
                                               service interface              training frames.                     training frames.
                                          parameter SIGNAL_OK.


September 2025                                                        IEEE 802.3dj Task Force                                                          13

## Page 14

Path start-up (PSU) concepts

 Path start-up (PSU) is the coordinated, orderly initialization of ISLs in a link and
 transition to data mode of the entire path.
 Within the scope of this standard (Draft 2.1)...
 • A path supports PSU if the physical layer at each end supports path start-up.
 • A Physical Layer supports PSU if the PHY and xMII Extender (if included)
   both support path start-up.
 • An xMII Extender supports PSU if every ISL and sublayer within it is specified
   to support RTS (and ILT if defined for the AUI/PMD).
 • A PHY supports PSU if every ISL and sublayer within it is specified to support
  RTS (and ILT if defined for the AUI/PMD).
 • An AUI component or PMD supports PSU if it supports ILT and RTS.





September 2025                                                        IEEE 802.3dj Task Force                                                          14

## Page 15

ILT function and RTS function specification
 allocation

   178B.4, 178B.5, and 178B.7 include all specifications for both ILT function and RTS function
    (inter-mixed throughout).

     The RTS function is defined by the following specifications:
      (a) the RTS state diagram Figure 178B-6 and related variables, functions, etc.
      (b) logic converting the per-lane ILT states to per-interface RTS states
       (c) coding and decoding the SIGNAL_OK parameters
      (d) formalizing the process within a retimer described in 178B.5.1.1

     The ILT function is defined by specifications in those subclauses not listed for the RTS function
     above.

   The path start-up protocol described in 178B.6 is facilitated by the combination of the RTS and ILT
    functions.




September 2025                                                        IEEE 802.3dj Task Force                                                          15

## Page 16

Proposed revisions to Annex 178B
  •  Change the annex title to: “Path start-up functions for electrical and optical interfaces”
  •   Revise scope (178B.1), overview (178B.2), and definitions (178B.3) to account for the
      separation of ILT and RTS functionality as proposed in previous slides.
  •  Create a subclause tree for each of the following reorganizing specifications according to
       definitions on previous slides as follows:
       •   Inter-sublayer link training (ILT) – new 178B.4
       •  Ready to send (RTS) – new 178B.5
       •  Retimer – new 178.6
       •  Path start-up – new 178B.7 (was 178.6)
  •  Remove any specifications that define ISL functionality for ISLs that are not already explicitly
       specified to support RTS/ILT in Draft 2.1. See slide 12.
  •  Delete the definition of xAUI-n in 178B.3. This term is never used in Annex 178B.
  •  Update references from PMD clauses (178 through 183), AUI annexes (176C and 176D), and
      introduction clauses (116, 169, 174) appropriate, and elsewhere as appropriate.
  •  Any other consequences changes as appropriate.
September 2025                                                        IEEE 802.3dj Task Force                                                          16

## Page 17

Figure 178B-2
                                                                                                                                                                                                                                                                                                                                               function
                                                                                                                              RTSFigure 178B-2 would need to be updated to show:
•  input SIGNAL_OK parameter is processed by the
  RTS function
•  coordinates transmitter clock and data cutover
•  the RTS status bit in the training frame is controlled
   by the RTS function

Update to the right is an approximate illustration.





    September 2025                                                        IEEE 802.3dj Task Force                                                          17

## Page 18

Thanks





September 2025                                                        IEEE 802.3dj Task Force                                                          18

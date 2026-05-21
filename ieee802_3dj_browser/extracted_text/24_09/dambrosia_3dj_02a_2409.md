# DR / DR-x MDI: Support for Breakout

## Page 1

DR / DR-x MDI: Support for Breakout
 (Comments #341 and #342)

 IEEE P802.3dj Task Force Meeting
 IEEE 802.3 Sept 2024 Interim


• John D’Ambrosia, Futurewei, U.S.
  Subsidiary of Huawei
• Matt Brown, Alphawave Semi

## Page 2

Supporters

  Guangcan Mi, Huawei
  Jeff Maki, Juniper
  Jon Lewis, Dell





Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                              Page 2

## Page 3

Introduction
    The following presentation addresses the following comments
     – Comment #341 (SC 180.8.3.1) - Any DR MDI is also capable of supporting any lower lane count DR
         interfaces than what it is specified for as applicable, as well as combinations. Clause 180.8.3.1.1 starts
           off specifying 400GBASE-DR2 with twelve total positions.  It could support multiple ports of 200GBASE-
       DR1, or could support a combination of a single 400GBASE-DR2 with two ports of 200GBASE-DR1.
     – Comment #342 (SC 182.8.3.1.1) - Any DRx-2 MDI is also capable of supporting any lower lane count
       DRx-2 interfaces than what it is specified for as applicable, as well as combinations. Clause 182.8.3.1.1
          starts off specifying 400GBASE-DR2-2 with twelve total positions.  It could support multiple ports of
       200GBASE-DR1-2, or could support a combination of a single 400GBASE-DR2-2 with two ports of
       200GBASE-DR1-2.
    “Breakout” scenarios can be supported – why wouldn’t we?
     –  Annex 162C addresses MDIs for 100GBASE-CR1, 200GBASE-CR2, and 400GBASE-CR4, and 800GBASE-
       CR8
     –  Annex 179C addresses MDIs for 200GBASE-CR1, 400GBASE-CR2, 800GBASE-CR4, and 1.6TBASE-CR8
     – QSFP-DD maps electrical signal to optical port mapping (Per Rev 7.0 - QSFP112 specifications removed
        from QSFP-DD and forwarded to SNIA.)
     –  OIF CMIS - The CMIS specification also explicitly defines the mapping of groups of electrical lanes to
          particular fibers, though it does not specifically identify lanes numbers within a group.
     – See section 6.2.1.3. https://www.oiforum.com/wp-content/uploads/OIF-CMIS-05.2.pdf
    This presentation suggests how DRx / DRx-2 MDI’s could be specified to address break-out.



Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                              Page 3

## Page 4

Background

   For 200GBASE-DR1 (200GBASE-DR1-2)
    – Examples of MDI include:
       Connectorized fiber pigtail
     PMD receptacle
    – No wavelength assignment
    – Per 180.8.3.2 / 182.8.3.2 - When the MDI is a connector plug and
      receptacle connection, it shall meet the interface performance
       specifications of IEC 61753-1 and IEC 61753-021-02.





Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                              Page 4

## Page 5

Background (Comment #341)


•  The MDI for either single 400GBASE-DR2 or 800GBASE-DR4 and its requirements are specified
   in 180.8.3.3- 2 to 12 fibers
•  Mapping DR2 and DR4 MDI lane assignments to the same connector
•  For both assignments
      •  Only single port of target PHY defined





    Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                              Page 5

## Page 6

Background (Comment #341) - continued

• Only single port of target PMD implemented
• The MDI for a single 1.6TBASE-DR8 is specified in 180.8.3.4
  for 16 fibers. 1.6TBASE-DR8-2 shall use a single-row 16-fiber interface





    Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                              Page 6

## Page 7

Background (Comment #342)
 •  The MDI for either single 400GBASE-DR2-2 or 800GBASE-DR4-2 and its requirements
   are specified in 182.8.3.3- 2 to 12 fibers
 •  Mapping DR2-2 and DR4-2 MDI lane assignments to the same connector
 •  For both assignments
        •  Only single port of target PHY defined





Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                              Page 7

## Page 8

Background (Comment #342) - continued

• Only single port of target PMD implemented
• The MDI for a single 1.6TBASE-DR8 is specified in
  182.8.3.4 for 16 fibers.
•  Note – Caption to Fig 182-9 is incorrect – it should be 1.6TBASE-DR8-2





    Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                              Page 8

## Page 9

PHY Mapping to MDIs

   Multiple PHY types could be mapped to the fiber connector (1x 12 fiber)
   specified in 180.8.3.3 (182.8.3.3) (in different configurations)
   – 200GBASE-DR1 (DR1-2)
   – 400GBASE-DR2 (DR2-2)
   – 800GBASE-DR4 (DR4-2)

   Multiple PHY types could be mapped to the fiber connector (1x16 fiber)
   specified in 180.8.3.4 / 182.8.3.4 (in different configurations)
   – 200GBASE-DR1 (DR1-2)
   – 400GBASE-DR2 (DR2-2)
   – 800GBASE-DR4 (DR4-2)
   – 1.6TBASE-DR8 (DR8-2)





Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                              Page 9

## Page 10

Leverage IEEE 802.3 - CR – 1:1 mapping logical PMD/MDI
                                                                                         Similar to IEEE P802.3dj,lanes to to connector contacts                                                                                  Source: IEEE Std 802.3ck-2022      Tables 179C-2 / 179C-4

                                                                          Mapping of logical PMD lanes to physical connector lanes is
                                                                                                            explicitly defined for non-breakout and breakout cases.
                                                                                        Therefore, for each Ethernet group, lane 0 is explicit.

                   1-lane
                                                            2-lane
                   1-lane
                                                                                                     4-lane
                   1-lane
                                                            2-lane
                   1-lane
                                                                                                                                              8-lane
                   1-lane
                                                            2-lane
                   1-lane
                                                                                                     4-lane
                   1-lane
                                                            2-lane
                   1-lane





        29 Aug 2024         IEEE P802.3dj Optical / Logic Ad hoc Mtg                                                                        Page 10

## Page 11

Proposed Remedy

   Create annex for “Multi-MDI Per Connector” (w / editorial license)
    – Create Optical Lane Assignments to address multiple configurations for 1x
     12 row fiber, based on:
      200GBASE-DR1 (DR1-2)
      400GBASE-DR2 (DR2-2)
      800GBASE-DR4 (DR4-2)
    – Create Optical Lane Assignments to address multiple multiple
      configurations for 1x 16 row fiber, based on:
      200GBASE-DR1 (DR1-2)
      400GBASE-DR2 (DR2-2)
      800GBASE-DR4 (DR4-2)
       1.6TBASE-DR8 (DR8-2)
  Use suggested mapping in issenhuth_3dj_02_2409

  Question for the CRG – should the annex be normative or
   informative?

Sept 2024        IEEE P802.3dj Task Force Mtg - IEEE 802.3 Sept 2024 Interim                                             Page 11

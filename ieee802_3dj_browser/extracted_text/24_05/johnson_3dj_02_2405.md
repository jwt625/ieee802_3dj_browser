# Optical fiber tables and chromatic dispersion specs

## Page 1

Optical fiber tables and
   chromatic dispersion specs

                         John Johnson, Broadcom

                        May 13, 2024





5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      1

## Page 2

Supporters

• Ryan Yu, Innolight                       • Earl Parsons, Commscope
• Jock Bovington, Cisco
• Peter Stassar, Huawei
• Xiang Liu, Huawei
• Mark Kimber, Semtech
• Liming Wang, Google
• Roberto Rodes, Coherent
• Frank Effenberger, Futurewei
• Chris Cole, Coherent
• Nobuhiko Kikuchi, Hitachi Ltd.
• Jose Castro, Panduit


5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      2

## Page 3

Introduction

• Within a PMD clause, there are several tables where chromatic dispersion (CD) specs
  occur:
     • Optical fiber and cable characteristics
     • Optical channel characteristics
     • Transmitter compliance channel specifications
• Because prior PMDs have consistently followed the worst case CD methodology of ITU-T
  G.652, the distinction between the purposes of these tables may not be clear.
• They do in fact serve different purposes, and as we move away from a default worst case
 CD methodology, the implied CD values in these three tables will diverge.
     • This new statistical CD methodology is referred to here generically as “CM2”, details of which will
      be proposed in separate contributions.
     • Some prior “CM2” contributions: parsons_3dj_01b_2403, rodes_3dj_01a_2403,
      castro_3dj_01a_2403, parsons_3dj_optx_01_240411
     • This contribution is not a CM2 proposal, and implementation details will depend on the final
      adopted model and how it is documented in the standard.
•  It’s worthwhile to review the purpose of each of these tables, and how the CD values in
  each are derived, so that they can be properly applied in the P802.3dj PMD clauses.




5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      3

## Page 4

Optical fiber tables

• Optical fiber and cable characteristics
     •  Lists the specification for the optical fiber cables that are used in the application
     • References external fiber and cabling standards, e.g. ITU-T G.652 and G.657
     • Think of this as a fiber cable procurement requirement for the end users
• Optical channel characteristics
     •  Lists the specifications for the optical channel, which is made up of one or more optical fiber
      cables with connectors between them
     • These specs were calculated by the 802.3 Task Forces based on analyses of external
      standards and other data on how optical channels for the specific application are constructed
     • Think of this as the range of optical channels over which the PMD link budget and TX/RX
       specifications are defined to work
• Transmitter compliance channel specifications
     •  Lists the specifications for optical fiber cables used to test transmitter compliance (TDECQ)
     • The CD specs are consistent with the CD methodology used for the optical channel
       characteristics, but are specific to the wavelengths of the transmitter implementation
     • Think of this as how transmitters must be tested in order to insure compliance over the
       optical channel requirements



5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      4

## Page 5

Example CD specs from Clause 151



               Table          Example       400GBASE-FR4        400GBASE-LR4-6


          Optical fiber and cable                  Worst case S0 and ZDW from G.652 and G.657                                   Table 151-14
               characteristics


                                              G.652 using worst case S0 and ZDW, calculated at worst            Fiber optic cabling
                                   Table 151-13   case TX wavelengths and worst case fiber length
         (channel) characteristics



         Transmitter compliance                 G.652 using worst case S0, ZDW and fiber length, in                                   Table 151-12
         channel specifications                   equations as a function of TX wavelength



              The same worst-case ITU-T G.652 CD methodology is used for all three tables.




5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      5

## Page 6

Optical fiber and cable characteristics





•  Clause 151.11 specifies fiber cables meeting G.652B/D and G.657A1/A2 satisfy the requirements of
   Table 151-14, with the exception of the attenuation specs, which are taken from ITU-T G.695 and
   ANSI/TIA 568-C-3.
•  The specs in this table have not been re-analyzed or otherwise re-interpreted by 802.3. They are
   simply reporting values from the external standards.





   5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      6

## Page 7

Optical channel characteristics





•  Table 151-13 uses the worst case S0 and ZDW given in Table 151-14, and calculates the worst case
   positive and negative dispersion using the worst case TX wavelengths given in Table 151-7 and
   footnote (b), and the worst case fiber length (operating distance).
•   In this table, 802.3 has analyzed available information on connector loss, optical return loss and PMD
    in order to define optical channel characteristics for those parameters that are specific to these
   PMDs. They are not copied from external standards.


  5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      7

## Page 8

Transmitter compliance channel specifications





•  Table 151-12 uses the worst case  ZDW and fiber length in the Sellmeier equation specified in                                           S0,
   G.652, and applies them to the implementation-specific wavelengths of the TX under test.
•  A TX need only be tested at the dispersion given by it’s own expected range of wavelengths, not the
   worst case wavelengths and dispersion shown in Table 151-7, to be considered compliant.




   5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      8

## Page 9

CD specs for 802.3dj


                         DRn, FR4-500, DRn-2
          Table                                      800GBASE-FR4            800GBASE-LR4
                          PMDs

    Optical fiber and cable                          Worst case S0 and ZDW from G.652 and G.657
        characteristics                                 (no different than previous PMD clauses)

                          G.652 using worst case S0 and   “CM2” with correlated S0 and   “CM2” with correlated S0 and
                   ZDW at worst case TX WL and   ZDW, at M=1, Q=tbd at worst   ZDW, at M=4, Q=tbd at worst       Optical channel
                                 fiber length                    case TX WL and fiber length     case TX WL and fiber length        characteristics



   Transmitter compliance
                                   Same methodology as above, but as a function of TX wavelength
    channel specifications

•  The tables for DRn, DRn-2 and FR4-500 PMDs use the traditional worst case CD methodology throughout.
•  FR4 and LR4 PMDs use the “CM2” statistical channel model(s), which will be described in an informative Annex of
   P802.3, rather than in an external fiber cable standard.
•  Even if CM2 is based on numerical computations, there needs to be a fitted equation describing the fiber cable
  CD(M,Q; λ) to be used for TX compliance testing.


     5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                      9

## Page 10

Clause 180 – 500m DRn PMDs

• For 500m PMDs, the CD is low enough that
  the worst case G.652 methodology can be
  used with little penalty
• Optical fiber and cable characteristics
     •  Cl. 180.7.1, Table 180-11. No changes necessary.
• Optical channel characteristics
     •  Cl. 180.7, Table 180-10. No changes necessary.
• Transmitter compliance channel
  specifications
     •  Cl. 180.8.5 references the TX compliance channel
      defined in 400GBASE-DR4 Cl. 121.8.5.2, Table
      121-11.
     • No changes necessary to the CD specs, but an
      exception is needed for the ORL of 200GBASE-
      DR1, which is 15.1dB. (johnson_3dj_01_2405)
• The tables in Clauses 181 and 182 are similar



5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                    10

## Page 11

Clause 183 – 800GBASE-FR4/LR4 PMDs

                                                                                                                        Table 183–xx• For FR4/LR4 PMDs, the CM2 statistical methodology must be
  used to minimize dispersion penalty
•  Optical fiber and cable characteristics
       •   Cl. 183.7.1 is TBD, but this can use the worst-case G.652 S0 and ZDW for
        the fiber cables as in the other PMD clauses.
       •  Comments #125-126 propose to copy text and Table 182-11 from Cl.
        182.7.1 as Cl. 183.7.1 and Table 183–xx. (Johnson_3dj_01_2405)
•  Optical channel characteristics
       •   Cl. 183.7, Table 183-9 has TBD CD limits, which will be replaced with
      CM2 values. For FR4: M = 1 and Q = TBD. For LR4: M = 4 and Q = TBD.
       •  Footnote (b) should read: “Using the statistical dispersion model
        described in Annex XXX with M = 1 and Q = TBD over the wavelength
        range 1264.5 nm to 1337.5 nm for 800GBASE-FR4, and M = 4 and Q =
       TBD over the wavelength range of 1294.53 nm to 1310.19 nm for
        800GBASE-LR4.”
•  Transmitter compliance channel specifications
       •   Cl. 183.8.5, Table 183-13 has TBD CD limits, which will be replaced with
      CM2 equations for CD vs. WL.
       •  Footnote (a) should read: “Using the statistical dispersion model
        described in Annex XXX, Equation XXX–X, with M = 1 and Q = TBD for
       800GBASE-FR4, and with M = 4 and Q = TBD for 800GBASE-LR4. The
         dispersion is measured for the wavelength of the transmitter …“
• The final language will depend on the adopted CM2 statistical
  model and how it’s documented in the informative annex.



   5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                    11

## Page 12

Conclusions

• The differences in purposes between the several tables that specify CD in PMD clauses
  have been clarified
     • Optical fiber and cable characteristics
     • Optical channel characteristics
     • Transmitter compliance channel specifications
• Optical fiber cable specs are not changing, so there is no change to these tables from the
  ITU-T G.652 worst case S0 and ZDW specs for any PMD.
• DRn, DRn-2 and FR4-500 PMDs have low enough CD that the ITU-T G.652 worst case                                                                                        S0
  and ZDW can continue to be used to specify the optical channel and TX compliance
  channel CD limits.
• The FR4 and LR4 PMDs have significant CD penalties, and will use the CM2 statistical
  methodology for the optical channel characteristics and TX compliance channel.
     • The optical channel and TX compliance channel CD specs will no longer align with the optical fiber
       cable specs.
     • An Annex describing the CM2 methodology and results will be created.
     • How the CM2 CD limits could be included in these tables and reference the new Annex was
       discussed.




5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                    12

## Page 13

Thank You


Backup slides





5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                    13

## Page 14

Clause 181 – 800GBASE-FR4-500 PMD

• For 500m PMDs, the CD is low enough that
  the worst case G.652 methodology can be
  used with little penalty
• Optical fiber and cable characteristics
     •  Cl. 181.7.1, Table 181-9. No changes necessary.
• Optical channel characteristics
     •  Cl. 181.7, Table 181-8. No changes necessary.
• Transmitter compliance channel
  specifications
     •  Cl. 181.8.5 references the TX compliance channel
      defined in 400GBASE-DR4 Cl. 121.8.5.2, Table
      121-11.
     • No changes necessary to the CD specs, but an
      exception is needed for the ORL of 400GBASE-
      FR4-500, which is 17.1dB.
      (johnson_3dj_01_2405)





5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                    14

## Page 15

Clause 182 – 2km DRn-2 PMDs

• For 2km DRn-2 PMDs, the CD is low enough
  that the worst case G.652 methodology can
 be used with little penalty
• Optical fiber and cable characteristics
     •  Cl. 182.7.1, Table 182-11. No changes necessary.
• Optical channel characteristics
     •  Cl. 182.7, Table 182-10. No changes necessary.
• Transmitter compliance channel
  specifications
     •  Cl. 182.8.5 references the TX compliance channel
      defined in 400GBASE-DR4 Cl. 121.8.5.2, Table
      121-11.
     • No changes necessary to the CD specs, but an
      exception is needed for the ORL of 200GBASE-
      FR1, which is 17.1dB. (johnson_3dj_01_2405)



5/13/2024                                  P802.3dj Task Force May 2024 Interim Meeting, johnson_3dj_02_2405                                    15

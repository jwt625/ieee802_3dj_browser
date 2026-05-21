# PHY/FEC Architecture considerations V2

## Page 1

PHY/FEC architecture
        considerations V2

                           Matt Brown, Huawei
                             Gary Nicholl, Cisco
              John D’Ambrosia, Futurewei, US Subsidiary of Huawei





2023/3/13                                                             IEEE 802.3dj Task Force                                                           1

## Page 2

Introduction


  • Consideration of PHY/FEC schemes from IEEE architecture
   perspective.
  • Exploration of impact of different FEC concatenation and
   segmentation choices.
  • First version presented at 802.3dj Optical Ad Hoc meeting on 22
   February 2023.
    https://www.ieee802.org/3/dj/public/adhoc/optics/0223_OPTX/brown_3dj_optx_adhoc_01a_230222.pdf





2023/3/13                                                             IEEE 802.3dj Task Force                                                           2

## Page 3

IEEE architecture terms





The physical layer is composed
of the Reconciliation Sublayer
(RS), optional MII Extender,
PHY, and MDI.
                                                                                                                                                                                       LayerPHY (physical layer device) and
physical layer are not the same
thing.                                                                                                                                                                                                                                                                                                    Physical
The MII extender is not part of
the PHY. As its name implies,
the MII Extender is a physical
extension of the MAC/RS.                                                                   error                                                                  error





       2023/3/13                                                             IEEE 802.3dj Task Force                                                           3

## Page 4

RS here means “Reconciliation    Ethernet Physical Layer View                   Sublayer”, not “Reed-Solomon”.

         MAC         MAC         MAC         MAC         MAC         MAC

             RS              RS              RS              RS              RS              RS

            MII                   MII           MII                   MII           MII                   MII
              MAC link                   MAC link                   MAC link

                                             MII Extender                        MII Extender      MII ExtenderLayer
                                               MII                                MII                   MII
                 PHY link                        PHY link                       PHY LinkPhysical


           PHY            PHY            PHY            PHY            PHY            PHY
          MDI           MDI           MDI           MDI           MDI           MDI


                Medium                      Medium                      Medium

   MAC link = path from MII below one MAC/RS to the MII below the other MAC/RS (i.e., MAC to MAC) – not IEEE term
    PHY link = path from MII above one PHY to the MII above the other PHY – not IEEE term
       If there are no MII Extenders then MAC link = PHY link (far left)

        2023/3/13                                                             IEEE 802.3dj Task Force                                                           4

## Page 5

MII Extender




                            MAC                   MAC
                                      RS                           RS
                                         MII                             MII
                                                             DTE XS
                                                                                AUI                                                  PMA
                                   AUI              2                                  DTE XS                         AUI
            1                                                                                                          with                            PMA                   PMA                                      Layer                                               with                                      AUI                          AUI
                            PMA                   PMA                                                                                                                                                                                                                     Extender
                                 PHY XS                      PHY XS                                                             Physical                                                                                             Extender                                         MII                             MII
                                     PCS                          PCS
                                                        ...                                         ...
                                   PHY                            PMD                   PMD
                                MDI                      MDI
                               Medium                    Medium



2023/3/13                                                             IEEE 802.3dj Task Force                                                           5

## Page 6

Ethernet PHY view





                            MAC/RS or MII                  MAC/RS or MII
                                    Extender                            Extender

                                              PHY link                                       MII                                 MII
                                   PCS                             PCS
                                                                       ...                                                             ...
                                                                                                            0, 1, or more optional AUIs,
                                                      ...                                              ...
                                                                                           other sublayers
                                PHY                         ...                                                             ...
                                      PMD link                           PMA                      PMA
                          PMD                     PMD
                               MDI                         MDI
                                           Medium


      PMD link = path from PMD at one end to PMD at the other end (i.e., no AUIs) – not IEEE term
        The PHY on each end of the PMD link is of the same Type: 1, 2, or 3 (see later slides)



2023/3/13                                                             IEEE 802.3dj Task Force                                                           6

## Page 7

PHY/FEC types



  •  Three PHY/FEC types are explored
  •  Type 1: single FEC spans multiple AUIs and the PMD link
       •  sometimes referred to as “end-to-end FEC”
  •  Type 2: outer FEC spans multiple AUIs and the PMD link (like Type 1), additional
     inner FEC spans PMD link
       •  sometimes referred to as “concatenated FEC”
  •  Type 3: FEC is dedicated to PMD link
       •  sometimes referred to as “segmented FEC”





2023/3/13                                                             IEEE 802.3dj Task Force                                                           7

## Page 8

Type 1 PHY/FEC

                               Optional MII extender with
                                 additional AUI(s) as required          A single FEC spans the PHY link (PCS to PCS) which may
                                                                 include up to four AUIs.
           MAC/RS         MAC/RS         MAC/RS                                      FEC corrects errors that are contributed by the PMD link
               MII               MII               MII
                                                      and the AUIs.
           MII Extender      MII Extender      MII Extender
                                PMD and Medium characteristics are defined with AUI               MII               MII               MII
                                                                   errors in mind.                                            PCS (FEC)
                                   PMA      BER trade off between the AUIs and the PMD link.
                            PCS (FEC)           AUI      More AUIs may be added above the PHY using the optional
PHY                     PMA         PMA                                                             MII Extender without affecting PHY performance.
           PCS (FEC)           AUI              AUI
                                      The following PHYs are Type 1 PHY/FEC:
          PMA         PMA         PMA
                                                                                                   all 200GBASE-R in 802.3, 802.3ck, 802.3db
          PMD         PMD         PMD                                                                                                   all 400GBASE-R in 802.3, 802.3ck, 802.3db
            MDI           MDI           MDI                                                                                                   all 800GBASE-R in 802.3df
          Medium        Medium        Medium

             Type 1 PHY with no     Type 1 PHY with one     Type 1 PHY with two
                   AUI                   AUI                   AUI





        2023/3/13                                                             IEEE 802.3dj Task Force                                                           8

## Page 9

Type 1 BER Specification Example


From IEEE Std 802.3-2022                                       •  200GBASE-DR4 is a typical Type 1 optical
                                                    PHY
                                                      •  For the PMD link:
                                                                    •  BER limited to 2.4E-4 (if random errors)
                                                                    •   FLR limited to 1.7E-12
                                                      •  For the PHY link:
                                                                    •   FLR is limited to 6.2E-11




                       BER requirement for whole
 BER requirement for the PMD   Physical Layer.
  only.


      2023/3/13                                                             IEEE 802.3dj Task Force                                                           9

## Page 10

Type 1 PHY/FEC


  • The intent of a Type 1 PHY/FEC is to provide minimum net latency,
   power, and complexity (gate count) due to FEC processing in the PHY
    link.
  • Pro:
      • Latency limited to a single FEC encode-decode pair.
  • Con:
      • PMD specifications must be tightened up to allow for errors introduced by
        AUI(s).





2023/3/13                                                             IEEE 802.3dj Task Force                                                          10

## Page 11

Type 2 PHY/FEC
                                 An outer FEC (FECO) spans the PHY link (PCS to PCS)                              Optional MII extender with
                                additional AUI(s) as required                          including up to four optional AUIs (like Type 1)
                                 An inner FEC (FECI) spans only the PMD link (PMD to PMD)
          MAC/RS         MAC/RS         MAC/RS     The PMA below FECI (PAMI) is different from the PMAs
              MII               MII               MII           above FECI.
          MII Extender      MII Extender      MII Extender     FECI corrects “most” errors contributed by the PMD link
              MII               MII               MII
                                         FECO corrects errors not corrected by FECI and error                                          PCS (FECO)
                                                              contributed by the AUIs
                                   PMA
                                     The combined effect of FECI and FECO results in the target                          PCS (FECO)          AUI
                      PMA         PMA           frame loss ratio (FLR) for the PHY.
PHY                            AUI             AUI                                             FECI and FECO defined in conjunction with each other.
          PCS (FECO)        PMA         PMA                                PMD and Medium characteristics defined with AUI errors in
                FECI                FECI                FECI                                                          mind.
            PMAI           PMAI           PMAI
                                     BER trade off between the AUIs and the PMD link.         PMD         PMD         PMD
           MDI           MDI           MDI      More AUIs may be added above the PHY using the MII
          Medium        Medium        Medium          Extender without affecting PHY performance.
            Type 2 PHY with no     Type 2 PHY with one     Type 2 PHY with two    This PHY/FEC type is new for 802.3.
                  AUI                   AUI                   AUI
      2023/3/13                                                             IEEE 802.3dj Task Force                                                          11

## Page 12

Type 2 PHY/FEC

  • The intent of a Type 2 PHY/FEC is to provide a compromise with better
   performance than Type 1 and lower net latency, power, and complexity (gate
   count) than Type 3 for the PHY Link.
  • Pros:
      • Provides extra FEC processing (allows for higher pre-FEC BER) for the PMD Link compared
        with smaller increment in latency, power, and complexity compared with Type 3.
      • Can permit higher AUI BER than Type 1.
      • Higher signaling rate due to enhanced FEC limited to just the PMD link and does not affect
        the AUI links.
      • Allows inner code to be collocated with the PMA/PMD so that soft decoding is an option.
  • Cons:
      • For the same FEC encoding, PMD specifications must be tighter (compared to Type 3) to
        allow for errors introduced by AUI(s).
      • Careful consideration of combined effect of inner and outer FECs is required.

2023/3/13                                                             IEEE 802.3dj Task Force                                                          12

## Page 13

Type 3 PHY/FEC

                               An FEC spans the PHY link (PCS to PCS) with no AUIs in
                                                                either PHY.
           MAC/RS                                         If one or more AUIs are required at either end, then an MII
               MII
                                  MII extender if any                       Extender is always required.
           MII Extender
                                     AUI(s) required               The FEC corrects errors contributed ONLY by the PMD link.               MII
           PCS (FEC)                       The FEC may take many forms, e.g., RS only, RS +
PHY         PMA                                 Hamming/BCH (like Type 2), oFEC, etc.
          PMD                         FEC may be defined independently of other encoding
            MDI                                                               sublayers.
          Medium
                              PMD and Medium characteristics defined independent of
                Type 3 PHY
            no AUI permitted or                                 AUI characteristics.
                 supported
                              No trade off between the AUIs and the PMD link is required.
                                    The following PHY is a Type 3 PHY/FEC:
                                                          400GBASE-ZR in 802.3cw





   2023/3/13                                                             IEEE 802.3dj Task Force                                                          13

## Page 14

Type 3 PHY/FEC



  • The intent of Type 3 PHY/FEC is that the PMD FEC is optimized for
   and dedicated to the PMD link.
  • Pros:
        • Errors created by AUI(s) are isolated from PMD link.
        • No interaction with other encoding sublayers.
        • A higher signaling rate (if needed) of enhanced FEC limited to just the PMD
        link and does not affect the AUI links.
  • Cons:
        • Extra latency, power, complexity (gates) due to FEC processing (compared to
      Type 1 and Type 2) due to 3 FEC segments (3 encoders/decoders) to support
      AUIs at both ends.


2023/3/13                                                             IEEE 802.3dj Task Force                                                          14

## Page 15

Conclusion


   •  Three unique PHY/FEC types are explored.
   •  Each type has a set of advantages and disadvantages and uniquely
     impacts how the PMD and medium are specified.
   •  Use of terms like “end-to-end” and “segmented” to describe these
     schemes are ambiguous.





2023/3/13                                                             IEEE 802.3dj Task Force                                                          15

## Page 16

Appendix





2023/3/13                                                             IEEE 802.3dj Task Force                                                          16

## Page 17

Thanks





2023/3/13                                                             IEEE 802.3dj Task Force                                                          17

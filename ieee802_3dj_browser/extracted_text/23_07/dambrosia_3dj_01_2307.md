# The State of Link Budgeting

## Page 1

The State of Link Budgeting

IEEE 802.3dj Task Force
IEEE 802 July 2023 Plenary





 John D’Ambrosia,
 Futurewei, U.S. Subsidiary of Huawei

## Page 2

My Role as Chair

 Per the IEEE 802.3 Ethernet WG Operations Manual
 (http://www.ieee802.org/3/rules/P802_3_rules.pdf)
    – The operation of the TF has to be balanced between democratic procedures that
        reflect the desires of the TF members and the TF Chair's responsibility to produce
      a draft standard, recommended practice, or guideline in a reasonable amount of
      time for review and approval by the WG. Robert's Rules of Order shall be used in
      combination with these operating rules to achieve this balance.
    – The full responsibilities of the chair are specified in 3.4.3 Task Force Chair’s
        Responsibilities.





July 2023         IEEE P802.3dj Task Force                                                                             Page 2

## Page 3

Introduction
  Work is underway within the Electrical Track to determine BER
  budgeting
   – Potential AUI implementations
       Within PHY – C2M
       Within PHY – C2C
       Within xMII Extender
   – General discussion has focused on 200Gb/s / lane
   – 100 Gb/s/lane budgeting set by 802.3ck and leveraged by
     802.3df
   Participants within the Optical Track need a target PMD number
   for baseline development and evaluation



July 2023         IEEE P802.3dj Task Force                                                                             Page 3

## Page 4

Simple Budget Overview Review


M  P                                                                      P M          AUIC2C            AUIC2M                                          AUIC2M             AUIC2C
A C           IC          Module             Module           IC         C A
C S                                                              S C

          BERC2C           BERC2M                                        BERC2M           BERC2C

                    BERHost                             BERModule                             BERHost

                                           BERM2M < 10-13

   •  The model above was provided for illustrative purposes to enable discussion
         •   “BER” is loosely used to represent “random BER” and recognize there is
       much discussion on that topic
         •   Refinement probably necessary
   •  No formal budget model / approach has been adopted


   July 2023         IEEE P802.3dj Task Force                                                                             Page 4

## Page 5

Status
AUI channel measurements / reporting have been provided on application basis –
 – C2C (Medium Loss / High Loss)
 – C2M (Medium Loss / High Loss)
 – NPO (type of C2M)
 – OBO (type of C2M)
No decision or straw poll has been made regarding the types of AUIs
 – By Loss?
 – By BER?
 – Just one type of C2C AUI and one type of C2M AUI?
Relevant decisions to date
 – 100G based AUIs BER budget determined by 802.3ck and leveraged by 802.3df
 – Motion #8 May 2023 Interim
        Move to adopt a DER0 value of 2.67e-5 (equivalent to measured BER of 4e-5 with precoding ON) as the total
         allocation for higher-loss AUIs within a PHY (BER division between C2C and C2M as well as the measurement
       method to be determined later)

 July 2023         IEEE P802.3dj Task Force                                                                             Page 5

## Page 6

Development of AUIs for IEEE P802.3dj


Interface    Options                                            • Any combination of these two
                                                  types of AUIs is currentlyAUI C2C          • None
                                                     permissible within a BASE-R                      • C2C – 100G per lane
                                          PHY
                      • C2C – 200 G per lane / med loss
                                                                           •  All combinations will need to                      • C2C – 200 G per lane / high loss
                                             be analyzed to determineAUI C2M          • None                                              worse cast BER MODULE
                      • C2M – 100G per lane
                                                                           • AUIs are optional, therefore a                      • C2M – 200 G per lane / med loss
                                                  BERAUI for when no AUIs are
                      • C2M – 200 G per lane / high loss                                                  present must be identified





     July 2023         IEEE P802.3dj Task Force                                                                             Page 6

## Page 7

Potential Scenarios for 802.3dj to Support
 Config      C2C                C2M              100G / Lane   200G / Lane     800G /
                                                  PMDs        PMDs        lane PMDs
    1           None                       None
    2                                 100G per lane
    3                               200 G per lane / med loss
    4                               200 G per lane / high loss
    5       100G per lane                    None
    6                                 100G per lane
    7                               200 G per lane / med loss
    8                               200 G per lane / high loss
    9       200 G per lane /                   None
             med loss    10                                 100G per lane
    11                              200 G per lane / med loss
    12                              200 G per lane / high loss
    13      200 G per lane /                   None
                  high loss
    14                                 100G per lane
    15                              200 G per lane / med loss
    16                              200 G per lane / high loss

Effects of “FEC bypass” need to be considered if adopted

       July 2023         IEEE P802.3dj Task Force                                                                             Page 7

## Page 8

Summary of the Current State

   AUI development needs to consider various configurations of
   – Optional 100Gb/s-based and or 200 Gb/s based AUIs
   – 100 Gb/s, 200 Gb/s, and 800 Gb/s per lane based optical PHYs

   Decisions may impact
   – Backwards compatibility support
   – Interoperability
   – Broad Market Potential

   There are potentially 256 [16 x 16] different configurations that could
   require analysis
   – The final number to be analyzed will be determined by decisions yet to
     be made

   The target BER that optical PMDs must support needs to be identified to
   enable optical baseline development & evaluation

  Remember project timeline!

July 2023         IEEE P802.3dj Task Force                                                                             Page 8

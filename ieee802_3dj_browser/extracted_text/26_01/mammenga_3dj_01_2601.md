# MTF OSFP 1.6T Connector #1 Full Crosstalk Data and Remeasured Through

## Page 1

MTF OSFP 1.6T Connector #1
                  Full Crosstalk Data
             and
             Remeasured Through





                        Kevin Mammenga
                         Wilder Technologies




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                             1

## Page 2

Intent

▪The purpose of this presentation is to share the remeasured data of
 the mated test fixture that uses connector #1 previously shown in
 mammenga_3dj_adhoc_01_25121. An additional purpose is to share
 a full set of crosstalk data for this specific mated test fixture.





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  2

## Page 3

Only Wilder Technologies  Mated Test Fixture (MTF) Through Setup
                                                                                                          test fixtures are used.





VNA Information:                                           OSFP 1.6T MTF using Connector #1
                                                        1.00 mm                          1.00 mm
Keysight 110 GHz VNA using Port                                                  RF Conn                       RF Conn
                                       Port 1   HCBP                   MCB             MCBP    Port 2Extenders, 1.00 mm cable
                                                      HCB
(300 mm)
                                       Port 3   HCBN                                  MCBN   Port 4IFBW = 1 kHz
                                                   X16                       X16Frequency Start: 10 MHz
                                                                        Diff Pairs                           Diff PairsFrequency Stop: 110 GHz
Frequency Step: 10 MHz





                                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

MTF Files in Data Package


   MTF using Connector #1
   QTY 16 MTF files measured to 110 GHz
   QTY 16 MTF files truncated to 67 GHz


        OSFP1p6T_Mated_File_HCB-WT32954_MCB-OCONN1_RX1.s4p



                                                                               4-port    Form Factor     Config    HCB Name     MCB Name    Diff Pair
                                                                         touchstone
                                                                        format

                                                                                           All touchstone files are not
                                                                     renormalized and remain at
                                                          50-ohm port impedance.   File Header

                                                                                           All plots are renormalized to
                                                               46.25-ohm port impedance.



                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

Characterization Files in Data Package



                 OSFP 1.6T HCB                                        OSFP 1.6T MCB
QTY 16 1x Through Characterization File, HCB from MTF Conn #1       QTY 1 1x Through Characterization File


                                                                       2x Through MCB Coupon
      Measurement             Open-Circuit
            Point                  End                                                                            P2                                                          P1
                                                                            P4                                                          P3
        P1                         P2                   HCB                                                                                1x Split        P3                         P4
                                                                    (MDI, MDI Pads, and vias are not included)

      The 1x through characterization files are extracted               The 1x through characterization file is
      from the exact HCB used in the mated                             extracted from a 2x through MCB coupon
      measurement. 1x throughs are generated from the               measurement. It is not extracted from
       open-circuit measurement of each differential pair.                the exact MCB in the MTF measurement,
      The edge card fingers are included.                              but it is a representation of it.

 Average Differential Insertion Loss (53.125 GHz) = 3.59 dB                Differential Insertion Loss (53.125 GHz) = 2.64 dB


                                                  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  5

## Page 6

110 GHz data is truncated for specification
                                                                                                                           comparison and calculation. Full 110 GHz data
                                                                                                                                                    available in data package.   Test Fixture ILdd
                                                                       Limits from IEEE P802.3dj  /D2.3


                 MCB with connector ILdd                                         HCB ILdd





 *MCB with connector ILdd,
calculated by subtracting HCB
     ILdd from MTF ILdd



                                                      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  6

## Page 7

110 GHz data is truncated for specification
                                                                                                                  comparison and calculation. Full 110 GHz data
                                                                                                                                          available in data package.Mated Test Fixture (MTF) ILdd
                                                                  Limits from IEEE P802.3dj  /D2.3





                                                                Average Values
                                                         @53.125 GHz, 7.39 dB, Range = 0.91 dB
                                               @58 GHz, 8.29 dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  7

## Page 8

MTF ERL and FOMILD


          MTF with Connector #1

                                                 ERL Pass:                For columns
                                               >=9 dB                 labeled with tfx.
                                                                                                   tfx = 0.15 ns
                                                 ERL tfx Pass:              instead of 0 s
                                                   >=10.3 dB

                                            FOMILD Pass:
                                                   <=0.15 dB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  8

## Page 9

MTF ILdc and RLdc





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  9

## Page 10

MTF RLcc





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 11

MTF Crosstalk Setup


                                                  OSFP 1.6T MTF using Connector #1
VNA Information:                                                                              X8                                                X8
                                                                              Signal Flow         Diff Pairs                                                                 Diff Pairs
Keysight 110 GHz VNA using Port
                                      1.00 mm    TXout                                               TXin                                                                                                      1.00 mmExtenders, 1.00 mm cable                                  RF Conn               HCB    MCB                                                                                           RF Conn(300 mm)                                                RXin                                                                                                          RXout
IFBW = 1 kHz                                                X8                            X8
                                                                             Signal FlowFrequency Start: 10 MHz                                                                 Diff Pairs                                Diff Pairs
Frequency Stop: 110 GHz
                                  NEXT Measurements:                       FEXT Measurements:Frequency Step: 10 MHz
                                         Aggressor       Victim                       Aggressor     Victim
                                   Ports   TXMCB  →    RXMCB    Ports      Ports    RXHCB  →   RXMCB    Ports
                             1 & 3   RXHCB  →     TXHCB   2 & 4     1 & 3    TXMCB  →   TXHCB    2 & 4

QTY 112 FEXT, QTY 128 NEXT Files                                                          Termination:
                                                                              The Victim and AggressorFile Name Example:  HCB_vic_TX1_MCB_aggr_TX2_FEXT.s4p
                                                                                                       Differential Pairs, 1.00 mm
  TX1 on HCB is Victim     TX2 on MCB is Aggressor    4-port touchstone format           Nearest Neighbors, 1.85 mm



                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 11

## Page 12

Multiple Disturber, ICN, and Impedance Calculations



                Equations below from the IEEE 802.3 specification 92-44 through 92-48, 178A1.3


Multiple Disturber Crosstalk Equations (92-42, 92-43):            ICN Equations (92-44, 92-46):

• 𝑀𝐷𝑁𝐸𝑋𝑇𝑙𝑜𝑠𝑠𝑓= −10𝑙𝑜𝑔10(σ𝑖=0𝑖=7 10−𝑁𝐿𝑖(𝑓)/10)
• 𝑀𝐷𝐹𝐸𝑋𝑇𝑙𝑜𝑠𝑠𝑓= −10𝑙𝑜𝑔10(σ𝑖=0𝑖=6 10−𝑁𝐿𝑖(𝑓)/10)




                                                                        𝑓𝑠𝑡𝑎𝑟𝑡= 50 𝑀𝐻𝑧
Reference Impedance Transform Equation (178A-4):
                                                                    𝑓𝑠𝑡𝑜𝑝= 67 𝐺𝐻𝑧

   𝑆= 𝐴−1(𝑆(𝑚) −𝜌)(𝐼−𝜌𝑆(𝑚))−1𝐴





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 12

## Page 13

Multiple Disturber Plotted Data





                           67 GHz                                            67 GHz
                             Spec Limit                                             Spec Limit





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 13

## Page 14

ICN Table TX




                                                                      ICN FEXT Pass:
                                                                   <= 4.2 mV
                                                                     Margin = 0.89 mV

                                                                      ICN NEXT Pass:
                                                                   <= 1.5 mV
                                                                     Margin = 0.43 mV



                                                                     Worst case crosstalk noise is
                                                                                 highlighted in yellow.





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 14

## Page 15

ICN Table RX




                                                                      ICN FEXT Pass:
                                                                   <= 4.2 mV
                                                                     Margin = 0.75 mV

                                                                      ICN NEXT Pass:
                                                                   <= 1.5 mV
                                                                     Margin = 0.27 mV



                                                                     Worst case crosstalk noise is
                                                                                 highlighted in yellow.





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 15

## Page 16

Questions





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 16

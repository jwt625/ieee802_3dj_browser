# Converging on ICN values for Mated compliance Test Fixtures in 802.3dj Annex 179B

## Page 1

Converging on ICN values for
                       Mated compliance Test
                              Fixtures in 802.3dj Annex 179B


                                                Draft D1p3 Comment # 454





                                              Kevin Mammenga, Ray Schmelzer, Steve Sekel
                                              Wilder Technologies



January 2025                                 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                             1

## Page 2

Supporters

▪Sam Kocsis, Amphenol
▪John Calvin, Keysight





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  2

## Page 3

Intent

▪Present measured data and contribute data set for establishing ICN values
▪ICN is dominated by the module connector
   oVariance in coupling within module connector is controlled by connector vendor
▪Not attempting to set ICN limit values in this contribution
   oReviewed and Support contribution by Sam Kocsis proposing ICN limit values





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  3

## Page 4

Notes & Caveats

▪Measurements made from ‘pre-compliance’ HCB & MCB
   oPre-compliance until Standard is published
▪HCB & MCB are prototype fixtures
   oKnown issues to be resolved in next turn
▪Module connector – prototype second generation 1.6T OSFP





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  4

## Page 5

VNA Setup and Terminations

▪IF Bandwidth: 1 kHz
▪Power: -10 dBm
▪Frequency Start: 10 MHz
▪Frequency Stop: 110 GHz
▪Frequency Step: 10 MHz
▪1.00 mm terminators are on aggressor and victim differential pairs.
▪1.85 mm terminators and 1.85 mm to 1.00 mm adapters on nearest
 neighbors relative to both the connector and test fixtures.





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  5

## Page 6

Measurement Set





                                            Signal Flow                         TXin

                                                                                           TXout
                       MCB       HCB
                                                                                          RXin

                        RXout                                            Signal Flow



            NEXT Measurements:                           FEXT Measurements:
              Aggressor       Victim                            Aggressor     Victim
             TXMCB  →    RXMCB                            RXHCB  →   RXMCB
              RXHCB  →     TXHCB                           TXMCB  →   TXHCB





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  6

## Page 7

Multiple Disturber and ICN Calculations



                Equations below from the IEEE 802.3 specification 92-44 through 92-48

• 𝑀𝐷𝑁𝐸𝑋𝑇𝑙𝑜𝑠𝑠𝑓= −10𝑙𝑜𝑔10(σ𝑖=0𝑖=7 10−𝑁𝐿𝑖(𝑓)/10)


• 𝑀𝐷𝐹𝐸𝑋𝑇𝑙𝑜𝑠𝑠𝑓= −10𝑙𝑜𝑔10(σ𝑖=0𝑖=6 10−𝑁𝐿𝑖(𝑓)/10)


                                                                      𝑓𝑠𝑡𝑎𝑟𝑡= 50 𝑀𝐻𝑧
                                                                  𝑓𝑠𝑡𝑜𝑝= 67 𝐺𝐻𝑧




                                                                    • 𝜎𝑥→  𝜎𝑛𝑥2 + 𝜎𝑓𝑥2





                                                    IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  7

## Page 8

Multiple Disturber Plotted Data





RX7 victim TX8 aggressor pair and RX8 victim TX7 aggressor pair have a known issue that affects the crosstalk. Disregard the
associated MDNEXT for those victims.


                                                     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                  9

## Page 9

ICN Table TX





                                                                                        Worst case crosstalk noise is highlighted in
                                                                                                          yellow.





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 10

## Page 10

ICN Table RX





                                                                                        Worst case crosstalk noise is highlighted in
                                                                                                          yellow.



                                                                                  RX7 victim TX8 aggressor pair and RX8
                                                                                                        victim TX7 aggressor pair have a known
                                                                                                         issue that affects the crosstalk. Disregard
                                                                                                these specific measurements, the
                                                                                                     associated RX MDNEXT, and the total ICN
                                                                                                              for those victims.


                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 11

## Page 11

Conclusion

▪Measured , presented and contributed crosstalk data from prototype
 HCB/MCB set with 2nd gen. OSFP connector
▪ICN limit value for should account for module connector production
  variances
▪Task force members affiliated with module connector vendors are
 presenting contributions recommending MTF ICN limit
   oBased on data available at the time, I support contribution by Sam Kocsis,
     Amphenol, suggesting ICN limit





                                            IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                 12

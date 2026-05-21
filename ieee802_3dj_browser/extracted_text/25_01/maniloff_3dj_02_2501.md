# 802.3dj 800GBASE-LR1 Optical Parameter updates

## Page 1

802.3dj 800GBASE-LR1 Optical Parameter updates

Addressing D1.3 comments 397, 398, 399



Eric Maniloff – Ciena



IEEE P802.3dj




January 2025, Phoenix AZ





                                                                                                                 IEEE 802.3dj

## Page 2

Comment addressed





                                                                                                                                                                                                          2
                                                                                                        IEEE P802.3dj

## Page 3

Overview



•  D1.3 had one remaining TBD to be addressed


•  Two other parameters’ values have new proposed values



•  Note: Updates are included intending to allow interop between IEEE 800GBASE-LR1 and OIF 800LR





                                                                   •





                                                                                                                                                                                                          3
                                                                                                        IEEE P802.3dj

## Page 4

Tx Frequency Slew Rate



•  802.3dj has a specification for the laser slew rate prior to acquisition, but not post acquisition





•  Prior to acquisition, fast tuning is required to ensure fast acquisition (~1-2 seconds timeframe)


•  Post acquisition, frequency changes will be gradual, and fast frequency ramps are not required


• A Post acquisition slew rate of 1GHz/s is sufficient for in-service tracking





                                                                                                                                                                                                          4
                                                                                                        IEEE P802.3dj

## Page 5

Transmitter OSNR



• A transmitter OSNR of 35 dB/12.5GHz was included in the optical specifications to allow
   potential interop between specifications defined around both Amplified and Unamplified
   transmitters


• No optically amplified specification is currently included for 800GBASE-LR1


•  The 35 dB/12.5GHz Tx OSNR specification results in 0.6 to 0.8 dB SNR penalty, depending on
   the Tx implementation assumptions


•  Changing the Tx OSNR to 40 dB/12.5GHz reduces the penalty to ~0.2dB SNR





                                                                                                                                                                                                          5
                                                                                                        IEEE P802.3dj

## Page 6

Rx Damage threshold



•  OIF 800LR is specifying an 8dB loss budget, to allow additional losses for optical circuit
  switching


•  To align Rx specifications, OIF has a higher minimum Tx optical power, and specifies -4 dBm as
   the Maximum Tx power
      •  In D1.3 800GBASE-LR1 specifies -4 dBm as the Damage threshold


•  To align these specs, 800GBASE-LR1 should increase the damage threshold to -2 dBm





                                                                                                                                                                                                          6
                                                                                                        IEEE P802.3dj

## Page 7

Summary



•  The following updates are provided for Clause 185:
      • A value for the Post acquisition slew rate
      •  Updated values for the Tx OSNR and the Receiver Damage Threshold





                                                                                                                                                                                                          7
                                                                                                        IEEE P802.3dj

## Page 8

Thanks!





                                                                                                                                                                                                       8
                                                                                                     IEEE P802.3dj

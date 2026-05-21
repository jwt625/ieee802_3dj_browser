# 800G Delay Measurement

## Page 1

800G Delay Measurement


     Mike Sluyski – Cisco Systems Inc.

     January 21, 2025



     sluyski_802_3dj_01_2501





     1





-

## Page 2

Measurement methodology





     2





-

## Page 3

DELPHI PLUGGABLES EVALUATION CARD

                                 DELPHI PLUGGABLES MAIN SLED

                                                                                           0295 HOST SLED





                                                                                           FPGA


                                                                                                                                                                              META
                                                                                                                                                       PWR



                                                                                                                              UUT
                                                                                                             PWR



                                                                                                                                                                                            I/O CARD
                                                                                                                    HOST CONNECTOR





                                                                                                                                                                                  UUT/
                                                                                                                                                 UUT            DDR4           DR4/
                               META                                                                         800G             400G          DR8
                                                                                                                                                                          800G


                                                                                       UUT: QSFP-DD/OSFP/CFP2
                                                                               PCO: DR4/DR8
     3





-

## Page 4

Full end-to-end delay 800GAUI-8-L with Optical loopback

    • DP08QSDD form factor

    • Host Interface 800GAUI-8-L-C2M (SNIA SFF-8024 Host I/F = 0x52)

    • Media Interface 800ER1 Power Class A (0dBm); SNIA SFF-8024 (800ZR-A
     (0x01), 150 GHz DWDM, Tx Output Range A )

    • AM Terminate/Re-Generate





                 800G_16QAM_ETH_E1

                   AM_Terminate

                  800G_KP4_PAM4                      100       3674.00     3681.28       3689.00                          8                                     15.0

    • When AM location preservation mode was enabled w/c delay measurement
     (CTEL) was well within Timing Class C.

     4





-

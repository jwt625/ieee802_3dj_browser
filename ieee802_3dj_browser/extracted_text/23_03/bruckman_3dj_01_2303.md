# End-to-end FEC for 200G per lane applications in Data Center

## Page 1

End-to-end FEC for 200G per
lane applications in Data Center

   Leon Bruckman, Yuchun LU, Yan ZHUANG - Huawei Technologies

                      IEEE P802.3dj Task Force
                       March 2023

## Page 2

Requirements for Data Center applications

 • For high density switches, the 800G module power dissipation should
  be ~16 W (yin_3df_01b_2207.pdf).
 • Low latency for AI/HPC applications in datacenter as stated in
  yin_3df_01b_2207.pdf and zhuang_nea_01_220622.pdf. “FEC
  flexibility is needed to accommodate different PMDs (requirement)”.
 • “Short” links cover a large portion of data center networks links (e.g.
 79% up to 500m in stone_b400g_01_210503.pdf).

## Page 3

Applications where End-to-End FEC is needed (NPO/CPO/Linear)

           A                               B

                                          Copper cables                       Connector                                       ConnectorASIC   FEC                                                                                                       FEC  ASIC                                      up to at least 1.0 meter                              SerDes                                                                                                                                                                SerDes





                  NPO/CPO                  Parallel Fibers         NPO/CPOASIC   FEC                                                                                          FEC  ASIC                            /Linear             up to at least 500 m             /Linear                              SerDes                                                                                                                                                                SerDes



                                     Laser
                                                                                                              • There is no logical processing
           TX      Driver       Modulator              PD        TIA         RX        component between point A and                           SerDes                                                                                                                                                                SerDes
                            EAM or MZI                                                B. End-to-end FEC is mandatory.


                                     Laser


           TX                  Modulator              PD        TIA         RX                           SerDes                                                                                                                                                                SerDes
                            EAM or MZI

## Page 4

Applications where End-to-End FEC is needed (Copper/ACC)
           A                               B

                                          Copper cables                       Connector                                       ConnectorASIC   FEC                                                                                                       FEC  ASIC                                      up to at least 1.0 meter                              SerDes                                                                                                                                                                SerDes





                                          Copper cables                  ACC                                ACCASIC   FEC                                                                                                       FEC  ASIC                                      up to at least 1.0 meter                              SerDes                                                                                                                                                                SerDes

                                             Bit-transparent CDR

                                                                                                          • There is no logical processing
                          SerDes      SerDes                     SerDes      SerDes               component between point A and B.           TX                                                     RX                    RX (VSR)    TX (LR)                RX (LR)    TX (VSR)                           SerDes                                                                                                                                                                SerDes        End-to-end FEC is mandatory.





           TX              Driver                                     Driver            RX                           SerDes                                                                                                                                                                SerDes

## Page 5

Applications where End-to-end FEC is optimal (DR)

           A                                                     B

                                                                                    Parallel Fibers                     Module                                                                                 ModuleASIC   FEC                                                                                                                                                      FEC  ASIC                                                            up to at least 500 m                              SerDes                                                                                                                                                                                                                                                              SerDes


                                                                                                            Bit-transparent CDR
                        Bit-transparent CDR                     Laser

     Digital    TX        SerDes      SerDes       Driver       Modulator         PD     TIA           SerDes      SerDes       RX                    RX (VSR)    TX (LR)                                                   RX (LR)    TX (VSR)Pluggable       SerDes                                                                                                                                                                                                                                                             SerDes
                                                EAM or MZI


                                                               Laser

   Analog
pluggable    TX                                    Driver       Modulator         PD     TIA                            RX                           SerDes                                                                                                                                                                                                                                                             SerDes
                                                EAM or MZI

     • We presented simulations and experiments using a EML device for 200G/L PAM4 transmission for DR applications
      (li_3dj_01a_230206), in which signaling rate of 106.25GBd could be viable for 200G/L parallel fiber and could
      leverage existing 100G/lane KP4 FEC.
     • FEC processing inside the CDR is sensitive to latency and low-power consumption requirements.

## Page 6

Discussion about end-to-end FEC for DR applications

• The contributions about using end-to-end RS(544, 514) FEC for DR
  applications. simms_3df_01_221005 , welch_3df_01a_221011 ,
 ingham_3df_01_221011, li_3dj_01a_230206.

• lu_3df_01b_220215, lu_3df_logic_220425, lu_3df_01a_2211 illustrates
 why end-to-end FEC architecture is always the best choice that we should
  pursue.





November 2022                                    YUCHUN LU                                                         6

## Page 7

Summary

• End-to-end FEC is optimal for short links (DR) since it provides low latency
 and low power consumption.
     • End-to-end FEC is needed for 200G per lane CPO/NPO/Linear/Copper/ACC links.
• End-to-end FEC can be achieved in short links (DR)
• Suggest End-to-End FEC for DR reaches while for difficult channels
 concatenated FEC can be used.





November 2022                                    YUCHUN LU                                                         7

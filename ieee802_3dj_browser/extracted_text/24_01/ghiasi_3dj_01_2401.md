# Benefit of Pre-Coder for Optical Links

## Page 1

Benefit of Pre-Coder for Optical Links


                  Ali Ghiasi – Ghiasi Quantum/Marvell
                 Matt Brown – Alphawave
               Vasu Parthasarathy – Broadcom
                  Roberto Rodes – Coherent
                      Chris Cole – Quintessent
                  Mike Dudek – Marvell
                Whay Lee – Marvell



                     IEEE 802.3dj Task Force
                         Interim Meeting
                             St. Petersburg, FL


                       January 22, 2023

## Page 2

List of Supporters (to be
  List of Contributors
                                  confirmed again)

Matt Brown – Alphawave                 David Cassan – Alphawave
Adam Healey – Broadcom                                    Henry Wong – Alphawave
Vasu Parthasarathy – Broadcom                                    Ulf Parkholm - Ericsson
Adee Ran – Cisco                                         Cedric Lam – Google
Roberto Rodes – Coherent
                                      Xiang Zhou – Google
Ulf Parkholm - Ericsson
                                     Arash Farhoodfar – Marvell
Ali Ghiasi – Ghiasi Quantum/ Marvell
                                      Lenin Patra – MarvellKent Lusted – Intel
                                Drew Guckenberger – MaxlinearMike Dudek – Marvell
                                          Sridhar Ramesh – MaxlinearWhay Lee – Marvell
                                      Frank Chang – Source Photonics.Chris Cole – Quintessent
Frank Chang – Source Photonics



Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            2

## Page 3

Overview


Evolution of optical link training proposal
Beneficial parameters to adjust on optical link
Background on Ethernet link training
Why pre-coder control is need for 200G optics
Proposed optics pre-coder control
Reuse clause 162 DME pages
Reuse clause 136 state diagram
Summary.





Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            3

## Page 4

Evolution of Optics Link Training Proposal

Initial optics link training proposal in Sept-23 interim added Auto-neg like feature into link training
   exchange
   – “Extending Link Configuration and Training to Optics” ghiasi_3dj_01a_2309
   – Combining AN and LT reduces the process steps but scheme wouldn’t be scalable and deviates from
      CL73 (AN) and CL136/162(LT)
During Nov-23 plenary meeting optics LT improved by separating AN from LT
   – “Thoughts on optical automatic link configuration” brown_3dj_01_2311 defines AN by leveraging and
       extending CL73 to optics
   –  “Benefits of Transmitter Adaptation for Optical Links” ghiasi_3dj_01_2311 defines LT by leveraging
      CL136/162 by creating an additive set of presets ( pre-emphasis, CD preset, and compression) to
       optimize the link
            •  Deviation from CL136/162 without getting the full benefit of link training
This proposal Jan-2024 align the optics pre-coder control with CL136/162 and leveraging 15+ years
   of knowhow
   – Proposal is to define only pre-coder on/off capability per method of CL136/162.




Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            4

## Page 5

Beneficial Parameters to Tune on Optical Links


Pre-coder on/off based on receiver feedback – topic of this proposal


Other beneficial parameters to set or adjust on optical link
   – Preset
   – Adjusting transmit FFE (pre-emphasis)
   – OMA control
   – MZM compression
   – EA modulators asymmetrical compression
   – CD penalty on links > 2km on outer wavelengths L0 and L3.





 Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            5

## Page 6

Background on AN and Link Training

 For proposed optics AN, see Brown_3dj_01_2311
 Optics pre-coder control leverages 802.3 CL 136/162 LT
     – CL136/162 Control/status fields are transmitted with DME (Differential Manchester Encoding) at 1/8 the
        Baudrate followed by PRBS13Q as PAM4 training pattern
               • FECo DME control/status operates at 1/8 of 106.25 GBd (13.28 GBd) with training pattern at full rate
               •  FECi DME control/status operates at 1/8 of 113.4375 GBd (14.18 GBd) with training pattern at full rate.


                                      Expanded CL136 LT Frame Supporting PAM4




Original KR CL72 LT Frame
                                                                         Host A   LT   KR/CR Links    LT   Host B                                                                    Page 1
                                                                                             Management         LT loop                                                                                                                             Management

                                                                    Page 2





      Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            6

## Page 7

Leveraging CL136 Link Training for Optics Pre-Coder Control

Training frame structure based on 136.8.11.1
Training pattern and training PRBS pattern based on 136.8.11.1.3
Control field structure and status field structure generally follows 162.8.11 with the
   difference captured in this contribution
   –  If 802.3dj modifies KR/CR PMD control then will follow those changes when possible.





Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            7

## Page 8

Pre-coder Control for Optical PMDs

Pre-coder on/off is necessary for all DJ optical PMDs
   – Largely due to severe BW limitation from TIA-VGA-ADC cascaded bandwidths requiring the DFE/MLSE
       to work very hard
   – TDECQ is measured with BW=Baudrate (53.125 GHz FECo/56.72 GHz FECi) and pre-emphasis adjusted
      on that basis
   –  Initial 200G optics front end TIA-VGA-ADC BW expect to have an aggregate BW ~34 GHz but over time
       aggregate BW expected to increase ~50 GHz
           • On top these BW there will be ~±15% BW variation due to components variations (early on some low BW
           TIA-DSP may fail sensitivity due to low aggregate BW)
Some receiver may have unacceptable burst errors without a pre-coder enabled
   – Enabling pre-coder on every optical link requires optical PMDs to have better pre-FEC BER
   – Controlling pre-coder on/off with the method of CL136/162 LT is the best proven method.





 Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            8

## Page 9

Proposed Optical Pre-Coder on/off

Leverage CL136/162 to enable pre-coder on/off based on receiver requests
   – After completion of AN the DME frame (request/status) and PRBS13Q are transmitted on F1 and F2
           • RX1 or RX2 receiver may need pre-coder to be enabled on the transmitter
           • RX1 request to enable the pre-coder are transmitted on F1 to RX2 then encoder2 gets enabled, then RX1
           enables its’ own decoder
           • RX2 request to enable the pre-coder are transmitted on F2 to RX1 then encoder1 gets enabled, then RX2
           enables its’ own decoder
   – F1/F2 for illustration shown with one optical lane but link training can be supported across any 1 to N
       lanes PMDs as long as Tx/Rx pairing are preserved.


                                    Optical Module                                    Optical Module                                                          F2

                              TX                     Decoder1 RX1                     TX2  Encoder2                 RX
                            RX                     Encoder1  TX1                    RX2  Decoder2                  TX                                                                                                                                             CDR/DSP                                                                                                                                                              CDR/DSP
                                                          F1




       Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                            9

## Page 10

Defining AN and LT Both in 802.3dj Task Force

Considering AN likely will be defined in 802.3dj the logic will exit to also define a bare
  minimum LT capability
   –  It would be best to also define bare minimum LT capability in DJ so we don’t end up with fragmented
      implementations
The DR PMDs may need as much help as LR4 PMDs in case of pre-coder control
   – Considering TIA-VGA-ADC front end bandwidth limitation the receiver would need to work very hard
   – Leveraging CL136/162 LT method to control the pre-coder will mitigate problematic burst on some
      combination of links
Defining pre-coder on/off capability in the DJ allow future expansion as needed.





 Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                           10

## Page 11

Leverage CL 136/162 Control/Status Field Structure for Pre-Coder

Use Table 162-9 and 162-10 with number of fields changed to reserved and only using pre-coder feature
    – Recommending to increase the number of DME pages from 2 to 4 (with all fields in page 3 and 4 reserved).





        Reserved





                                                                             Reserved





                                                                            Reserved
       Reserved



                                                                              Reserved
       Reserved


       Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                           11

## Page 12

Leverage CL 136/162 State Diagram

The basic electrical link training state diagram can be used to just control the pre-coder without
   any preset or tap control, see DJ proposed electrical link training ran_3dj_elec_01a_240104 .





   Optics-LT – Ghiasi, et. al.
                                                                          IEEE 802.3dj Task Force                                                           12

## Page 13

Summary




Assuming optical automatic link configuration for optics (AN), Brown_3dj_01_2311 is
  adopted the DME facility will exist to perform transmitter adaption for optical links
   – Optics pre-coder on/off will leverage as much as possible proven Clause 136/162 training and
       flow
Proposal is to define a basic LT facility to support pre-coder on/off operation
   – The method of CL136/162 page structure offer additional capabilities that DJ task force or future
     200G MMF task force may choose to enable as needed.





Optics-LT – Ghiasi, et. al.                                                IEEE 802.3dj Task Force                                                           13

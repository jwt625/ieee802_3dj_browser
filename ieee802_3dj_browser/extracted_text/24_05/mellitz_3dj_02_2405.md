# SNDR insertion loss adjustments

## Page 1

SNDR Insertion Loss Adjustments


Richard Mellitz, Samtec



May IEEE802.3 interim meeting, Annapolis, MD USA





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Supporters

❑John Calvin, Keysight
❑Pavel Zivny, Tektronix
❑Piers Dawe, Nvidia
❑Rich Rabinovich, Keysight





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       2

## Page 3

Agenda

❑Background
❑Simulation Proxy Experiment for Measurements
❑SNDR results
❑Loss Adjustment Factor
❑Summary and Proposal





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       3

## Page 4

Background

❑SNDR is defined in 120D.3.1.55
                                 2                         𝑝𝑚𝑎𝑥    • 𝑆𝑁𝐷𝑅= 10               ∗𝑙𝑜𝑔10                                  𝜎𝑒2+𝜎𝑛2
    • Equalization is not required to make the measurement
❑Consider broadband noise is the usage model for  +                                                            𝜎𝑒2   𝜎𝑛2
    • The old assumption is that SNDR does not change with channel insertion loss
     because the power ratio of pulse peak, As (ℎ(0) 𝑡𝑠), and the noise will not
     change with loss. Is this assumption valid?
                                                                                           2 which    • COM Annex 93A computations use a broadband noise impairment, sTX
       is included in the broadband receiver noise variance   2 used to compute                                                   sg
   COM
            2                         ൗ                            −𝑆𝑁𝑅𝑇𝑋10                      210          • 𝜎𝑇𝑋 =  ℎ(0) 𝑡𝑠
          • Note: For many cases,         is approximately SNDR                              SNRTX


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       4

## Page 5

Motivation

  O R I G I N A L LY P R O P O S E D  I N h e a l e y _ 3 d j _ 0 1 _ 2 4 0 1

 ❑Computation for determining noise from a transmitter noise is described in Annex 178A
     (figure 178A-7)
 ❑This noise is used for the computation of COM in Annex 178A
 ❑As indicated below transmitter noise is injected at the transmitter source


                 Transmitter
                                                          Receiver input                  source
                                                            referred noise               output noise
                                                        (from eta0)               (from SNRTX)
                                                                      Receive noise filter
 Ideal                            Tx edge
          TxFFE    S    Av                 Channel     S     and continuous time        Sampler
Source                                       filter
                                                                                 equalizer




   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       5

## Page 6

Simple Experiment

S I M U L AT I O N A S A P R O X Y F O R S N D R M E A S U R E M E N T S




              Tx Source                                            Pulse
                  Pulse                                   Response


                                       channel


                                                               Noise
                  Noise                                                        Response


                                             Determine SNDR from
                                                   Pulse and Noise
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       6

## Page 7

Simulation Details



                                                                          Pmax = 0.1301 V




𝑃𝑅𝐺𝑎𝑢𝑠𝑠𝑖𝑎𝑛 =
                                                    Ideal𝐴𝑒𝑟𝑓   2𝜋1.6832             𝑈𝐼+ 𝑑𝑒𝑙𝑎𝑦−𝑡  −𝑒𝑟𝑓1.6832                                      2𝜋𝑑𝑒𝑙𝑎𝑦−𝑡      ⊗    FIR        PR channel           2 𝑡𝑟 𝜋                                     2 𝑡𝑟 𝜋                                               Pulse


               Channel
       S4P                       filters                      DFT
                         IL
                                                                                                             2    2
                                                                       rms = 4.0276 mV ֞  𝜎𝑒 +𝜎𝑛
                                                                                                                  𝜎𝑟
   Broad band
    Gaussian                                            Noise ⊗     FIR         Rx Noise
    Noise
   Sample rate
                                                           Pmax
   = UI/32                            𝑆𝑁𝐷𝑅𝑒𝑠𝑡= 20 𝑙𝑜𝑔10
                                                                         𝜎𝑟                    rms = 8 mV
                                  = 30.184 𝑑𝐵

      IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       7

## Page 8

channel group                       Channel file nameChannel list and IL Plots    ISI board                          L3_025mm.s4p
                                                                                                                        ISI board                          L3_050mm.s4p
                                                                                                                        ISI board                          L3_075mm.s4p5.5 dB to 27.9 dB                                        ISI board                          L3_100mm.s4p
                                                                                                                        ISI board                          L3_125mm.s4p
                                                                                                                        ISI board                          L3_150mm.s4p
                                                                                                                        ISI board                          L3_175mm.s4p
                                                                                                                        ISI board                          L3_200mm.s4p
                                                                                                                        ISI board                          L3_225mm.s4p
                                                                                                                        ISI board                          L3_250mm.s4p
                                                                                 akinwale_3df_01_2209               C2M_PCB_85ohms_10dB_202208016_v2_thru1.s4p
                                                                                 akinwale_3df_01_2209               C2M_PCB_85ohms_11dB_202208016_v2_thru1.s4p
                                                                                heck_3dj_02_2403                     Tx_2in_Rx_thru1.s4p
                                                                                heck_3dj_02_2403                     Tx_3in_Rx_thru1.s4p
                                                                                heck_3dj_02_2403                     Tx_4in_Rx_thru1.s4p
                                                                                heck_3dj_02_2403                     Tx_5in_Rx_thru1.s4p
                                                                                heck_3dj_02_2403                     Tx_6in_Rx_thru1.s4p
                                                                                heck_3dj_02_2403                     Tx_7in_Rx_thru1.s4p
                                                                                heck_3dj_02_2403                     Tx_8in_Rx_thru1.s4p
                                                                                heck_3dj_02_2403                     Tx_9in_Rx_thru1.s4p
                                                                                     kareti_3dj_02_2309                    Cabled_Host_ball_ball_11db.s4p
                                                                                    rabinovich_3df_022422               KEY_C2M_200G_120G_2p5HCB_022422_Thru.s4p
                                                                                    rabinovich_3df_022422               KEY_C2M_200G_120G_4p0HCB_022422_Thru.s4p
                                                                                    rabinovich_3df_022422               KEY_C2M_200G_120G_2p5HCB_022422_Thru.s4p
                                                                                    rabinovich_3df_022422               KEY_C2M_200G_120G_4p0HCB_022422_Thru.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_X_OSFP224_5in_host_PCB_25C_thru_TP0_Tx7_to_TP1a_Tx7.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_X_OSFP224_7in_host_PCB_25C_thru_TP0_Tx7_to_TP1a_Tx7.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_X_OSFP224_7in_host_PCB_80C_thru_TP0_Tx7_to_TP1a_Tx7.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_X_OSFP224_7in_host_PCB_80C_thru_TP4a_Rx8_to_TP5_Rx8.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_Y_OSFP224_3in_host_PCB_25C_thru_TP0_Tx7_to_TP1a_Tx7.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_Y_OSFP224_3in_host_PCB_80C_thru_TP0_Tx7_to_TP1a_Tx7.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_Y_OSFP224_3in_host_PCB_80C_thru_TP4a_Rx8_to_TP5_Rx8.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_Y_OSFP224_5in_host_PCB_25C_thru_TP0_Tx7_to_TP1a_Tx7.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_Y_OSFP224_5in_host_PCB_25C_thru_TP4a_Rx8_to_TP5_Rx8.s4p
                                                                                weaver_3dj_elec_02_230831           C2M_Y_OSFP224_5in_host_PCB_80C_thru_TP0_Tx7_to_TP1a_Tx7.s4p

                                                                                weaver_3dj_elec_02_230831           C2M_Y_OSFP224_7in_host_PCB_80C_thru_TP4a_Rx8_to_TP5_Rx8.s4p

  IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       8

## Page 9

Loss reduces SNDR

R E S U LT S F O R A L L T H E F I L E S





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                       9

## Page 10

SNDR Referred back to transmit source

S N D R C A N B E C O R R E C T E D





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

New concepts for receiver noise

   F O R S N D R F R O M T H E T R A N S M I T T E R N O I S E

 ❑ Equations 178A–18 and 178A-31 computes the transmitter noise
   power variance seen at the receiver

                   2                            2                               10       •            10−𝑆𝑁𝑅𝑇𝑋            ൗ    𝑆𝑡𝑛𝜃= 𝜎𝑋       𝐷𝐹𝑇ℎ𝑡𝑛𝑛     𝑓𝑏
              • This is power spectral density from the transmitter noise
               𝜋         2       •      𝜎𝐺      = 𝑓𝑏 ׬  𝑆𝑡𝑛𝜃+ … 𝑑𝜃              −𝜋
       •  2 is a noise variance used to compute COM as in 93A but computed      𝜎𝐺
        differently
               𝜋
              • 𝑓𝑏 ׬   𝑆𝑡𝑛𝜃  𝑑𝜃 is the transmitter noise power variance computed in the frequency              −𝜋
           domain





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     11

## Page 12

Use power of the time domain fitted
 sampled pulse response

❑Use the sampled pulse

      𝑝𝑛= [𝑝(𝑡𝑝+ 𝑀−𝐷𝑝 𝑝(𝑡𝑝−𝑀1 −𝐷𝑝  𝑝(𝑡𝑝−𝑀2 −𝐷𝑝
                                          𝑝(𝑡𝑝+ M 𝑁𝑝−𝐷𝑝−1  ]
     •    is the index of the linear fit       tp
      pulse where p(tp) equals maximum p
     • M is the oversampling
     • This is similar to       in Annex 120D                        SNRISI
❑For the “S” in SNDR use the power variance
   of the signal at the measurement point as
   follows which is the in time and frequency domain
       2   M 𝑁𝑝−𝐷𝑝−1     • 𝜎𝑃 = σ1      𝑝𝑛2
     • Instead of                pmax

     IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     12

## Page 13

Adjust SNDR for loss

L O S S C O R R E C T I O N FA C T O R  ( L C F )


❑Consider SNDR as a ratio of signal power variance to noise power
  variance
                                                     2
                                           𝜎𝑃     • Perhaps: SNDR should be 10 ∗𝑙𝑜𝑔10                                                       𝜎𝑒2+𝜎𝑛2

❑So we don’t change prior standards, adjust SNDR with LCF


                                  2                         𝑝𝑚𝑎𝑥
                             + LCF     • 𝑆𝑁𝐷𝑅= 10 ∗𝑙𝑜𝑔10                                   𝜎𝑒2+𝜎𝑛2


                                 2
                          𝜎𝑃     • 𝐿𝐶𝐹= 10 ∗𝑙𝑜𝑔10                               2
                        𝑝𝑚𝑎𝑥

     • This was the basis for the previous graphs of SNDR and the corrected SNDR


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     13

## Page 14

Summary

❑SNDR was shown to reduce with channel insertion loss
                                                   2
❑SNDR remains constant with loss if adjusted with 𝜎𝑃
    • Assuming the transmitter noise is broadband
❑Proposal: Change SNDR specifications to adjust measurement at
  TP0V and TP2 with LCF
    • As defined in the previous slide
    • This aligns SNDR to measurements to usage model in equation 178A-18





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     14

## Page 15

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

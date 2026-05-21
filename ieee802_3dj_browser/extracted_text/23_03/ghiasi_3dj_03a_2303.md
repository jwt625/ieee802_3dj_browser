# Further Details and Progress on CMIS-LT

## Page 1

Further Details and Progress on CMIS-LT


                      Ali Ghiasi – Ghiasi Quantum/Marvell





                         IEEE 802.3dj Task Force
                           Plenary Meeting
                                 Atlanta

                       March 13, 2023

## Page 2

Overview


  q Problem statement
  q Overview of CMIS-LT
  q Status of CMIS-LT
  q CMIS-LT transaction flow diagram
  q Summary.





Disclosure: This contribution is not endorsed or liaised from OIF, contribution is author sharing some of his OIF CMIS-LT base contributions with the IEEE802.3dj.



   CMIS-LT, A. Ghiasi                                                                                                                                2                                                                          IEEE 802.3dj March 2023 Plenary

## Page 3

C2M Problem Statement
q 802.3ck CL 120G C2M recipe for tuning host and module
   – Host SerDes TX FIR is tuned at manufacturing per given port
    –  Host management select AUI-S or AUI-L for TxMod setting
q What is the problem with above approach?
    –  The scope optimized host measurement with HCB and module measurements with MCB are not identical to as plugging a
       module into a host
    –  Scope optimized Tx FFEs are based on an assumed reference equalizer and these setting can be wrong for the real equalizer!


                                                                                   AC
                                                                                          Module     Coupling
                                                                                              Connector    Cap   Module
                                                                                         CDR
                                                Host IC



                                                            C2M Channel
                                                                                           RxMod                uC/DSP                                                               TxHost
                                                                                                                                                                     Adaptation
                                                                                                                                        SerDesRX/DSP

                                                             RxHost                                     TxMod Module CDR/DSP                                                  SerDes IP Core                                                                                Tunnel
                                                        SerDesRX/DSP                                                                                       to DSP
                         Host
                      ASIC/Switch        uC/SerDes                                                                                                Module                                                           Adaptation

                                Host
                        Management      CPU Sub-System                                                        CPU/MCU
                                              CMIS

                                                                             TWI

 CMIS-LT, A. Ghiasi                                                                                                 3                               3                                                                        IEEE 802.3dj March 2023 Plenary

## Page 4

Elements of CMIS-LT OB Controls
q Two independent LT engines optimize TxHost-RxMod and TxMod-RxHost links using single
  management entity in the host that engages the LT engines
    – RxMod and RxHost requests are relayed to the partner transmitter through TWI
    – Adaptation/LMS algorithms are self-contained in the host SerDes and module DSP SerDes.




                                                                                       AC
                                                                                               Module     Coupling
                                                                                                    Connector    Cap   Module
                                                                                             CDR
                                                     Host IC



                                                                 C2M Channel

                                                                                        RxMod                                                          TxHost
                                                                                                                                                     uC/DSP                                                                                                                                   SerDesRX/DSP
                                                                                                                                                                     Adaptation
                                                         RxHost                                     TxMod    Module CDR/DSP                                               SerDes IP Core
                    Host
                                                  SerDesRX/DSP
                 ASIC/Switch                                                                                                                                                 DSP LT
                                                      uC/          Host LT                                                                                             Engine
                   Host Management            Adaptation       Engine
                     Criteria for link Bring up
                                                                           Module                    Skip LT, Use presets,
                                                                                                      CPU/MCU                evoke LT on host-mod or
                                          Host CPU-Subsystem                 mod-host, Create new
                                            CMIS                      presets & store.

                                                                        TWI


  CMIS-LT, A. Ghiasi                                                                                                 4                               4                                                                        IEEE 802.3dj March 2023 Plenary

## Page 5

Any LT Must Interact with Data Path/Module State Machine*

q CMIS-LT is an optional feature in CMIS and is                CMIS Data Path State Machine (DPSM)*
  added after completion of ModulePwrUp as an
   additional step in the ModuleReady
   – CMIS-LT is built on top of CMIS and preserves
        initiator-target system architecture
   – CMIS-LT basic SerDes adaption/MMSE is identical to
       Ethernet (CL72/136) LT but the messages are sent
      on out-of-band (OB)TWI, but the advance mode
       “Smart-LT” makes jumps
   – CMIS-LT advance LT capabilities are possible due to
        availability of OB management channel
   – Any type of module LT must interact with CMIS
       state machine, data-path initialization, and AppSel
           • CMIS 5.2 support 16 AppSel advertising but # of
           AppSel are being increased to 256!
                                                                                                            CMIS-LT is
                                                                                              Added Here     * For detail operation of DPSM and MSM, see CMIS 5.2 https://www.oiforum.com/wp-content/uploads/OIF-CMIS-05.2.pdf

  CMIS-LT, A. Ghiasi                                                                                                                                5                                                                         IEEE 802.3dj March 2023 Plenary

## Page 6

Status of CMIS-LT
q CMIS-LT project was authorized during OIF Q1-2022 meeting
   –  Project is owned by the OIF management to include the CMIS register in support of CMIS-LT
   – Based on number of joint PLL/Management meeting the group converged on an adaptation method identical
       to Ethernet CL72/136 where the receive DSP drives the adaptation decision
q Author has created CMIS-LT WP (Q4-22) and detail CMIS register (Q1-23) as bases to incorporating CMIS-LT
   into future draft of CMIS
   – CMIS-LT provide protocol and rate agnostic mechanism to tune TX FFEs, TX amplitudes, and store optimized
       Presets using CMIS without requiring dedicated hardware
   – Dynamic degrade will signal link partner to either bring down link for service or make small tweaks
q Recommend that IEEE 802.3dj to establish liaison with the OIF management regarding CMIS-LT to receive
   document update as well as providing input into the project
   – Example of inputs DJ task force may provide OIF management:
            •  Define required # of pre/post cursors (CMIS-LT allow up to 7 pre and 8 post) for AUI
            •  Define DJ specific TX FFE presets
            •  Granularity of amplitude control or range (250-1000 mV in 50 mV increment)
            •  Step size (currently supporting 0.01, 0.02, 0.025, and 0.04) default value can also be changed for DJ applications
   – CMIS-LT is built on flexible platform and above request can be accommodated as part of DJ application
         initialization similar to AUI-S/AUI-L in support of 802.3ck.



   CMIS-LT, A. Ghiasi                                                                                                 6                               6                                                                          IEEE 802.3dj March 2023 Plenary

## Page 7

CMIS-LT Key Features


q CMIS-LT simplified solution to the complex DSP adaptation is to let the host RxDSP and module
  RxDSP adjust their partners TX FFE/AMPs through a set of CMIS control registers
   – Make it simple, predictive, and deterministic regardless who builds the module
           • Optimized stored in-service presets enable pre-check so tedious Inc/Dec/hold can be avoided
           • RxDSP aware of partner TxFFE may utilize channel estimator enabling “Smart LT” to jump to an optimum
            solution with just few coordinated jumps
           • Other key features re pre-coder, create user optimized presets, BER/SNR reporting
           • CMIS-LT can be engaged on Egress, Engress, or both
   – Provide flexibility how RxDSP may choose to adjust its’ partner TX FFE and TX Amplitude
           • Increments/decrements/hold, and support variable step sizes or RxDSP may request a jump based on smart LT
   –  Ability to store prior optimized setting on the host that can be used after reset/power down
           • Read/write and store optimized in-service presets
           • Dynamic degrade can provide advance warning/adjustment for link due to aging/temperature etc.



    CMIS-LT, A. Ghiasi                                                                                                 7                               7                                                                           IEEE 802.3dj March 2023 Plenary

## Page 8

CMIS-LT Host to Module Transaction Flow Diagram

                                                                                  SerDes IP                                   Module                                                                                            Host                       Module                                                                                    Core                                      DSP                                                                                                  Host Driven Pre-LT SI Check
                                                                                        Enable Host         x           Set Target SI or Exhaustive                                    Host Enable Mod                                                                              PRBS Gen
                                  PRBS Checker                                                                     Enable Mod PRBS Checker
                                                                                     Apply Opt. Preset                                                                   Target SI met
                                                                                                                   Pre-Check                                        Host Read   BER/SNR Target Met            Set Host/Mod to                  Host engages mission                     Set CDR in pass-through
                                     RxDSP                                      Mission Mode                   Or wait for Ingress LT              x    Mission mode        Allow Direct
                                                                                          Engages                                         BER/SNR                              Host                                                                               x                                                              SI Failed Request LT        Transition to                                                                 Mod                                                                                                         LT                                                  Target Not Met                                                                             RxMod LT Enabled
                                       Host Invoke                                                                                                        IP Core Tx FFEs           Mod DSP may request IP Core TxFFE                          Mission Mode
                                                                              Read by host                                                                 Tx FFE written to Mod                                RxMod LT
              BER/SNR Target                                                                                                Mod DSP                                                                                             Set Tx FFE to                  Host Reads Requested Preset              Not Met                                                                                                                                      Request Presets
                               RxMod LT May                             Requested preset                   Inform Module of Preset                                                                                                                                                                                  Target SI met         CL72 Style LT                                   Request Host TxFFE       RxHost LT Do                                                                                                                                         If Target SI met Host                         & Invoke Presets                                                                                                                     Host engages mission                            With Inc/Dec.    Iterative, Jump Tx FFE                                                              Config mod for mission
    Taps, or Adjust Amp                                                                                                            Or wait for Ingress LT                 xLT done CDR in pass-through       Or                                                                                                                                                                         Mission mode
                                         Host Reads                                              Mod DSP request Tx FFE taps,                                                                                                Adjust Tx                                                                     Target SI failed Engage       Smart LT                                 RxMod                                                              Amp, Pre-coder on
                                                                                    Request complete                                                                 Tx FFE Ite./Jump       With RX DSP        Host Read                                                                                                                                                                                    Target SI met
       RxDSP         BER/SNR Target Met   BER/SNR Target Met                          If Target SI met Host                 Host engages mission                                 Requesting
             BER/SNR                                                             Config mod for mission               Or wait for Ingress LT                          LT done CDR in pass-through                                                                                                                x Mission mode (Exhaustive Exit)    Jumps                Target Not Met
n≥1                                                                                          Adjust Tx         Retry=n                                                                                                                                                                                                                                            If Target SI failed Repeat LT if n≥1
                                                                                  Request complete
                                                                                                                                                                   Inform host target SI met
              n=0                                       Host Engages              If Target SI met Host                   Host engages mission                            or LT failed
     BER/SNR Target                                       Mission Mode       Config mod for mission                 Or wait for Ingress LT                                                                                                                                                                                 LT done CDR in pass-through                                                                                                              SI Fails again                                           x            Failed                                                                                             LT Ends with fail         x                                                      Mission mode
                                                                                                          Driven by CDR/DSP LT

    CMIS-LT, A. Ghiasi                                                                                                                                8                                                                           IEEE 802.3dj March 2023 Plenary

## Page 9

CMIS-LT Module to Host Transaction Flow Diagram


                                                                                          SerDes IP                                   Module                                                                                                    Host                       Module                                                                                            Core                                      DSP                                                                                                           Host Driven Pre-LT SI Check
                                           Host Enables TxMod                             Enable Host         x           Set Target SI or Exhaustive                                           PRBS Gen                              PRBS Gen                                                      Pre-Check
                                                                                                                                    Enable Mod PRBS Checker
                                                                                               Apply Opt. Preset                                                                   Target SI met          Allow Direct
                                                 Host Read   BER/SNR Target Met                                                                                                       Set Host/Mod to                  Host engages mission                     Set CDR in pass-through       Transition to                                                RxHost                                                                                                  Mission Mode                   Or wait for Ingress LT              x    Mission mode                                                 BER/SNR                                                                            Mission Mode
                                                                                               Host Engages        x                                                              SI Failed Request LT                                                            Target Not Met                  Mod LT
                                                                                                                                      RxMod LT Enabled
                                               Host Invoke                                      IP Core Tx FFEs           Mod DSP may request IP Core TxFFE
                                               RxHost LT                              Read by host                                                                 Tx FFE written to Mod
                                                                                                                              Mod DSP           BER/SNR                                                                                Set Tx FFE to                  Host Reads Requested Preset                                                                                                                                                                       Request Presets         CL72 Style LT
             Target Not Met                                              RxHost LT May                           Requested preset                   Inform Module of Preset                            Host Reads                                         Read Mod TxFFE &                                                                                                                  Target SI met         With Inc/Dec.                           RxHost                                                 Invoke Presets                                            If Target SI met Host                                                                                                                              Host engages mission                                                                                                 Config mod for mission                                                   Or                                                                                                                                                CDR in pass-through                             BER/SNR Target Met                                                                   Or wait for Ingress LT                 xLT done             RxHost LT Do                                                                                                                                                                                  Mission                                                                                                                                               mode                                                                                                               Smart LT                                                                                             Mod DSP request Tx FFE taps,            Iterative, Jump Tx FFE                                                                                                          Adjust Tx                                                                     Target SI failed Engage                                                                                                                  Amp, Pre-coder on                                                                                                           With RX DSP            Taps, or Adjust Amp                                                               Request complete                                                                 Tx FFE Ite./Jump
                                                                                                                                                                                               Target SI met                                                                                                                      Requesting                                                                                                                                                          If Target                                                                                                                                  SI                                                                                       met                                                                                                        Host                 Host                                                                                                                                 engages                                                                                                                                                 mission   Met           Host Read     BER/SNR Target Met                                                                                                                                                                                            LT done CDR in pass-through                                                                                                  Config                                                                        mod                                                                                                                         for                                                                                                             mission                                                                                                                    Or wait                                                                                                                                                                for Ingress                                                                                                                                                                LT                                                                                                          Jumps                                                                                                                      x Mission mode (Exhaustive Exit)   Not           RxHost
                                                                                                        Adjust Tx                                                                                                                                                                                                                                                                                        If Target SI failed Repeat LT if n≥1
                                                                                            Request completeBER/SNRTarget       BER/SNR Can’t                                                                                                                                               Inform host target SI met
                                                                                                                                                         If Target SI met Host              Be Met                                        Host Engages                                              Host engages mission                            or LT failed                                                                                                  Config mod for mission                                                                Mission Mode                                          Or wait for Ingress LT                                                                                                                                                                                           LT done CDR in pass-through                                                                                                                           SI Fails again                                           x
                                                                                                       LT Ends with fail         x                                                      Mission mode
                                                                                                               Driven by SerDes IP Core LT

      CMIS-LT, A. Ghiasi                                                                                                                                9                                                                             IEEE 802.3dj March 2023 Plenary

## Page 10

Summary

q CMIS-LT will be available as an option to train 100G or 200G AUI links
    – CMIS-LT is compatible with current CDR/DSP implantations operating with egress/ingress recovered clocks
    – CMIS-LT does not require a PCS and does not require PCS data after the link is trained
q CMIS-LT follows Ethernet LT adaption model but with numerous enhancement given the availability of
   OB COM link
    – RxDSP channel estimator may compute optimum TX FFE enabling Smart-LT convergence with just a few
       jumps making TWI bus transaction negligible in overall LT time
    – As part of CMIS-LT link bring each link is test with prior optimized presets “Pre-Check” to engaged the link
        avoiding tedious exhaustive link training after reset/shutdown
    – Amplitude tuning allow reduce receiver VGA gain and save power and improve linearity
    – CMIS-LT can be used as a diagnostic/compliance tool during product manufacturing, bring up, and
       deployment
q CMIS-LT offers a flexible host-module OB LT and diagnostics for any C2M applications
    – CMIS-LT leverages existing SerDes/DSP capabilities without requiring any dedicated hardware to create a
         flexible and Smart-LT
    – P802.3dj task force should consider using CMIS-LT if C2M link training is required.



CMIS-LT, A. Ghiasi                                                                                                                               10                                                                       IEEE 802.3dj March 2023 Plenary

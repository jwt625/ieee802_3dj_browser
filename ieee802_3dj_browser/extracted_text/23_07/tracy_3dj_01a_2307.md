# A Possible Path to More Flexible Architectures and Longer Reach Passive Copper Cables

## Page 1

A Possible Path to More Flexible
Architectures and Longer Reach
     Passive Copper Cables

                                Sam Kocsis, Amphenol
                                           Jason Chan, Arista
                                           Jim Weaver, Arista
                                          Kent Lusted, Intel
                                         Mike Li, Intel
                                                 Piers Dawe, Nvidia
                                          Richard Mellitz, Samtec
                            Megha Shanbhag, TE Connectivity
                                  Nathan Tracy, TE Connectivity




                                            July 10, 2023

                                                                                                                            Page 1

## Page 2

Supporters

• Leesa Noujeim, Google
• Greg Barsky, Broadcom
• Karl Muth, Broadcom
• Srinivas Venkataraman, Meta

## Page 3

Background

• In the past, IEEE 802.3 specified only symmetrical use cases for CR links
     • “Symmetric” = the host budget for each end of the link was the same
     • Applied equally to: “Switch-to-Switch” or “Switch-to-NIC” or “Switch-to-FPGA”
           • Less impactful at lower data rates (one-size fits all)
           • More alignment between CR and C2M (deviated in ck)
• Asymmetric CR links were proposed in detail in P802.3ck
     • Advantages and Implementations considerations (dawe_3ck_01a_0721)
     • Well-received, but too late in the process to be vetted and incorporated
• An example of a symmetric host budget for 200 Gbps/lane CR PHYs was
  provided in diminico_3dj_01_2307
     • Symmetric continues to be an important use case, but not the only case


                                                                                                                                      Page 3

## Page 4

Asymmetric links

• “Asymmetric” = the host budget for each end of the link is NOT the same
• Well-known and deployed in the Market even at prior signaling rates
    • “Switch-to-NIC” or “Switch-to-FPGA” which are not typically symmetric
          • Loss is not equal on each end of the cable
          • Shorter PCB traces, smaller packages on NICs/FPGAs compared to Switches
    • Additional cases as well
          •  i.e., Host routing distribution in a Switch, Package length distribution on an ASIC
    • Enable a wider range of useful low-power, low-cost links
    • Previous IEEE compliant definition did not allow re-allocation of losses across the
      link





                                                                                                                                      Page 4

## Page 5

Expanding the Broad Market Potential


                               100 Gbps/lane CR usage

                                                                  Acknowledge that the
                                                                           there is a reduction of                                                                 Cables
                                                                 volume compared to 3ck                      Cu
                                                                            Passive                                                             Some additional total QTY
                      by

                                DAC > 1.0m     Flexible                                                                                                 supported                                          (2.0m?)     Architecture
                                                      Links
                      of
                                      Sym Host                                                                          Some total QTY, per 3dj objective                                                                 Volume                     DAC <= 1.0
                           0


                                 Assume ALL 200 Gbps/lane CR implementations would fall
                                       within the 40dB die-to-die requirement, per 3dj KR objective                                                                                                                                      Page 5

## Page 6

In the case of 200 Gbps/lane ….

• CR objective is formally adopted, objectives_P802d3dj_230518
• Higher data rates are pushing the limits of the traditional CR topologies
• Offline consensus discussions favor importance of implementation
  flexibility
     • Packages may take up a greater portion of the overall budget
     • Host routing needs a portion of the budget to remain practical
     • Longer passive cable links (>1m) are desired

• It makes sense to pursue an approach with more host flexibility
     • KR objective is specified as die-to-die, previously ball-to-ball
     • CR is likely to be aligned with KR, in terms of die-to-die loss
     • Flexible budget allocations of portions of the channel could enable more
      architectures/reaches at lower power


                                                                                                                                      Page 6

## Page 7

Previous/Current Path





TP0d and TP5d are the device bump                                    From diminico_3dj_01_2307

      • Each Host is allocated an equal portion of the link budget
           • Regardless of whether each Host uses it or not
      • The cable assembly is allocated a fixed portion of the budget that is then
      developed into a compliance methodology for CR
                                                                                                                                                Page 7

## Page 8

Previous/Current Path



                                                 TP0-TP5 and TP0d-TP5d channels are posted

                                                40dB*

                                TP1                                                             TP4
                  Cp/                                                                                        Cp/                      C1                                                                             C1                 C0                                                                                  C0                                           Compliance Measurement

                         Fixed  MCB                                MCB   Fixed              PKG                                                              PKG
  Short PKG /            Host                                                           Host               Short PKG /
 Long PKG                                                                                                       Long PKG


TP0d and TP5d are the device bump

       • TP1-TP4 is the Compliance Measurement
       • Fixed Host and two Package settings determine PASS / FAIL assembly (COM)

                                                                                                                                                 Page 8

             * A starting assumption is that it would be advantageous to align CR and KR budgets, although this decision has not been reached in 3dj yet

## Page 9

Goals:
                                                                      • Increase total use cases   Maximize the Solution Space                                                                      • Increase reach of copper cables





                                                                         6dB

                                                                     5.5dB
                                                                       available to be reallocated

TP0d and TP5d are the device bump
                                                         From diminico_3dj_01_2307

       • Allow CR links to re-allocate unused portions of the symmetric budget
       • Take advantage of AN and/or LT as well as cable’s management registers to
       enable a wider range of useful low-power, low-cost links
       • Enable the Device(s) on each end (both Switches and NICs/FPGAs) to determine
           if they can make the inserted cable work
                                                                                                                                                 Page 9

## Page 10

Maximize the Solution Space

                                                                                 COM “Case 1”

                                                 TP0-TP5 and TP0d and TP5d channels are posted

                                                 40dB*

                               TP1                                                                                                 TP4

                                                XdB
                                              Via                                                           Via                                                                                                          COM Reference                       COM Reference


                                                                                                                                                                                Short                                 Short                  MCB                                                           MCB             Host                                         Host                                                                                                      PKG                           PKG

                                                                                                                                                         Host    Long PKG                              Long PKG    Host

TP0d and TP5d are the device bump


          • “COM Reference” = Allocation of the link budget for Host PKG + Host Routing
          • Short PKG / Long PKG are used to provide boundary cases for the COM reference package, same as 3ck
          • A fixed Host allocation means that the loss reallocation potential of COM “Case 1” is not used today, in 802.3ck
                                                                                                                                                Page 10

             * A starting assumption is that it would be advantageous to align CR and KR budgets, although this decision has not been reached in dj yet

## Page 11

Goals:
                                                                       • Increase use cases   Maximize the Solution Space                                                                       • Increase reach of copper cables
                                                 TP0-TP5 and TP0d and TP5d channels are posted

                                                40dB*
                                      TP1 or                                           TP4 or
                                          “TP1r”                                               “TP4r”

                                                XdB


                                                                                                      COM Reference                           COM Reference

 “Standard”                                                                                                                                 Long             Short                                 Short            Long
 use cases                PKG             Host                                                                                                Host           PKG

                                                                                                                                                      Short
 More Host                                            Short                                                                                           Long PKG                                   Long PKG                                                                                               Host                                                        Host
 use cases
                                                        Long                                                                                                    Short     Short
                                   Long PKG                                                 HOST                                                                              HOST    PKG
 More Cu Cable                                    Land of Opportunity                                                                                                                                                                      Short     Short
 use cases                   Short     Short                                        Significant “value” can be delivered                           HOST    PKG
                           PKG     Host
                                                                     by enabling asymmetrical links

TP0d and TP5d are the device bump
     • Flexibility can be implemented with a finite number of allocation possibilities
     • For example: “Short Host” = MCB?, “Long Host” = Host allocation with “Short PKG”
                                                                                                                                                   Page 11
             * A starting assumption is that it would be advantageous to align CR and KR budgets, although this decision has not been reached in dj yet

## Page 12

Advantages of Asymmetric Links

• A growing majority of deployed links are actually asymmetric
• Allowing reallocation of portions of the budget means no “dB” are left
 unused
• Enabling more low power, low cost links
• Complementary to symmetrical links
• Increases broad market potential
• Methodologies also have KR potential
• etc




                                                                                                                                     Page 12

## Page 13

As of Today….

• We are starting a conversation to investigate the:
     • Value (how much longer reach and how many additional copper links could be
     enabled by supporting asymmetrical links)
     • Complexity (how would the implementation be allowed)
• Please reach out to join the conversation
• Stay tuned to hear more proposal details in the coming months (assuming
  the concepts are viable)
• Why this presentation now?
     • Early notification to enable additional conversations and facilitate consensus building
     • Identify additional use cases
     • Identify concerns
     • Eliminate surprise


                                                                                                                                     Page 13

# Adding CR Host Loss Class bits to AN73

## Page 1

Adding CR Host Loss Class
bits to AN73, Comment #42
                    Kent Lusted, Synopsys





                                                IEEE P802.3dj Task Force, July 2025                                                    1

## Page 2

Auto-negotiation

• Clause 73 AN (aka AN73) is used only with electrical PMDs (“CR” and
 “KR”)
• 3dj introduces the concept of multiple CR host loss classifications to
  reallocate loss budget where it is not being used
    • Host-High
    • Host-Nominal
    • Host-Low





                                                              IEEE P802.3dj Task Force, July 2025                                                    2

## Page 3

Valid Host-Cable Combinations

• Not all
 combinations of
 cable assembly
  class are supported
 with all
 combinations of
 host classes
• E.g. CA-D with HH
 on transmitter side
 and HH on receiver
  side is not a valid
 combination


                                                               IEEE P802.3dj Task Force, July 2025                                                    3

## Page 4

https://www.ieee802.org/3/dj/public/23_11/tracy_3dj_01a_2311.pdf


                                       IEEE P802.3dj Task Force, July 2025                                                    4

## Page 5

Knowing All the Parts

• For interoperability, a host needs to know the host loss class of the
 partner to determine if the two host end points can support the
  inserted cable assembly
• The local CR host knows its host class type by design
• The local host also can access the cable assembly class via
 management means such as CMIS contents inside the plug end.
    • Available by plug end EEPROM memory map
• However, the partner’s host class remains elusive in “non-engineered
  link environments”
    • On the other hand, engineered links should have all of the information

                                                              IEEE P802.3dj Task Force, July 2025                                                    5

## Page 6

Example



                                    Cable Assembly Class CA-D

                                                                                          Host PCB
                                               MDI                                                                      MDI
                   Host PCB

             Host Class H-L                                                  Host Class ??

• Is this a valid combination of hosts and cable assembly?





                                                              IEEE P802.3dj Task Force, July 2025                                                    6

## Page 7

Proposal (1/2)

• Define two new bits in the Annex 73A Extended FEC and Technology
  Ability Message code link codeword in location D42:43 (EA26:EA27)
 as "CR Host Class for 200 Gb/s per lane PHYs".
• Abbreviated EH0:1
    • D42 D43 Class
    • 0 0 Unspecified
    • 0 1 Host Nominal HN
    • 1 0 Host Low HL
    • 1 1 Host High HH





                                                              IEEE P802.3dj Task Force, July 2025                                                    7

## Page 8

Proposal (2/2)

• The local host encodes its host class in bits EH0:1 of the outgoing
 AN73 extended technology ability field





                                                              IEEE P802.3dj Task Force, July 2025                                                    8

## Page 9

Summary

• For interoperability, more information is needed to know if the CR
 hosts and cable assembly is a valid combination
• A proposal for Annex 73A is provided to make the missing information
  available
    • The host on the other end now has the enough information to know if the
     hosts + cable assembly is a valid combination
• Applies only to 200 Gbps/lane CR PHY types





                                                              IEEE P802.3dj Task Force, July 2025                                                    9

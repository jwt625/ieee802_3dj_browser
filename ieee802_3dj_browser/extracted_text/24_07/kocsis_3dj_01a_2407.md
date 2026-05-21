# teps Towards CR Compliance Methodology

## Page 1

Steps Towards CR Compliance Methodology


                      Sam Kocsis, Amphenol
                                 Piers Dawe, NVIDIA

                                        July 2024





P802.3dj                                                                                           Jul 2024                                                                         1

## Page 2

Supporters

•  Bill Simms, NVIDIA
• Karl Bois, NVIDIA
• John Calvin, Keysight





  P802.3dj                                                                                           JulJul 20242024                                                                         2

## Page 3

Background and Recommendation

•  Piers presented a call to action for CR signal quality in June, dawe_3dj_01a_2406

• CR channels are made of two parts: Host(s) comprising of TX/RX device package and
  breakout routing to a pluggable port, and a cable assembly connecting the Hosts,
  which may be designed by more than one party

•  Previous 802.3 projects had defined a single Host type and cable assembly with
  multiple metrics for compliance. The 802.3dj project has defined multiple Host and
  cable assembly types that can used in combination as a compliant CR link

• The following slides illustrate what that means for compliance points, compliance
   fixtures, and the necessary channel segment models and measurements needed to
  make progress on the CR methodology for 802.3dj





  P802.3dj                                                                                           JulJul 20242024                                                                         3

## Page 4

From Dawe_3dj_01a_2406





• Over 2 dozen comments submitted against D1P0, isolating specific TBDs
  ..may not converge on a solution space, or may “leave margin on the table”




  P802.3dj                                                                                           JulJul 20242024                                                                         4

## Page 5

802.3dj CR “Framework”





•  Interested parties leveraged KR (in terms of compliance methodology) and promoted
  CR with multiple configurations within the 40dB limit (TP0d-TP5d)




  P802.3dj                                                                                           JulJul 20242024                                                                         5

## Page 6

CR “Baseline” Topology





•  Interested parties leveraged KR (in terms of compliance methodology) and promoted
  CR with multiple configurations within the 40dB limit (TP0d-TP5d)




  P802.3dj                                                                                           JulJul 20242024                                                                         6

## Page 7

CR “Host” Compliance





                                                            Host-nnn + HCB


“Min” Host is the MCB?                                        Same issue TP3-TP5d

TP0d-TP2 looks like C2M                                                   ILddCA is measured TP1-TP4



                                                        Host-nnn





P802.3dj                                                                                           JulJul 20242024                                                                         7

## Page 8

CR Compliance – The Cable Assembly



                                        No models of this flavor posted



                                        No models of this flavor posted



                                        No models of this flavor posted


                                                         Time to consider new
                                                         budget allocation points?




P802.3dj                                                                                           JulJul 20242024                                                                         8

## Page 9

CR Compliance Methodology





• Variables like Rd, Cp, C0, C1, eta_0, SNR_TX all impact the solution space




  P802.3dj                                                                                           JulJul 20242024                                                                         9

## Page 10

CR Model Priority Attributes

• Short/Reflective Hosts
   – ERL
• Package+Host allocations
   – With context for Rd, Cp, C0, C1, eta_0, SNR_TX
• RefRX settings matching channel allocations
• Impedance mismatches Fixtures/Channels
   – ERL
• Mating interface variation (effective wipe)
• Intra-pair skew (and how it’s modeled/defined...)
• Allocations assuming cabled-hosts
• Crosstalk effects





  P802.3dj                                                                                           JulJul 20242024                                                                        10

## Page 11

Summary

• All CR models posted are of the flavor below:





• Additional models are needed to help the Task Force make progress
  on CR Compliance…
  – What should those models look like?
  – What are the key, or contributing, attributes (physical, electrical)?




  P802.3dj                                                                                           JulJul 20242024                                                                        11

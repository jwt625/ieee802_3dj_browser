# Baseline Proposal for 1.6TbE PCS Lane Formation and AM Insertion

## Page 1

Baseline Proposal for 1.6TbE
  PCS Lane Formation and AM Insertion

Eugene Opsasnick (Broadcom), Kapil Shrikhande (Marvell), Jeff Slavick (Broadcom)


                                IEEE P802.3dj Task Force Plenary Meeting, March 2023

## Page 2

Contributors and Supporters


•  Mark Gustlin, Cisco                                                                  •  Ben Jones, AMD
•  Adee Ran, Cisco                                                                      •  Rick Rabinovich, Keysight
•  Daniel Koehler, Synopsys                                                            •   Viet Tran, Keysight
•  Gary Nicholl, Cisco                                                                   •  Howard Heck, Intel
•  Arthur Marris, Cadence                                                             •   Jeffery Maki, Juniper Networks
•   Eric Maniloff, Ciena                                                                  •  Shimon Muller, Enfabrica
•   Jerry Pepper, Keysight                                                               •  Ed Nakamoto, Spirent
•  Kent Lusted, Intel                                                                    •  Dave Estes, Spirent
•  Matt Brown, Huawei                                                                •   Chris DiMinico, PHY-SI/SenTekse/MC Communications
•  David Ofelt, Juniper                                                                 •  Cedric Lam, Google
•  Shawn Nicholl, AMD                                                                 •  Kenneth Jackson, Sumitomo Electric
•  Tom Huber, Nokia                                                                    •  Frank Effenberger, Futurewei Technologies
•  Ted Sprague, Infinera                                                                •  Roberto Rodes, Coherent
•  Xinyuan Wang, Huawei                                                             •   Chris Cole, Quintessent
•  Xiang He, Huawei                                                                    •  Leon Bruckman, Huawei
•   Zvi Rechtman, Nvidia                                                                •  David Malicoat, Malicoat Networking Solutions


                                                              IEEE P802.3dj - March 2023 Plenary                                                    2

## Page 3

Scope

• 1.6TbE PCS Baseline adopted 2/6/23
    • gustlin_3dj_01b_230206.pdf (slides 6-12) - Motion #10.
    • Includes all PCS blocks except PCS lane formation and AM Insertion/Removal
• Scope of this presentation:
    • Specify the PCS Lane Formation and associated AM Insertion details
          • See highlight sub-blocks on next slide
    • FEC degrade signaling and HI_SER monitor across the PCS flows
• Together, the two presentations complete the 1.6TbE PCS baseline for
 802.3dj
    • Any 800GbE PCS function not explicitly called out is to be included


                                                              IEEE P802.3dj - March 2023 Plenary                                                    3

## Page 4

1.6TbE PCS Functional Blocks – TX and RX





                                                                                                            1.6TAUI-16 or 1.6TAUI-8
                          1.6TAUI-16 or 1.6TAUI-8
                                                              IEEE P802.3dj - March 2023 Plenary                                                    4

## Page 5

1.6TbE PCS Lane Formation

• Round-robin distribution of
  10-bit RS-FEC symbols
• All 4 RS-FEC CW are distributed
  into 16 PCS Lanes
• 100G per PCS lane
• No “checkerboard”
  pattern on PCS lanes,
  assuming:
     • PMA for 1.6TbE will do
     symbol muxing
     • No bitmuxing in PMA


                                                              IEEE P802.3dj - March 2023 Plenary                                                    5

## Page 6

1.6TbE Alignment Markers

• From adopted baseline gustlin_3dj_01b_230206.pdf :





                                                              IEEE P802.3dj - March 2023 Plenary                                                    6

## Page 7

1.6TbE AM pattern across PCS lanes

• AM data is eight 257-bit blocks
     • 4x257b inserted by each flow
• 120-bit AM marker per PCS lane
  In figure to right:
     • Symbols 0-11 of each lane are defined AM values
     • 257-bit AM blocks inserted by Flow-0
     (CW-A and CW-B) highlighted in color
     • Padding in PCSLs 0-3, Symbols 12-15
              •  68-bits padding in Flow-0
              •  65-bits padding + 3-bit status in Flow-1
     • PRBS9 padding data in each flow is independently
      generated per flow.
              •  Each flow should use different seeds for the PRBS9 pattern
     • TX AM status Field (tx_am_sf<2:0>)
              •  Only at end of padding in Flow-1
              •  Status is based on all 4 CWs                       1.6TBASE-R Alignment marking mapping to PCS lanes


                                                              IEEE P802.3dj - March 2023 Plenary                                                    7

## Page 8

1.6TbE AM Insertion

• Each flow requires a unique insertion pattern definition to make the
 AMs appear on the PCS lanes correctly since all 4 CWs are inserted
  into each PCS lane.
• For each of the sixteen 120-bit AMs:
    • AM bits 0-19, 40-59 and 80-99 come from Flow-0
    • AM bits 20-39, 60-79 and 100-119 come from Flow-1
    • Plus additional padding is added to align to a 257b boundary





                                                              IEEE P802.3dj - March 2023 Plenary                                                    8

## Page 9

1.6TbE PCS Transmit Symbol Distribution and Bit Ordering





                                                              IEEE P802.3dj - March 2023 Plenary                                                    9

## Page 10

AM Mapping Pseudo-Code (in CL 119 style)

• AM mapping into TX data stream (AM insertion)

for all k=0 to 2
 for all j=0 to 15                                            ;; j = PCS lane number
  am_mapped_f0<320k+20j+9  : 320k+20j>  = am_{j}<40k+9  : 40k>    ;; CW A
  am_mapped_f0<320k+20j+19 : 320k+20j+10> = am_{j}<40k+19 : 40k+10>  ;; CW B
  am_mapped_f1<320k+20j+9  : 320k+20j>  = am_{j}<40k+29 : 40k+20>  ;; CW C
  am_mapped_f1<320k+20j+19 : 320k+20j+10> = am_{j}<40k+39 : 40k+30>  ;; CW D

am_mapped_f0<1027:960> = PRBS9_f0<67:0>   ;; Flow-0 padding
am_mapped_f1<1024:960> = PRBS9_f1<64:0>   ;; Flow-1 padding
am_mapped_f1<1027:1025> = tx_am_sf<2:0>   ;; tx am status field

tx_scrambled_am_f0<1027:0> = am_mapped_f0<1027:0>
tx_scrambled_am_f1<1027:0> = am_mapped_f1<1027:0>



                                                              IEEE P802.3dj - March 2023 Plenary                                                   10

## Page 11

Pre-FEC and Post-FEC Symbol Distribution Pseudo-Code

• Pre-FEC Symbol Distribution         • Post-FEC Symbol Distribution


for all i=0 to 513                                                                         for all k=0 to 33
  Ma<(513-i)> = tx_scrambled_am_f0<(20i+9):(20i)>                                     for all j=0 to 15
 Mb<(513-i)> = tx_scrambled_am_f0<(20i+19):(20i+10)>                             tx_out<64k+j > = Ca<543-16k-j>
  Mc<(513-i)> = tx_scrambled_am_f1<(20i+9):(20i)>                                 tx_out<64k+j+16> = Cb<543-16k-j>
 Md<(513-i)> = tx_scrambled_am_f1<(20i+19):(20i+10)>                            tx_out<64k+j+32> = Cc<543-16k-j>
                                                                               tx_out<64k+j+48> = Cd<543-16k-j>





  ** tx_scrambled_am_f{0:1}, FEC messages (Ma, Mb, Mc, Md), Codewords (Ca, Cb, Cc, Cd), and tx_out correspond to
  labels in the figure on slide 9.

                                                              IEEE P802.3dj - March 2023 Plenary                                                   11

## Page 12

1.6TbE RX AM Lock, Reorder, De-interleave and AM Deletion

• Use the same method as 172.2.5.1 for AM lock and deskew for 16 PCS
  lanes
• After all PCS lanes are aligned, deskewed, and reordered, the PCS
  lanes are de-interleaved to reconstruct the original stream of four FEC
 codewords.
• Use the same method as 119.2.5.5 for AM removal and rx_am_sf
 assignment.





                                                              IEEE P802.3dj - March 2023 Plenary                                                   12

## Page 13

1.6TbE FEC Degrade Signal Generation and HI_SER Monitor

• FEC degraded SER functionality is same as CL119 with following
 exception
    • Symbol errors counted on all PCS lanes, across all 4 FEC codewords
    • Single FEC degrade SER status bit for the 1.6TbE PCS (same as CL119)
          • Different from CL172 which has 2 FEC degrade SER bits that are logically combined into a
         FEC degrade SER for the 800GbE PCS
    • FEC degrade functionality is optional (same as CL119 and CL172)
• HI_SER Monitoring is same as CL119 with following exception
    • Symbol errors are counted across all 4 FEC codewords





                                                              IEEE P802.3dj - March 2023 Plenary                                                   13

## Page 14

Notes for PMA Symbol Muxing

• PMA for 16x100G 1.6TAUI-16:
     • No additional lane muxing (1:1 PCSL to PMA lanes)
• PMA for 8x200G 1.6TAUI-8
     • Requires 2:1 lane mux/de-mux using 40-bit blocks
     • No restrictions on which PCSLs to combine together
     • PMA must align to 4-RS-symbol boundaries
           • Deskew only to 40-bit boundaries
     • Example: Symbol muxing of PCSL #0 and PSCL #1 as shown
           • Resulting RS symbols order:
           •  [(A0, B0, C0, D0), (A1, B1, C1, D1), (A16, B16, C16, D16), (A17, …), …]
           • With skew, other resulting patterns are possible (e.g. A17 could follow D0)
• A separate proposal is offered for the complete PMA definition


                                                              IEEE P802.3dj - March 2023 Plenary                                                   14

## Page 15

Summary

• Suggested course of action
    • Adopt the AM insertion and deletion, PCS lane formation, and FEC degrade
      signaling as outlined in this presentation for the 1.6TbE PCS.

    • Complete the analysis of Clock Content and Baseline Wander for AM encoding
     values as specified in gustlin_3dj_01b_23_0206.pdf
          •  If necessary, adjust marker UP and UM values





                                                              IEEE P802.3dj - March 2023 Plenary                                                   15

## Page 16

Thanks





                                                              IEEE P802.3dj - March 2023 Plenary                                                   16

## Page 17

Proposed Straw Poll

•  I would support adopting opsasnick_3dj_01a_2303, slides 3, 5-9, 12-
  13, as a supplement to the previously adopted 1.6TbE PCS baseline
 from gustlin_3dj_01b_230206.pdf. These two presentations together
 complete the baseline for the 1.6TbE PCS.

    Y:
   N:
    A:
   NMI:





                                                              IEEE P802.3dj - March 2023 Plenary                                                   17

## Page 18

400GbE AM pattern across PCS lanes (CL 119 – reference)





                                                              IEEE P802.3dj - March 2023 Plenary                                                   18

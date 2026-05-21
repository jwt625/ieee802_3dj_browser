# Proposed update to Figure 176-2 to more accurately capture "Symbol Demultiplexing" function

## Page 1

Proposed update to Figure 176-2 to more
accurately capture "Symbol Demultiplexing" function
     (in support of comment #420 against D1.3)




                     Gary Nicholl - Cisco

                 IEEE 802.3dj, Phoenix, Jan 2025

                                                                                                                            1

## Page 2

Introduction


       •  Comment #420 points out that in Figure 176-2 the "symbol demultiplexing" functional block
             is somewhat confusing as this block is really a "blind 20-bit demux and slip" function , and
          only  truly represents a symbol demux when the 20-bit demux aligns with the 20-bit
         symbol-pair boundaries as confirmed by the subsequent “alignment marker lock" functional
          block.
       •      It is the combination of that "blind 20-bit demux and slip" and "alignment marker lock"
          functions that together performs the "symbol demux" .
       •   This presentation will propose an update to Figure 176-2 to only show a single "symbol
         demultipexing" block at this level, and then in the subsequent subclause which defines this
          function, have a separate diagram showing that the “symbol demultiplexing” block contains
        two sub blocks; a "blind 20-bit demux and slip“ and an "alignment marker lock".





                                                                                                                                             2




-

## Page 3

Current Figure 176-2 (D1.3)



                                                                               This block by itself does not perform the
                                                                     “symbol demultiplexing” function. This block is
                                                                                           really a “blind 20-bit demux and slip” function.





                                                                                                                                        It is the combination of these two blocks and
                                                                         the “pmal_locked_demux feedback signal
                                                              between them, that performs the “symbol
                                                                            demultiplexing” function





                                                                                                                                             3




-

## Page 4

Proposed update to Figure 176-2 (D1.4)





                                                                                                                                             4




-

## Page 5

Update to “Symbol demultiplexing” description
   (176.4.3.2)


       • Update the symbol multiplexing description in 176.4.3.2 and
        176.4.3.2.1 to indicate that symbol demultiplexing is performed
        using a “20-bit demux and slip” function in conjunction with an
        “alignment marker lock” function, which together locate the
        correct symbol demultiplex boundary and achieve symbol lock on
       a given input lane.
       • One approach would be to keep the description in 176.4.3.2 high
         level with no implementation details, something like “The symbol
        demultiplexing function locates the correct symbol demultiplex
       boundary and achieves symbol lock on a given input lane”. The
         details of exactly how this is achieved using the “20-bit demux
       and slip” and “alignment marker lock” functions could then be
       described in 176.4.3.2.1, and include the block diagram shown
       on the right.





                                                                                                                                             5




-

## Page 6

Other changes

       •  Make similar changes in Figure 176-13





                                                                                                                                             6




-

## Page 7

Thanks





                                                                                                                                             7




-

## Page 8

Comment #420





                                                                                                                                             8




-

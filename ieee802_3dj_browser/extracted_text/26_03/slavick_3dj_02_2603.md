# APSU Data from end of LinkTrain to Link Up

## Page 1

APSU Data from end of
  LinkTrain to Link Up
             Jeff Slavick – Broadcom
          Jose Galan – Maxlinear
           Adee Ran – Cisco
           Mike Dudek – Marvell
          Matt Brown – Qualcomm


                                                                                                            1

## Page 2

Issue

In a PHY with multiple ISLs, when ILT finishes
and switches to data mode (tx_mode = data)
the data provided by the layer above
(IS_UNITDATA.request) depends upon the
state of ALL the sub-layers from the RS to the
given PMA/PMD.

In D3.0 ILT does not account for any digital
logic processing of the data to be complete
before it “finishes” and switches to data mode.




                                                                                                                      2

## Page 3

Issue cont.                                                                             IS_UNITDATA.request is
                                                                                always PCS data
                                                                                         q:n PMA
As shown to the right, the n:q PMA and Inner FEC Tx          IS_UNITDATA.request is                                                                                always PCS data
outputs are unspecified until they achieve frame_lock to
the forwarded data.
                                                                             IS_UNITDATA.request is         n:n PMA
The Inner FEC is likely waiting on the n:q PMA to                forwarded data from
frame_lock to the data before it enables its data path.           q:n PMA
The data provided to the PMD by the Inner FEC is not         IS_UNITDATA.request is
                                                                                         n:q PMA                                                                                         unspecified until frame_lockspecified during this time.
                                                                                                 to PCS data
So the data transmitted by the PMD when it switches to
                                                                             IS_UNITDATA.request is
data mode prior to the “mission” data from the Inner FEC      unspecified until frame_lock
being available is unspecified. Both the PMA and Inner         to PCS data
FEC have to complete their digital processing of the
transmit data to have a known data pattern transmitted                                                                             IS_UNITDATA.request is
by the PMD.                                                                  forwarded data from
                                                                                          Inner FEC





                                                                                                                                                             Note: m == n, p == q, and m != q                                                                                                                      3

## Page 4

ILT ending

Note the transition from LinkTrain frame to data mode does not occur
simultaneously on all links.  It also does not cascade in the transmit direction from
the PCS at one end towards the peer PCS. As shown below where Intf 2->1 has
moved to DATA mode, while Intf 4->3 is still sending Training Frames:
exert from slide 21 of https://www.ieee802.org/3/dj/public/adhoc/178b/25_1029/slavick_178b_01a_251029.pdf





                                                                                                                      4

## Page 5

Need to specify the behavior for APSU


The goal of APSU is to initialize the link in a predictable manner that all implementers can follow. Not
specifying what data is sent during the transition from LinkTrain frames to “mission” data when the logical
layers between the electrical and optical interfaces are starting-up is undesirable.   If for example the
logical layers supply all 0’s during this time it would halt the transmission of data during that time, which
could cause an ISL to lose data lock and require a reset (restart of the APSU process).

Once data transmission begins on a segment, it needs to remain active with “random data” until the
segment is disabled or reset.


  SIGNAL_OK.request   FAIL      IN_PROGRESS           READY           OK

  ILT FSM state        QUIET           VARIOUS                  PATH_UP

  Serial Data stream                         LinkTrain (TF/LP)            Unspecified        Mission


                                                                                                                      5

## Page 6

What can we do?

Specify what data is transmitted while the digital logic is still initializing so that the
serial data is always of “good” quality.  This maintains the derived equalization of
the link until mission data is available.





  SIGNAL_OK.request   FAIL      IN_PROGRESS           READY           OK

  ILT FSM state        QUIET           VARIOUS                  PATH_UP

  Serial Data stream                         LinkTrain (TF/LP)            Unspecified        Mission

                                                                                                                                                                                                                                            66

## Page 7

Option 1

Continue to send Link Training Frames until
the layers above to indicate that they are in

                                                                                              & inst.IS_SIGNAL.request == OK“mission” mode.

PMA & INNER_FEC don’t indicate OK until
they are frame locked.





                                                                                                                      7

## Page 8

Option 2

In the APSU functions of all PMDs add the following statement (179 as example):

When tx_mode = data (see 178B.8.3.1) and IS_SIGNAL_OK.request is not OK (see 179.4), the PMD shall
transmit a random data stream (e.g. PRBS31Q) to avoid a break in signaling on the medium between the
transmission of Link Training frames and valid data being supplied by the client sublayer.




NOTE: AUI clauses refer to the copper PMDs.





                                                                                                                      8

## Page 9

Option 3

In the PCS, PMA, InnerFEC clauses specify the data for each SIGNAL_OK state.
An approach would be to add an extra column in the service interfaces as shown:





                                                                                         inst:IS_UNITDATA.requestd

                                                                                                     Transmit function output

                                                                                     Random datae


                                                                                                                   don’t care


    a From the sublayer above the PMA.
    b For m:n PMAs (see 176.4.4.2.1).
    c For n:m PMAs (see 176.4.4.2.1).
    d To the service interface below the PMA.
    e PRBS31/PRBS31Q or similar data pattern.



                                                                                                                      9

## Page 10

Summary

 ●  Option 1 extends the duration of transmission of Link training frames during
    the unspecified period.
 ●  Option 2 & 3 specify that the PMD / PMA / PCS / Inner FEC are to supply
    random data during the unspecified period.





  SIGNAL_OK.request   FAIL      IN_PROGRESS           READY           OK

  ILT FSM state        QUIET           VARIOUS                  PATH_UP

  Serial Data stream                         LinkTrain (TF/LP)            Unspecified        Mission

                                                                                                                      10

## Page 11

Thank you





                                                                           11

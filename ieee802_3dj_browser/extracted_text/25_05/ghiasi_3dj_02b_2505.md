# Challenges with dSNDR Measurement

## Page 1

Challenges with dSNDR Measurement





                          Ali Ghiasi - Ghiasi Quantum





                           IEEE 802.3dj Interim Meeting
                        New Orleans


                        May 12, 2025

## Page 2

Overview


Current dSNDR test method
dSNDR problem statement
dSNDR specification
SNDR correlation with channel IL
Summary.





A. Ghiasi,                                                               IEEE 802.3dJ Task Force                                                            2

## Page 3

Reason to Use dSNDR

dSNDR was proposed healey_3dj_01_2411 and adopted by comment 206 into D1.3
   – The reason Tx dSNDR was introduced was because transmitter were unable to meet the SNDR
      over the range of TxFFE taps





A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            3

## Page 4

dSNDR Definition in 802.3dj

SNDR for reference channel is calculated by cascading measured S-parameters with
   corresponding package
   – dSNDR is the difference between SNDR for reference channel and measured channel.





A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            4

## Page 5

dSNDR Specifications


dSNDR is defiend in following 802.3dj clauses:
   – dSNDR is calculated for Clause 178 KR defines dSNDR at TP0v
           • Measuring S-Parameters on a test board and performing calculation for two packages and two traces is
           not overlay burdenous
   – dSNDR is calculated for Clause 179 CR defines dSNDR at TP2
           • Require measurement of all host channel (512) then cascaded with two packages and two traces is just
            impractical
   – dSNDR is calculated for Clause 176C defines dSNDR at TP0v
           • Measuring S-Parameters on a test board and performing calculation for two packages and two traces is
           not overlay burdenous
   – dSNDR is calculated for Clause 176D defines dSNDR at TP1a
           • Require measurement of all host channel (512) then cascaded with two packages and two traces is just
             impractical.




A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            5

## Page 6

SNDR and SNR Relation with Channel IL

mellitz_3ck_adhoc_02_090920 (left figure) show that SNDR and SNR have strong correlation to channel IL
   but updated SNDR definition corrects for IL by referring to transmitter mellitz_3dj_02_2405 (right figure)
    –  Primary reason for variation of SNDR are reflections and noise.





       A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            6

## Page 7

Summary


dSNDR as defined require S-Parameter measurement for the DUT channel for test points
  TP1a and TP2 which is impractical for 512 lanes and tedious
   – dSNDR may improve SNDR accuracy in ideal world but establishing baseline SNDR overly
      burdenous
Ethernet specifications must be observable and measurable at the port (TP1a or TP2)
   without requiring to open the box, remove the package, and use a probe station to
  measure S-Parameters for 512 lanes switch
Task Force need to find an alternate to simplify measurement method of dSNDR
   – Synthetic channel with given IL currently used MTF is used to measure dSNDR at TP1a and TP2.





A. Ghiasi                                                               IEEE 802.3dJ Task Froce                                                            7

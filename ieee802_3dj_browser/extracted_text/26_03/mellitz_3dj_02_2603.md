# Supporting Document

## Page 1

Document:
IEEE802.3dj
Modal ERL
Proposal

IEEE P802.3dj Task Force



Richard Mellitz, Samtec
Adam Gregory, Samtec
Brandon Gore, Samtec
Timothy Wig, Samtec




March 2026, Vancouver, BC, Canada IEEE P802.3dj Plenary

## Page 2

178A.1.2 Channel

Each signal path and modal parameter of the channel is measured according to the guidance given in 178A.1.3
to obtain the differential-mode scattering matrix S(f), common-mode scattering matrix Scc(f), common-mode
to differential-mode scattering matrix Scd(f),  differential-mode to common-mode scattering matrix Sdc(f),
defined by Equation (178A–1) at each measurement frequency f.

                   𝑠12(𝑓)𝑆(𝑓) =   [𝑠11(𝑓)                                                                  (178A-1a)          𝑠22(𝑓)  𝑠22(𝑓)]

                     𝑠𝑐𝑐12(𝑓)𝑆𝐶𝐶(𝑓) = [𝑠𝑐𝑐11(𝑓)                                                               (178A-1b)           𝑠𝑐𝑐22(𝑓)  𝑠𝑐𝑐22(𝑓)]

                     𝑠𝑐𝑑12(𝑓)𝑆𝐶𝐷(𝑓) = [𝑠𝑐𝑑11(𝑓)                                                                (178A-1c)          𝑠𝑐𝑑22(𝑓)  𝑠𝑐𝑑22(𝑓)]

                     𝑠𝑑𝑐12(𝑓)𝑆𝐷𝐶(𝑓) = [𝑠𝑑𝑐11(𝑓)                                                                (178A-1c)          𝑠𝑑𝑐22(𝑓)  𝑠𝑑𝑐22(𝑓)]



178A.3 Modal Effective Return Loss

Modal Effective Return Loss (ERLCC, ERLCD, ERLDC) are figures of merit for the modal electromagnetic
wave reflections from a device or a channel input or output. Where:

     ERLCC        is common-mode to common-mode effective return loss, derived from the return loss
                 measurement SCC11(f)

     ERLCD        is common-mode to differential-mode effective return loss, derived from the return
                     loss measurement SCD11(f)

     ERLDC        is common-mode to common-mode effective return loss, derived from the return loss
                 measurement SDC11(f)

ERLCC, ERLCD, and ERLDC shall be calculated using the method described in this annex.

The parameters used to calculate ERLCC, ERLCD, ERLDC are listed in Table 178A–14. The values assigned
to these parameters are defined by the Physical Layer specification that invokes the modal ERL method.

178A.3.1 Pulse time-domain reflection signals

ERLCC, ERLCD, and ERLDC are derived respectively from unity pulse time-domain reflection signals
PTDRCC(t), PTDRCD(t), and PTDRDC. PTDRCC(t), PTDRCD(t), and PTDRDC are defined at the test points
defined in the Physical Layer specification that invokes the modal ERL method. PTDRCC(t), PTDRCD(t), and
PTDRDC may be acquired directly from an appropriately filtered time domain reflectometer (TDR), or
derived mathematically from measured scattering parameters S(f),Scc(f), Scc(f), and Scc(f), cascaded with
transmitter and receiver filters, according to the procedure in this subclause. See 178A.1.2 for scattering
parameters measurement recommendations including frequency step, start frequency, and stop frequency.





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force             1

## Page 3

Table 178A–14—ERL parameters

   Parameter                            Reference        Symbol         Units

    Signaling rate                           93A.1.1          f_b         GBd

   Transition time associated with a pulse    93A.2          T_r           ns

   Receiver 3 dB bandwidth                 93A.1.4.1         f_r          GHz

   Number of signal levels                  93A.1.6      L       —

   Length of the reflection signal      —       N             UI

   Number of samples per unit interval      93A.1.6    M      —

   Equalizer length associated with          178A.3.2         Nbx            UI
    reflection signal

   Incremental available signal loss factor    178A.3.2        β_x         GHz

   Permitted reflection from a transmission  178A.3.2        ρ_x      —
    line external to the device under test

   Target detector error ratio               93A.1.7          DER₀     —

.

The filtered modal return losses functions Hccii(f), Hcdii(f), and Hdcii(f),are defined by Equations (178A–61)

𝐻𝑐𝑐𝑖𝑖(𝑓) = 𝐻𝑡(𝑓) 𝑠𝑐𝑐𝑖𝑖(𝑓) 𝐻𝑟(𝑓)                                                 (178A–61a)

𝐻𝑐𝑑𝑖𝑖(𝑓) = 𝐻𝑡(𝑓) 𝑠𝑐𝑑𝑖𝑖(𝑓) 𝐻𝑟(𝑓)                                                (178A–61b)

𝐻𝑑𝑐𝑖𝑖(𝑓) = 𝐻𝑡(𝑓) 𝑠𝑑𝑐𝑖𝑖(𝑓) 𝐻𝑟(𝑓)                                                 (178A–61c)

where

   f                is the frequency in GHz
    Ht(f)           is the input rise time transfer function defined in 178A.1.6.2
    Hr(f)           is the receiver noise filter transfer function defined in 178A.1.6.3
   i                is the port index of the scattering parameters, 1 or 2
     sccii(f)         is the channel common-mode return loss
     scdii(f)         is the channel common-mode to differential-mode return loss
     sdcii(f)         is the channel differential-mode to common-mode return loss





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force             2

## Page 4

The modal pulse TDR signals PTDRcc(t), PTDRcd(t), and PTDRdc(t)are defined by Equation (178A–62).


          ∞
                 𝑋(𝑓)𝐻𝑐𝑐𝑖𝑖(𝑓) exp(𝑗2𝜋𝑓𝑡) 𝑑𝑓                                   (178A–62a)𝑃𝑇𝐷𝑅𝑐𝑐(𝑡) = ∫−∞

           ∞
                 𝑋(𝑓)𝐻𝑐𝑑𝑖𝑖(𝑓) exp(𝑗2𝜋𝑓𝑡) 𝑑𝑓                                  (178A–62b)𝑃𝑇𝐷𝑅𝑐𝑑(𝑡) = ∫−∞

           ∞
                 𝑋(𝑓)𝐻𝑑𝑐𝑖𝑖(𝑓) exp(𝑗2𝜋𝑓𝑡) 𝑑𝑓                                   (178A–62c)𝑃𝑇𝐷𝑅𝑑𝑐(𝑡) = ∫−∞

where

   t                is the time in ns starting from the peak of the injected pulse
    X(f)            is defined by Equation (93A–23) with At set to 1



178A.3.2 Effective reflection waveform

The effective modal reflection waveforms Rcceff(t), Rcdeff(t), and Rdceff(t) are computed by time gating and
weighting the PTDR waveforms PTDRcc(t), PTDRcc(t), and PTDRcc(t) per Equation (178A–63). Rcceff(t),
Rcdeff(t), and Rdceff(t)are pure numbers.

𝑅𝑐𝑐𝑒𝑓𝑓(𝑡) = 𝑃𝑇𝐷𝑅𝑐𝑐(𝑡) × 𝐺𝑟𝑟(𝑡) × 𝐺𝑙𝑜𝑠𝑠(𝑡)                                      (178A–63a)

𝑅𝑐𝑑𝑒𝑓𝑓(𝑡) = 𝑃𝑇𝐷𝑅𝑐𝑑(𝑡) × 𝐺𝑟𝑟(𝑡) × 𝐺𝑙𝑜𝑠𝑠(𝑡)                                     (178A–63b)

𝑅𝑑𝑐𝑒𝑓𝑓(𝑡) = 𝑃𝑇𝐷𝑅𝑑𝑐(𝑡) × 𝐺𝑟𝑟(𝑡) × 𝐺𝑙𝑜𝑠𝑠(𝑡)                                      (178A–63c)

where

     𝐺𝑟𝑟(𝑡)          is defined in Equation (93a-61)
     𝐺𝑙𝑜𝑠𝑠(𝑡)        is defined in Equation (93a-62)


178A.3.3 Sampled effective reflection

The sampled modal effective reflection for each phase mis computed per Equation (178A–64).

ℎ𝑐𝑐(𝑚)(𝑛) = 𝑅𝑐𝑐𝑒𝑓𝑓(𝑡𝑓𝑥+ 𝑛+𝑚/𝑀 )                                                (178A–64a)                            𝑓𝑏

ℎ𝑐𝑑(𝑚)(𝑛) = 𝑅𝑐𝑑𝑒𝑓𝑓(𝑡𝑓𝑥+ 𝑛+𝑚/𝑀 )                                               (178A–64b)                            𝑓𝑏

ℎ𝑑𝑐(𝑚)(𝑛) = 𝑅𝑑𝑐𝑒𝑓𝑓(𝑡𝑓𝑥+ 𝑛+𝑚/𝑀 )                                                (178A–64c)                            𝑓𝑏

where

    𝑛                is an integer ranging from 0 to N–1
  𝑚               is an integer ranging from 0 to M–1
  Nand M     are supplied by the clause that invokes this method





 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force             3

## Page 5

The standard deviation of the distributions of the modal reflection signals for each phase m for s is defined
by Equation (178A–65).


                          2
𝜎𝑐𝑐ℎ(𝑚) = √∑ 𝑁𝑛=1 (ℎ𝑐𝑐(𝑚)(𝑛))                                                      (178A–65a)



                          2
𝜎𝑐𝑑ℎ(𝑚) = √∑ 𝑁𝑛=1 (ℎ𝑐𝑑(𝑚)(𝑛))                                                     (178A–65b)


                          2
𝜎𝑑𝑐ℎ(𝑚) = √∑ 𝑁𝑛=1 (ℎ𝑑𝑐(𝑚)(𝑛))                                                      (178A–65c)

where

  𝑚               is an integer ranging from 0 to M–1
  Nand M     are supplied by the clause that invokes this method



178A.3.4 x-quantile of the reflection distributions

The modal reflection signal distributions pcc(y),pcd(y), and pdc(y) are computed from the sampled effective
reflection using the procedure defined in 93A.1.7.1, with ℎ𝑐𝑐(𝑛) = ℎ𝑐𝑐(𝑚)(𝑛) , ℎ𝑐𝑑(𝑛) = ℎ𝑐𝑑(𝑚)(𝑛) ,   or
ℎ𝑑𝑐(𝑛) = ℎ𝑑𝑐(𝑚)(𝑛),  where m respectively maximizes 𝜎𝑐𝑐ℎ(𝑚), 𝜎𝑐𝑑ℎ(𝑚) or 𝜎𝑑𝑐ℎ(𝑚). The corresponding cumulative
distribution functions Pcc(y), Pcd(y), and Pdc(y)are calculated from replacing p(y)respectively with pcc(y),
pcd(y), and pdc(y) in Equation (93A–37). The x-quantile of the distributions, 𝑃𝑐𝑐−1(𝑥), 𝑃𝑐𝑑−1(𝑥), and 𝑃𝑑𝑐−1(𝑥),
is the value of y that satisfies the relationship 𝑃𝑐𝑐−1(𝑥) = 𝑥, 𝑃𝑐𝑑−1(𝑥) = 𝑥, or 𝑃𝑑𝑐−1(𝑥) = 𝑥.

178A.3.5 modal ERL

 Modal ERLs are defined

𝐸𝑅𝐿𝑐𝑐= 20 × log 10(𝑃𝑐𝑐−1(𝐷𝐸𝑅0))                                             (178A–66a)

𝐸𝑅𝐿𝑐𝑑= 20 × log 10(𝑃𝑐𝑑−1(𝐷𝐸𝑅0))                                             (178A–66b)

𝐸𝑅𝐿𝑑𝑐= 20 × log 10(𝑃𝑑𝑐−1(𝐷𝐸𝑅0))                                             (178A–66c)

where DER0 is the target detector error ratio.





 IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force             4

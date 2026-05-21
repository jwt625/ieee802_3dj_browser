# SNR MDFEXT and MTF specifications

## Page 1

SNR MDFEXT and MTF specifications



Richard Mellitz, Samtec



IEEE P802.3dj Task Force Plenary May 2025, New Orleans, LA





   IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

## Page 2

Purpose

❑Improve the meaningfulness of the MTF specification and resolve
  MTF specification conundrums





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      2

## Page 3

Agenda

❑Review ICN
❑About for FEXT
❑Proposal SNRFEXT
❑Addressing IL variability MTF concerns
❑Summary





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      3

## Page 4

Review ICN (Eq. 85-28 to 85-32)

                         2
                                1           1                  𝐴𝑛2        𝑓𝑛
                                           4             8❑𝑤𝑛𝑡𝑓𝑛= 𝑓𝑏𝑠𝑖𝑛𝑐  𝑓𝑏                        1+   ൗ      1+   ൗ                             𝑓𝑛𝑓𝑛𝑡       𝑓𝑛𝑓𝑟
                        2                2
                               1           1            𝐴𝑓        𝑓𝑛
                                          4             8❑𝑤𝑓𝑡𝑓𝑛= 𝑓𝑏𝑠𝑖𝑛𝑐  𝑓𝑏                                   1+   ൗ                        1+   ൗ                                       𝑓𝑛𝑓𝑟                             𝑓𝑛𝑓𝑓𝑡


                          −𝑀𝐷𝑁𝐸𝑋𝑇𝑙𝑜𝑠𝑠(𝑓𝑛)    2                                   ൗ                                              10❑𝜎𝑛𝑥 = 2∆𝑓σ 𝑤𝑛𝑡𝑓𝑛10          … 𝑀𝐷𝑁𝐸𝑋𝑇 𝐼𝐶𝑁= 𝜎𝑛𝑥
                           −𝑀𝐷𝐹𝐸𝑋𝑇𝑙𝑜𝑠𝑠(𝑓𝑛)    2                                   ൗ                                              10❑𝜎𝑓𝑥 = 2∆𝑓σ 𝑤𝑓𝑡𝑓𝑛10          … 𝑀𝐷𝐹𝐸𝑋𝑇 𝐼𝐶𝑁= 𝜎𝑓𝑥

           2     2
❑ICN =  𝜎𝑛𝑥 + 𝜎𝑓𝑥



IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      4

## Page 5

MDNEXT and NDFEXT ICN from a System
perspective

❑The voltage Ant is independent of the victim transmitter
❑The voltage Aft is not independent of the victim transmitter


❑The combination of MDNEXT and MDFEXT ICN is system use case
  dependent
    • Background: Generalized ccICN[1] addressed situ crosstalk for small
     interconnect components





[1] SJ Moon, S Wu, M Mazumder, “Generalized ccICN (component contribution Integrated Crosstalk Noise) for PAM-N”, 2021 IEEE
25th Workshop on Signal and Power Integrity, (Siegen, Germany)
IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      5

## Page 6

About MDFEXT

❑The MDFEXT noise generated at a connector is modified by the
  victim preceding channel.
❑Not so much true for MDNEXT.
    • It is not modified by the preceding victim channel.
❑Hence MDFEXT ICN is quite context sensitive
❑Combine MDFEXT ICN and MDNEXT ICN is an overly pessimistic
  because of the high dependance of MDFEXT ICN on context.
❑Context sensitivity can be removed by changing MDFEXT into an SNR
  removing the dependance on Aft while including PAM effects




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      6

## Page 7

New Concept: SNRMDFEXT

❑𝑆𝑁𝑅𝑀𝐷𝐹𝐸𝑋𝑇= 𝑛𝑜𝑟𝑚𝑎𝑙𝑖𝑧𝑒𝑑 𝑠𝑖𝑔𝑛𝑎𝑙 𝑑𝐵 𝑝𝑜𝑤𝑒𝑟 −
  𝑛𝑜𝑟𝑚𝑎𝑙𝑖𝑧𝑒𝑑 𝑀𝐷𝐹𝐸𝑋𝑇 𝑐𝑟𝑜𝑠𝑠𝑡𝑎𝑙𝑘 𝑑𝐵 𝑝𝑜𝑤𝑒𝑟
     or
                                        ෠𝑃𝑠𝑖𝑔𝑛𝑎𝑙
❑𝑆𝑁𝑅𝑀𝐷𝐹𝐸𝑋𝑇= 10𝑙𝑜𝑔10    2                                 ෝ𝜎𝑚𝑑𝑓𝑒𝑥𝑡 𝜎𝑥2
                                        −𝐼𝐿(𝑓)                                     ൗ                                           10     • ෠𝑃𝑠𝑖𝑔𝑛𝑎𝑙= 2∆𝑓σ 𝑤(𝑓)10                                                      , Normalized signal power
                                  −𝑀𝐷𝐹𝐸𝑋𝑇𝑙𝑜𝑠𝑠(𝑓)        2                                    ൗ                                                    10           2∆𝑓σ 𝑤(𝑓)10         = 𝐼𝐶𝑁/𝐴𝑓𝑡  , Normalized MDFEXT power     • ො𝜎𝑚𝑑𝑓𝑒𝑥𝑡 =

                              2                   1       𝑓        1          1
    𝑤𝑓= 𝑓𝑏𝑠𝑖𝑛𝑐  𝑓𝑏       𝑓     4      𝑓    8  …from eq. (93A–57) note: ftf and ft are assumed to be the same
                             1+  ൗ      1+  ൗ𝑓𝑟                                             𝑓𝑓𝑡
     𝐼𝐿𝑓= −20𝑙𝑜𝑔10( 𝑠𝑑𝑑21(𝑓) )
                 𝐿2−1
                                  2 …note: L is number of PAM levels             𝜎𝑥2 =     ൗ3 𝐿−1
❑Data: Range of SNRMDFEXT for posted crosstalk files is between 40.8 dB and 45.1 dB


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      7

## Page 8

IL Variability is a Spec Conundrum


                         Insertion loss                                               Insertion loss fits





                                               Measured on Posted Channels:
                                                                       IL fit min and max at 53.125 GHz is 7.6 dB and 9.3 dB)




❑IL mask variation is around 9 dB at 67 GHz    ❑IL fit variation at 53.125 GHz is ~ 1.7 dB
❑IL variation at 53.125 GHz is ~ 2.7 dB        ❑FOM_ILD is between (0.08 dB and 0.19 dB)
❑This makes IL masks problematic       ❑A better control could be SNR_ISI but
                                                      requires time domain analysis.


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      8

## Page 9

An Interesting look at correlations
෡𝑷𝒔𝒊𝒈𝒏𝒂𝒍  i s h i g h l y c o r r e l a t e d  t o  r P e a k a n d “ I L  f i t a t N y q u i s t ”





                        ෠𝑃𝑠𝑖𝑔𝑛𝑎𝑙ranges between 0.31 and 0.34
                         ෠𝑃𝑠𝑖𝑔𝑛𝑎𝑙specification will take care of IL shape deviations




IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                      9

## Page 10

Summary and Proposal

❑ICN Simplification
    • Remove the ICN total specification
    • Keep MDNEXT ICN
                                 min of 40 dB    • Replace MDFEXT ICN with SNRMDFEXT
                   dependance          • Removes Aft
❑IL related: Replace IL masks and IL reference line with
    • Option A: Using frequency domain only
                 min max  (0.31 and 0.34)          • Use Psignal
                 • Corresponds to IL fit min and max at 53.125 GHz (7.6 dB and 9.3 dB)
          • Rely on FOM_ILD to cover what was covered with the IL mask specification
    • Option B: Using time domain
          • Specify rPeak min and max ( .53 and .56 )
          • SNR_ISI min (TBD)


IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force                                     10

## Page 11

Thank You!





IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force

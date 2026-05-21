# Updates on ETCC Specification for 802.3dj

## Page 1

Updates on ETCC Specification for 802.3dj

Addressing comment # 246



Eric Maniloff, Riyaz Jamal – Ciena
Xiang Liu, Qirui Fan- Huawei



IEEE P802.3dj




November 2024, Vancouver, Canada





                                                                                                                 IEEE 802.3dj

## Page 2

Supporters



•  Joshua Kim – Hirose Electric
•  Bernd Huebner - Cisco
•  Joerg Pfeifle – Keysight
• Ahmad El-Chayeb – Keysight
•  Brian Fetz - Keysight





                                                                                                                                                                                                          2
                                                                                                        IEEE P802.3dj

## Page 3

Overview / Related Comment





•  This contribution provides details on the TQM strategy to be implemented for the coherent
  PMD’s in 802.3dj


•  Focus is on 800GBASE-LR1, however the same approach can be applied to the additional
  coherent specifications





                                                                                                                                                                                                          3
                                                                                                        IEEE P802.3dj

## Page 4

TQM/ETCC Updates


• Moving from the EVM approach adopted in 802.3ct & 802.3cw to a new TQM
  was discussed in dambrosia_3dj_01_2407.pdf
• An approach to using ∆RSNR as a TQM was presented in
  maniloff_3dj_02_2405.pdf
     • This approach has been discussed both in 802.3dj and in ITU-T Q6, and has
     been renamed ETCC
          • See: https://www.ieee802.org/3/dj/public/24_05/maniloff_3dj_02_2405.pdf and
          https://www.ieee802.org/3/dj/public/adhoc/optics/1024_OPTX/liu_3dj_optx_01_2410
          17.pdf

• This contribution provides the key information that can be included (with
  editorial license) in 802.3dj

• The approach described include providing sufficient detail to describe the
 ETCC calculation as well as the steps for ETCC measurement





                                                                                                                                                                                                          4
                                                                                                        IEEE P802.3dj

## Page 5

TQM Test Setup (issenhuth_3dj_01_2409)





  TQM will be implemented by ETCC, references to TQM will be replaced by ETCC for clause 185



                                                                                                                                                                                                          5
                                                                                                        IEEE P802.3dj

## Page 6

Offline digital signal processing (DSP) for TQM calculation
 (issenhuth_3dj_01_2409)





•  The basic blocks that are required for a reference receiver implementation are illustrated





                                                                                                                                                                                                        6
                                                                                                     IEEE P802.3dj                   IEEE P802.3dj Optical / Logic Ad hoc Mtg                                                                Page 6

## Page 7

ETCC Calculation – Overall flowchart





                               XI
                                                                                        Normative:                                                               for                                                                                    noise        a fitting                      XQ                   loading                                         ETCC(BERref)
              Sampled                                 on                                                               DSP             waveforms of                                                                   Informative:                                                                                                                                                                                                                                                                                   calculation                               YI                                                                                                     calculation              the TUT signal                         noise                                                                            ECTX and                                                                                                                                                        different powers                                                                                                                                   based                      YQ                                            NSRTX in dB;                                                                                                                                                   Offline                                                                  TQM                                                                                                    ETCC                  ETCC(BERref/10).                                                                    with                                                                                                       2-parameter                                                                                                               Virtual


                                                                              In ETCC(BERRef), BERRef refers to
Details of the procedure are presented in the following slides            the FEC threshold

                                                                    BERref = 1.1E-2 for 800GBASE-LR1
                                                                    BERref = 2.0E-2 for 800GBASE-ER1


                                                                                                                                                                                                             7
                                                                                                           IEEE P802.3dj                      IEEE P802.3dj Optical / Logic Ad hoc Mtg                                                                Page 7

## Page 8

ETCC-related term glossary



       •   𝐵𝐸𝑅:      Bit error ratio
       •   𝐵𝐸𝑅𝑟𝑒𝑓:   Reference BER at the FEC input BER threshold
       •   𝐸𝐶:       Eye-closure term representing signal loss
       •   𝐸𝐶!":     Eye-closure term representing signal loss due to transmitter (TX) imperfections
       •   𝐸𝐶#":     Eye-closure term representing signal loss due to receiver (RX) imperfections
       •   𝐸𝐶!#":    Eye-closure term representing signal loss due to transmitter and receiver (TRX) imperfections
       •   𝐸𝑆𝑁𝑅:     Signal-to-noise ratio for the modulation format used, at the FEC input
       •   𝐸𝑆𝑁𝑅ref:  Theoretical signal-to-noise ratio at the FEC BER threshold for the modulation format being used
       •   𝑁$%&:     Amplified spontaneous emission (ASE) noise power, or more generally non-transmitter-related
                     noise power, in the signal Nyquist bandwidth
       •    Nvase:      Virtual Amplified spontaneous emission (ASE) noise power
       •   𝑁!":     Tx noise power, including contributions from the TX implementation and physical noise sources
       •   𝑁𝑆𝑅:      Noise-to-signal ratio
       •   𝑁𝑆𝑅$%&:  ASE (or non-transmitter) noise-to-signal ratio
       •   𝑁𝑆𝑅#":    Intrinsic frontend noise power
       •   𝑁𝑆𝑅!":   Tx Noise-to-signal ratio, including contributions from the TX implementation and physical noise sources
       •   RSNR(v)ASE: The Required SNR to meet a specified BER threshold of a device in the presence of (virtual) ASE
       •   𝑆:         Signal power
       •   𝑆𝑁𝑅:      Signal-to-noise ratio
       •   ΔRSNRTX: TX-only required SNR penalty, or ETCC



                                                                                                       8
                                                                                                                                                                                                              8
                                                                                                            IEEE P802.3dj

## Page 9

ETCC Derivation


•  The ESNR for a Signal is related to its EC and Noise terms by:



                      *𝟏               *𝟏
                   𝑬𝑪𝑻𝑹𝑿 × 𝑺        𝑬𝑪𝑻𝑹𝑿     𝑬𝑺𝑵𝑹=        =                                     (1)
                  𝑵𝑨𝑺𝑬'𝑵𝑻𝑹𝑿   𝑵𝑺𝑹𝑨𝑺𝑬'𝑵𝑺𝑹𝑻𝑹𝑿


  The RSNR is related to the ESNR by:


                                                   01                                      01
        𝑅𝑆𝑁𝑅)*+ =  𝐸𝐶𝑻𝑹𝑿⋅𝐸𝑆𝑁𝑅.+/   −𝑁𝑆𝑅𝑻𝑹𝑿            (2)


•  For an ideal device (NSRTRX=0 and ECTRX=1) the theoretical RSNR, is equal to the reference ESNR,
 ESNRref:

•  For typical modem implementations, RSNRase > ESNRref. Thus, the quality of a device (Transmit +
 Receive) may be quantified by the RSNR penalty, ΔRSNRTRX, due to implementation noise and eye-closure.



                                                                                                                                                                                                          9
                                                                                                        IEEE P802.3dj

## Page 10

ETCC Derivation (continued)


• ∆RSNR can be related to the EC, RSNR, and NSRTRX by:

   Δ𝑅𝑆𝑁𝑅234 = 10 ∗log10(𝑅𝑆𝑁𝑅567(𝐸𝐶234, 𝑁𝑆𝑅234)/𝐸𝑆𝑁𝑅.+/)  [dB]            (3)

  Δ𝑅𝑆𝑁𝑅234  includes contributions from both the Tx and Rx. ETCC  is defined by the Tx
Contribution ∆RSNRTx. The Tx only contributions are:
                                               01                                   01
    𝑅𝑆𝑁𝑅𝑨𝑺𝑬,𝑻𝒙=  𝐸𝐶𝑻𝑿⋅𝐸𝑆𝑁𝑅.+/   −𝑁𝑆𝑅𝑻𝑿                                      (4)

   𝐄𝐓𝐂𝐂= Δ𝑅𝑆𝑁𝑅𝑻𝑿= 10 ∗log10(𝑅𝑆𝑁𝑅𝑨𝑺𝑬,𝑻𝒙/𝑬𝑆𝑁𝑅𝒓𝒆𝒇).   [dB]                (5)

ECTRX and NSRTRX are measured using a noise loading procedure, based on captured waveforms,
as described in slide 11. A set of data relating ESNR to NSRASE is created, allowing a linear fit:

   𝐸𝑁𝑆𝑅= 𝐸𝐶𝑻𝑹𝑿𝑁𝑆𝑅𝑨𝑺𝑬+ 𝐸𝐶𝑻𝑹𝑿𝑁𝑆𝑅𝑻𝑹𝑿= 𝑎⋅𝑁𝑆𝑅𝑨𝑺𝑬+ 𝑏                        (6)





                                                                                                                                                                                                     10
                                                                                                        IEEE P802.3dj

## Page 11

ETCC Measurement


•  The ETCC calculation consists of the following procedural steps:
1.  1. A reference coherent receiver and a real-time sampling oscilloscope are used to acquire XI, XQ, YI and
  YQ digital waveforms.
2.  2. The sampled waveforms are processed using the reference receiver DSP algorithm described in section
   185.9 to estimate the BER with no added noise power, BER0, of the preconditioned test waveform from a
   given Tx under test (TUT).
3.  3. Add incremental, controlled amounts of white Gaussian noise (AWGN) with power Nvase,i to the TUT
   waveform and repeat the processing to estimate BERi. Repeat > 10 times with small enough noise
   increments such that BERi < BERref.
4.  4. For each BERi, calculate the ENSRi and NSRvase,i = Nvase,i/S, where S is the signal power of the captured
   dual-polarization digital waveform.
5.  5. Perform a linear fit to ENSRi(NSRvase,i):
       𝐸𝑁𝑆𝑅> = 𝑎⋅𝑁𝑆𝑅?)*+,> + 𝑏 resulting in a and b.
6.  6. From this fit, using Eq. 6
        𝐸𝐶𝑻𝑹𝑿 = a
        𝑁𝑆𝑅𝑻𝑹𝑿 = b / 𝐸𝐶𝑻𝑹𝑿



                                                                                                                                                                                                     11
                                                                                                        IEEE P802.3dj

## Page 12

ETCC Measurement (2)


1.  7. Determine the intrinsic Receiver noise power NSRRX, and ECRX of the calibrated coherent detector
   front-end via a measurement/calibration process, e.g., by using a known transmitter.
2.  8. Determine 𝑁𝑆𝑅𝑻𝑿 and 𝐸𝐶𝑻𝑿:
       𝑁𝑆𝑅𝑻𝑿= 𝑁𝑆𝑅𝑻𝑹𝑿 - 𝑁𝑆𝑅𝑹𝑿
        𝐸𝐶𝑻𝑿 = 𝐸𝐶𝑻3𝑿 / 𝐸𝐶3𝑿
3.  9. Using Equations 4 and 5, ETCC can be determined.





                                                                                                                                                                                                     12
                                                                                                        IEEE P802.3dj

## Page 13

ETCC Calculation – Overall flowchart





                               XI
                                                                                        Normative:                                                               for                                                                                    noise        a fitting                      XQ                   loading                                         ETCC(BERref)
              Sampled                                 on                                                               DSP             waveforms of                                                                   Informative:                                                                                                                                                                                                                                                                                   calculation                               YI                                                                                                     calculation              the TUT signal                         noise                                                                            ECTX and                                                                                                                                                        different powers                                                                                                                                   based                      YQ                                            NSRTX in dB;                                                                                                                                                   Offline                                                                  TQM                                                                                                    ETCC                  ETCC(BERref/10).                                                                    with                                                                                                       2-parameter                                                                                                               Virtual


                                                                              In ETCC(BERRef), BERref refers to the
Details of the procedure are presented in the following slides        FEC threshold

                                                                    BERref = 1.1E-2 for 800GBASE-LR1
                                                                    BERref = 2.0E-2 for 800GBASE-ER1


                                                                                                                                                                                                        13
                                                                                                           IEEE P802.3dj                      IEEE P802.3dj Optical / Logic Ad hoc Mtg                                                               Page 13

## Page 14

Summary



•  This contribution provides details of ETCC, intended for inclusion in 802.3dj D1.3


•  Additional details/definitions in the referenced contributions can be added with editorial license





                                                                                                                                                                                                     14
                                                                                                        IEEE P802.3dj

## Page 15

Thanks!





                                                                                                                                                                                                   15
                                                                                                     IEEE P802.3dj

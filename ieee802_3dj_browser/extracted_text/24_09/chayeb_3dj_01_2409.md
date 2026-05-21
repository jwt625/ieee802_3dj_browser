# Measureing RINxxOMA using an Oscilloscope

## Page 1

Measuring RINxxOMA using an Oscilloscope


IEEE 802.3 Interim Meeting – 802.3dj D1.2 Comment Resolution
Hamburg, Germany



Ahmad El-Chayeb - Keysight Technologies
Ryan Chodora - Keysight Technologies
John Johnson – Broadcom





                                                                                                                                                        1
                                                    IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

## Page 2

RINxxOMA - IEEE 802.3dj – Draft 1.1 - Clause 180.9.11


                                                                                                            IEEE 802.3dj – Draft 1.1



➢IEEE 802.3dj draft 1.1 Cl 180 defines RINxxOMA as:

                     𝑵𝟑+ 𝑵𝟎 𝟐/𝟒
    𝑹𝑰𝑵𝒙𝒙𝑶𝑴𝑨= 𝟏𝟎 𝒍𝒐𝒈𝟏𝟎                   ൗ                             𝒅𝑩𝑯𝒛                          𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐 × 𝑩𝑾𝑵

➢Comment # 408 suggests changing the numerator from

  𝑵𝟑+ 𝑵𝟎 𝟐/𝟒 to 𝑵𝟑𝟐+ 𝑵𝟎𝟐/𝟐

➢This approach uses RSS average to calculate the electrical

  noise power from the optical noise power of the two levels,

  RN3 and RN0





                                                                                                                                                       2
                                                   IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

## Page 3

Original RINxxOMA - IEEE Std 802.3ae   - 2002 - Clause 52.9.6.3

➢Laser intensity fluctuations can create noise that exceeds                            IEEE Std 802.3aeTM - 2022

  the thermal noise of the load impedance and/or the shot

  noise of the photodetector

➢The original RINxxOMA was measured on a square wave
  with an O/E and an electrical power meter

➢RINxxOMA test procedure was defined in clause 52.9.6.3                                                             𝑃𝑁
                                              𝑅𝐼𝑁 𝑂𝑀𝐴=  in IEEE 802.3aeTM – 2002                                                      𝑃𝑀 × 𝐵𝑊𝑁

➢Some modules’ transmitters can’t be operated without
  modulation                                                     𝑃𝑁
                                    𝑅𝐼𝑁𝑥𝑥𝑂𝑀𝐴= 10𝑙𝑜𝑔10             ൗ                                                     𝑑𝐵𝐻𝑧                                                      𝑃𝑀 × 𝐵𝑊𝑁
➢Proposal to measure RINxxOMA on the same
                                                                       Where:  oscilloscopes used to measure TDECQ in
                                                                   PN = Electrical noise power in Watts with modulation off
  johnson_3j_03a_2405                                                               PM = Modulation power (observed in the load impedance)
                                                      BWN = Noise bandwidth of the measuring system (Hz)


                                                                                                                                                       3
                                                   IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

## Page 4

Measuring the Electrical Noise Power (PN) – Part 1

➢RIN measurements occur on unmodulated signals

➢RIN OMA measurements were historically a two-step

  process measured on both modulated and unmodulated

  signals

➢To translate this measurement to a single step process

  on an oscilloscope, we need to approximate the

  electrical noise power that would have been measured

  on the unmodulated signal.

➢If the unmodulated signal was assumed to be at the

  average power level (Pavg) of the modulated signal, then
                                                                                 Conceptual difference between RIN (left) and RIN OMA (right)
  the optical noise power would be approximated as:                               (Top: Optical signal, Bottom: Noise Current)

                𝑹𝑵𝟏+ 𝑹𝑵𝟎
           𝑹𝑵𝒂𝒗𝒈=                      𝟐


                                                                                                                                                       4
                                                   IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

## Page 5

Measuring the Electrical Noise Power (PN) – Part 2


➢For a PAM4 signal, the RMS of the deviation from the mean
  optical power for the unmodulated signal (RNavg) can be
  described as:
                    𝑹𝑵𝟑+ 𝑹𝑵𝟎
                𝑹𝑵𝒂𝒗𝒈=
                           𝟐

  Where:

  RN3 = RMS of the deviation from the mean optical power measured at the P3 level

                                                                                 Conceptual difference between RIN (left) and RIN OMA (right)  RN0 = RMS of the deviation from the mean optical power measured at the P0 level
                                                                                                     (Top: Optical signal, Bottom: Noise Current)


➢This would yield an electrical noise power of:
            (𝑹𝑵𝟑+ 𝑹𝑵𝟎)    𝟏    𝟐                  𝟐   𝑷𝑵= 𝑹𝑳[𝒓𝒑𝒅               ]𝟐 =   𝒓𝒑𝒅 𝑹𝑳𝑹𝑵𝟑+ 𝑹𝑵𝟎
                  𝟐        𝟒

  Where:

  RL = Load resistance, impedance seen by the photodetector.                                                                              Measurement Path for Relative Intensity Noise (RIN)
   rpd = Responsivity of photodetector



                                                                                                                                                       5
                                                   IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

## Page 6

Measuring RINxxOMA using an Oscilloscope – IEEE 802.3 Method
➢The modulation power is defined as:
                    𝟏
              𝑷𝑴 =  𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓 𝟐 𝒓𝒑𝒅𝟐 𝑹𝑳                    𝟒

➢RIN OMA can then be expressed as:

                                      𝟏   𝟐                 𝟐                         𝟐
                    𝑷𝑵           𝟒 𝒓𝒑𝒅 𝑹𝑳𝑹𝑵𝟑+𝑹𝑵𝟎         𝑹𝑵𝟑+𝑹𝑵𝟎
   𝑹𝑰𝑵 𝑶𝑴𝑨=      = 𝟏
                                                   × 𝑩𝑾𝑵                𝑷𝑴 × 𝑩𝑾𝑵                             𝑩𝑾𝑵= 𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐                                   𝟒 𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐 𝒓𝒑𝒅𝟐 𝑹𝑳 ×

➢Therefore; RINxxOMA can be defined as:

                                     𝑹𝑵𝟑+𝑹𝑵𝟎 𝟐         𝑹𝑰𝑵𝒙𝒙𝑶𝑴𝑨= 𝟏𝟎 𝒍𝒐𝒈𝟏𝟎           𝒅𝑩𝑯𝒛Τ                                           𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐 × 𝑩𝑾𝑵

➢This is what is currently implemented in FlexDCA when the “IEEE 802.3”
  method is selected

➢This is a factor of 4 different than the current definition of RINxxOMA in
  802.3dj draft 1.1 (also legacy method)
                         𝑹𝑵𝟑+ 𝑹𝑵𝟎 𝟐/𝟒
         𝑹𝑰𝑵𝒙𝒙𝑶𝑴𝑨= 𝟏𝟎 𝒍𝒐𝒈𝟏𝟎                   ൗ                                 𝒅𝑩𝑯𝒛                                𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐 × 𝑩𝑾𝑵




                                                                                                                                                       6
                                                   IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

## Page 7

Measuring RINxxOMA using an Oscilloscope – Comment Method

➢Using the RSS average of optical noise is an acceptable approach

➢This approach does not match the original RINxxOMA measuring PN on an unmodulated signal

➢If the electrical noise power is defined as an RSS average of noise, then:
                              𝑹𝑵𝟑𝟐+ 𝑹𝑵𝟎𝟐
                𝑷𝑵= 𝒓𝒑𝒅𝟐 𝑹𝑳
                                    𝟐

➢Modulation power is defined as:
                          𝟏
                   𝑷𝑴 =  𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓 𝟐 𝒓𝒑𝒅𝟐 𝑹𝑳
                          𝟒

➢RIN OMA can then be expressed as:

                                              𝟏
                                            𝒓𝒑𝒅𝟐 𝑹𝑳𝑹𝑵𝟑 𝟐+𝑹𝑵𝟎𝟐     𝟐𝑹𝑵𝟑 𝟐+ 𝑹𝑵𝟎 𝟐                                              𝟐                           𝑷𝑵
        𝑹𝑰𝑵 𝑶𝑴𝑨=      = 𝟏            =
                      𝑷𝑴 × 𝑩𝑾𝑵                                            𝟒 𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐 𝒓𝒑𝒅𝟐 𝑹𝑳 × 𝑩𝑾𝑵    𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐 × 𝑩𝑾𝑵

➢That leads to a RINxxOMA that can be defined as:

                                     𝟐𝑹𝑵𝟑 𝟐+ 𝑹𝑵𝟎 𝟐
             𝑹𝑰𝑵𝒙𝒙𝑶𝑴𝑨= 𝟏𝟎 𝒍𝒐𝒈𝟏𝟎            𝒅𝑩𝑯𝒛Τ                                                   𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐 × 𝑩𝑾𝑵

➢Therefore, RINxxOMA is a factor of 4 different from the proposed definition in comment #408



                                                                                                                                                       7
                                                   IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

## Page 8

Measuring the Electrical Noise Power (PN)

➢The RINxxOMA definition is dependent on the interpretation
  of the electrical noise power (PN)

➢Both definitions (averaging and RSS averaging RN3 and
  RN0) will lead to a very similar RINxxOMA value at the OER
  range of IEEE 802.3dj (> 3.5dB)

➢The current definition, using (RN3 + RN0)/2 to calculate the
  electrical noise power, is a closer match to the original
  definition of PN in IEEE Std 802.3aeTM - 2002

➢Using an RSS average is also an acceptable approach;
  however, it does not match the historic RINxxOMA
  measurement used for many years now

➢We recommend sticking to the current definition and
  dropping the /4 factor from the current draft

➢Therefore; RINxxOMA should be defined as:

                              𝑹𝑵𝟑+𝑹𝑵𝟎 𝟐   𝑹𝑰𝑵𝒙𝒙𝑶𝑴𝑨= 𝟏𝟎 𝒍𝒐𝒈𝟏𝟎           𝒅𝑩𝑯𝒛Τ                                  𝑶𝑴𝑨𝒐𝒖𝒕𝒆𝒓𝟐 × 𝑩𝑾𝑵

                                                                                                                                                         8
                                                     IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

## Page 9

Thank You





                                                                                                                                                      9
                                                 IEEE Interim Meeting - 802.3dj D1.2 Comment Resolution - Measuring RINxxOMA

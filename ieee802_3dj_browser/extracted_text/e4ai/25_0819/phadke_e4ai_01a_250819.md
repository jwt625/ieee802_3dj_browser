# Modifications and Enhancements to EIPS

## Page 1

Modifications and
Enhancements to EIPS
 Rohan Phadke, Arista Networks
 Jason Chan, Arista Networks
 Jim Weaver, Arista Networks
 Rev01 – Aug 19, 2025

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 1

## Page 2

Supporters

• John Calvin, Keysight
• Scott Sommers, Molex
• Sam Kocsis, Amphenol

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 2

## Page 3

Introduction

• phadke_e4ai_01_250624 [1] discusses:
 • The impact of skew tolerance on 448G modulation selection
 • Cable assembly skew as the limiting factor
 • The need for an industry standard metric for cable suppliers to characterize skew
• Various skew metrics exist (see M. Lai, et al. [2] and H. Dsilva, et al. [5]) but
 they all have limitations
 • TDR/TDT – results dependent on reference voltage choice
 • IEEE 802.3 SCD21-SDD21 mask – does not allow for frequency band margin tradeoffs
 • Signal to AC common-mode noise ratio (SCMR) – results dependent on DER threshold
 choice and characteristics of noise sources external to the DUT
 • Effective Intrapair Skew (EIPS) – no dependencies but has limitations as-is today
• This contribution will focus on EIPS because it seems the most promising
 • It has already been deployed for PCIe 5.0/6.0 cable assembly production testing
 • It has no dependencies and its limitations can be addressed

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 3

## Page 4

Outline

• EIPS overview
• EIPS limitations
• EIPS modifications
• Fixture deskew enhancements

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 4

## Page 5

EIPS overview

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 5

## Page 6

EIPS algorithm

 Ingress DUT Egress

 [P] Port 1 Port 2 [P]1. Calculate 𝑠𝑘𝑒𝑤(𝑓) from
 modified mixed-mode S- [N] Port 3 Port 4 [N]
 parameters
 𝑆2ⅆ1 = 1Τ 2 ∙𝑆21 −𝑆23
2. Define normalized weighting 𝑆4ⅆ1 = 1Τ 2 ∙𝑆43 −𝑆41
 function 𝑊(𝑓) based on: 𝑠𝑘𝑒𝑤𝑓= −∠𝑆2ⅆ1 −∠𝑆4ⅆ1 /2𝜋𝑓
 • DUT SCD21 mode conversion
 • PSD of a random bit sequence of 𝑊𝑓= ⅆ𝑏𝑆𝐶𝐷21,𝑎𝑣𝑒𝑠𝑘𝑒𝑤−ⅆ𝑏𝑆𝐶𝐷21,0𝑠𝑘𝑒𝑤 ∙𝑃𝑆𝐷
 ׬𝑓𝑚𝑎𝑥ⅆ𝑏𝑆𝐶𝐷21,𝑎𝑣𝑒𝑠𝑘𝑒𝑤−ⅆ𝑏𝑆𝐶𝐷21,0𝑠𝑘𝑒𝑤 ∙𝑃𝑆𝐷ⅆ𝑓 𝑓𝑚𝑖𝑛 the given HSD signaling

 𝑓 1 13. Calculate EIPS 𝑃𝑆𝐷= 𝑠𝑖𝑛𝑐2 ∙ ∙
 𝑓𝑚𝑎𝑥 𝑓𝑏 1 + 𝑓/𝑓𝑟8 1 + 𝑓/𝑓𝑡4
 𝐸𝐼𝑃𝑆= න 𝑊𝑓∙𝑠𝑘𝑒𝑤𝑓 ⅆ𝑓
 𝑓𝑚𝑖𝑛

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 6

## Page 7

EIPS dimensional analysis

 [𝑟𝑎𝑑]
 −∠𝑆2ⅆ1 −(−∠𝑆4ⅆ1) [𝑟𝑎ⅆ] 1
⚫ 𝑠𝑘𝑒𝑤𝑓= ⟹ = = [𝑠𝑒𝑐]
 2𝜋ด ∙ณ𝑓 𝑟𝑎ⅆ∙[𝐻𝑧] [𝐻𝑧]
 [𝑟𝑎𝑑] [𝐻𝑧]

 𝑓 1 1⚫ 𝑃𝑆𝐷= 𝑠𝑖𝑛𝑐2 ∙ ∙ ⟹𝑣𝑜𝑙𝑡2 (normalized)
 𝑓𝑏 1 + 𝑓/𝑓𝑟8 1 + 𝑓/𝑓𝑡4 [𝐻𝑧]

 𝑢𝑛𝑖𝑡𝑙𝑒𝑠𝑠 𝑣𝑜𝑙𝑡2/[𝐻𝑧] 𝑣𝑜𝑙𝑡2
 ฑ ⅆ𝑏𝑆𝐶𝐷21,𝑎𝑣𝑒𝑠𝑘𝑒𝑤−ⅆ𝑏𝑆𝐶𝐷21,0𝑠𝑘𝑒𝑤 ∙ 𝑃𝑆𝐷 𝐻𝑧 1
⚫ 𝑊𝑓= ⟹ =
 𝑣𝑜𝑙𝑡2 [𝐻𝑧] ׬ 𝑓𝑚𝑎𝑥ⅆ𝑏𝑆𝐶𝐷21,𝑎𝑣𝑒𝑠𝑘𝑒𝑤−ⅆ𝑏𝑆𝐶𝐷21,0𝑠𝑘𝑒𝑤 ∙ 𝑃𝑆𝐷ถ ⅆ𝑓ด ∙[𝐻𝑧] 𝑓𝑚𝑖𝑛 𝐻𝑧 𝑢𝑛𝑖𝑡𝑙𝑒𝑠𝑠 𝑣𝑜𝑙𝑡2/[𝐻𝑧] [𝐻𝑧]

 𝑓𝑚𝑎𝑥 1
⚫ 𝐸𝐼𝑃𝑆= න 𝑊𝑓 ∙𝑠𝑘𝑒𝑤𝑓 ⅆ𝑓ด ⟹ ∙𝑠𝑒𝑐∙𝐻𝑧= [𝑠𝑒𝑐] ✓ [𝐻𝑧] 𝑓𝑚𝑖𝑛 1/[𝐻𝑧] [𝑠𝑒𝑐] [𝐻𝑧]

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 7

## Page 8

EIPS limitations

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 8

## Page 9

Limitation #1 – ignoring skew polarity

• M. Lai, et al. [2] original skew FOM decomposes 𝑠𝑘𝑒𝑤(𝑓) into its magnitude 𝑠𝑘𝑒𝑤(𝑓) and
 polarity 𝑠𝑖𝑔𝑛(𝑠𝑘𝑒𝑤𝑓), then integrates it with an unnormalized weighting function 𝑊(𝑓) –
 note the unconventional ordering of integration terms
 𝑓𝑏
 𝐹𝑂𝑀𝑠𝑘𝑒𝑤= 𝑠𝑖𝑔𝑛(𝑠𝑘𝑒𝑤𝑓) ∙ⅆ𝑓 ∙෍ 𝑊𝑓∙𝑠𝑘𝑒𝑤𝑓
 𝑓𝑏 𝑓𝑚𝑖𝑛
• S. -J. Moon, et al. [3] leverages the skew FOM concept and normalizes 𝑊(𝑓) but in the
 process drops 𝑠𝑖𝑔𝑛(𝑠𝑘𝑒𝑤𝑓), thus integrating only skew magnitude and forcing EIPS ≥ 0
 𝑓𝑚𝑎𝑥
 𝐸𝐼𝑃𝑆= න 𝑊𝑓∙𝑠𝑘𝑒𝑤𝑓 ⅆ𝑓
 𝑓𝑚𝑖𝑛
• To fix this oversight, simply remove the abs(x) function so the EIPS integrand includes
 both skew magnitude and polarity
• Skew polarity cannot be ignored due to its impact on parameters like crosstalk (H. Dsilva, et
 al. [5])
• Ignoring skew polarity also impacts manufacturing yield, as explained in the following slides

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 9

## Page 10

Back to basics – Mean Value Theorem

The Mean Value Theorem for Integrals
 If 𝑓𝑥 is a continuous function on 𝑎, 𝑏, then there is a number 𝑐 in 𝑎, 𝑏 such that

 𝑏 1
 𝑓𝑐= 𝑏−𝑎න 𝑓(𝑥) ⅆ𝑥 𝑎
 𝑓𝑎𝑣𝑔

Rearranging this equation and comparing to the EIPS equation,

 𝑓𝑚𝑎𝑥
 𝐸𝐼𝑃𝑆 = න 𝑊𝑓∙𝑠𝑘𝑒𝑤𝑓 ⅆ𝑓
 𝑓𝑐 𝑏−𝑎 𝑓𝑚𝑖𝑛
 = ׬ 𝑏𝑓𝑥𝑑𝑥
 𝑓𝑎𝑣𝑔𝑏−𝑎 𝑎

 EIPS can be regarded as a scaled average of the weighted skew

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 10

## Page 11

abs(x) distorts the average value of a function

 Ignoring skew polarity causes EIPS values to be artificially biased higher

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 11

## Page 12

abs(x) distorts manufacturing statistics

 Step 1: Baseline – assume skew(f),
 and as a result EIPS, is normally
 Yield = 40% distributed and centered at 0 psec
 Step 2: Folded – abs(x) ignores skew(f)
 polarity – all probability mass for
 skew(f) < 0 is folded about 0 psec
 Yield = 68%
 Step 3: Distorted – abs(x) artificially
 biases EIPS values higher and forces
 EIPS ≥ 0 – probability mass shifts to
 the right and changes distribution
 shape relative to baseline

 Ignoring skew polarity artificially degrades yield and makes process centering difficult

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 12

## Page 13

Limitation #2 – unrealistic TX filter rise time

• The EIPS algorithm sets the TX Butterworth filter 20-80% rise time = 0.2*UI based on PCIe 5.0
 (32G NRZ)
• However, for 224G PAM-4 and 448G PAM-M, this is an unrealistic rise time
• Based on 224G PAM-4 COM config spreadsheets, a more appropriate TX filter rise time
 is 0.4*UI
• Note – the RX Butterworth filter bandwidth 𝑓𝑟 is trending towards 0.55*𝑓𝑏 instead of 0.75*𝑓𝑏
On this note:
• IEEE weighting filter TX/RX components represent the fact that TX/RX devices do not have
 unlimited bandwidth (S. Krooswyk, et al. [4])
• However, even under the most forgiving conditions, TX/RX filter bandwidths are still very high
 (𝑓𝑡 = 88 GHz and 𝑓𝑟 = 82 GHz)
 • 448G PAM-8 (longest UI), TX rise time = 0.4*UI (slowest RT) and RX bandwidth = 0.55*𝑓𝑏 (smallest BW)
• 𝑓𝑡 and 𝑓𝑟 are comparable to the bandwidths of high-end VNAs and real-time oscilloscopes!
• Food for thought – do these definitions still capture true TX/RX device behavior?

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 13

## Page 14

Limitation #3 – phase sign convention

 Ingress Egress
 P Port Port P

 Port Port

 Correct as per Euler’s formula Incorrect as per Euler’s formula

 ∆𝑡1 𝑓= −∠𝑆2ⅆ1/2𝜋𝑓 𝑆𝐶𝐷21 0𝑝𝑠𝑒𝑐 𝑠𝑘𝑒𝑤= 1/2 ∙(𝑆21 −𝑆23
 + 𝑆41 ∙𝑒𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑓−𝑆43 ∙𝑒𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑓) ∆𝑡2 𝑓= −∠𝑆4ⅆ1/2𝜋𝑓

 𝑆𝐶𝐷21 𝑎𝑣𝑒 𝑠𝑘𝑒𝑤= 1/2 ∙(𝑆21 −𝑆23
 𝑠𝑘𝑒𝑤𝑓= ∆𝑡1 𝑓−∆𝑡2 𝑓
 + 𝑆41 ∙𝑒𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑓 − 𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑎𝑣𝑒
 = −∠𝑆2ⅆ1 −∠𝑆4ⅆ1 /2𝜋𝑓
 − 𝑆43 ∙𝑒𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑓 − 𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑎𝑣𝑒)

 EIPS uses inconsistent phase sign convention

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 14

## Page 15

Back to basics – Euler’s formula
 Im
 Euler’s formula
 Fixed 𝑒𝑗𝜃= cos 𝜃+ 𝑗sin 𝜃
 𝜃
 Varying 𝑒𝑗𝜔𝑡= cos 𝜔𝑡+ 𝑗sin 𝜔𝑡 Re

 Phase sign convention
 Phase angles measured counterclockwise
 from the positive real axis are considered
 positive

 𝑓(𝑡) ℎ𝑡= 𝛿(𝑡−𝑡𝑑) 𝑓(𝑡−𝑡𝑑)
 Time delay corresponds to a Lossless delay line 𝑡𝑑 clockwise phase rotation
 𝐹(𝜔) 𝐻𝜔= 𝑒−𝑗𝜔𝑡𝑑 𝐹(𝜔)𝑒−𝑗𝜔𝑡𝑑
 Time delay corresponds to a −∠𝐻𝜔 −∠𝐻𝑓
 linear phase response with ∠𝐻𝜔= −𝜔𝑡𝑑⟹𝑡𝑑= =
 𝜔 2𝜋𝑓 negative slope
 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 15

## Page 16

Limitation #4 – MATLAB script errata

 MATLAB code Errata
 line number
 7 Skew Over Frequency calculation is missing a negative sign as per equations (3)-(5)
 9,10 The exponential term argument should be −𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑓 to be consistent with
 Euler’s formula phase sign convention; functionally correct due to missing negative
 sign in line 7
 20,21 The exponential term argument should be −−𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑎𝑣𝑒= +𝑗2𝜋𝑓∙𝑠𝑘𝑒𝑤𝑎𝑣𝑒 to be
 consistent with Euler’s formula phase sign convention; functionally correct due to
 missing negative sign in line 7
 29 Typo – 20*log10(abs(SCD)) should be 20*log10(abs(SCD_avesec)) as per the definition
 of 𝑊𝑓 in equation (6)

(For MATLAB code, see Appendix in S. -J. Moon, et al. [3])

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 16

## Page 17

EIPS modifications

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 17

## Page 18

List of modifications and enhancements

Modifications
• Removed abs(x) function from 𝑠𝑘𝑒𝑤(𝑓) and 𝑠𝑘𝑒𝑤𝑎𝑣𝑒 calculations
• Changed TX filter 20-80% rise time to 0.4*UI
 • RX filter bandwidth unchanged, kept at legacy 0.75*𝑓𝑏
• Resolved phase sign convention inconsistency
• Fixed errata

Enhancements (vectorized for computational efficiency)
• Physically consistent fixture deskew capability on both ingress/egress sides
 • Discussed further in the next section

Modified EIPS MATLAB script P-code available upon request

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 18

## Page 19

Modified EIPS validation methodology

• Channels – must be impedance matched and low loss to prevent rise time degradation
 • Sanity check – VNA mechanical cal kit thru
 • C2M channels TP0 to TP1a – gore_3dj_elec_02_231026 (see gore_3dj_elec_01_231026 [7])
 • Channels break down around 80 GHz, so best suited for 224G PAM-4
• Tools – benchmark apples-to-apples at 224G PAM-4
 • PLTS set up using modified mixed-mode S-parameters to match EIPS methodology

 Tool input variable 20-80% TX filter rise time RX filter bandwidth
 Intel EIPS tool v2.0 Nyquist frequency 0.2*UI 1.5x Nyquist
 = 53.125 GHz = 1.882 psec = 79.6875 GHz
 Arista modified EIPS Baud rate 0.4*UI 0.75x baud rate
 script v1.0 = 106.25 GBaud = 3.765 psec = 79.6875 GHz
 PLTS 110 GHz s4p file 3.765 psec -
 *Intel tool .exe does not allow rise time adjustment for apples-to-apples comparison

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 19

## Page 20

PLTS modified mixed-mode S-param setup

1 2 3

 Set rise time def’n to 20-80% Set DUT config to Diff-to-SE Plot differential TDT terms

4 5 6

 Flip TSD31 Measure skew (TSD21-TSD31_FLIPPED)
 Adjust Kaiser window beta IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 20

## Page 21

Channel description – VNA cal kit thru

 Ingress Egress
 1 Cal kit thru #1 2 P Port Port P
 3 Cal kit thru #2 4 Port Port

 Cal kit thru #1 Cal kit thru #2

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 21

## Page 22

Channel description – C2M baseline

 Ingress Egress
 P Port Port P

 Port Port

 (From gore_3dj_elec_01_231026 [7])

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 22

## Page 23

Channel description – C2M flipped

 Ingress Egress
 P Port Port P

 Port Port

 (From gore_3dj_elec_01_231026 [7])

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 23

## Page 24

Validation results – VNA cal kit thru

Cal kit definition (psec) Intel EIPS tool v2.0 (psec) Arista modified EIPS script v1.0 (psec) PLTS (psec)
 -4.796 4.79 -4.7912 -4.75

 • Skew magnitude – all tools
 have excellent agreement
 with cal kit definition,
 accurate to 0.1 psec
 • Skew polarity – PLTS and
 Arista script match cal kit
 definition, Intel tool does
 not

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 24

## Page 25

Validation results – C2M baseline

 Channel Intel EIPS tool v2.0 (psec) Arista modified EIPS script v1.0 (psec) PLTS (psec)
 C2M_TP1a_1_twskew_low_PCB-55_mm_FO-150_mm_thru 0.09 0.0913 0.14
 C2M_TP1a_2_twskew_med_PCB-55_mm_FO-150_mm_thru 0.48 0.4908 0.53
 C2M_TP1a_3_twskew_high_PCB-55_mm_FO-150_mm_thru 0.95 0.9684 0.95
 C2M_TP1a_4_twskew_low_PCB-60_mm_FO-200_mm_thru 0.09 0.0916 0.13
 C2M_TP1a_5_twskew_med_PCB-60_mm_FO-200_mm_thru 0.62 0.6340 0.62
 C2M_TP1a_6_twskew_high_PCB-60_mm_FO-200_mm_thru 1.24 1.2732 1.16
 C2M_TP1a_7_twskew_low_PCB-65_mm_FO-250_mm_thru 0.09 0.0853 <100fs
 C2M_TP1a_8_twskew_med_PCB-65_mm_FO-250_mm_thru 0.75 0.7751 0.69
 C2M_TP1a_9_twskew_high_PCB-65_mm_FO-250_mm_thru 1.54 1.5795 1.32
 C2M_TP1a_10_twskew_low_PCB-70_mm_FO-300_mm_thru 0.08 0.0776 <100fs
 C2M_TP1a_11_twskew_med_PCB-70_mm_FO-300_mm_thru 0.88 0.9115 0.75
 C2M_TP1a_12_twskew_high_PCB-70_mm_FO-300_mm_thru 1.81 1.8719 1.48
 C2M_TP1a_13_twskew_low_PCB-75_mm_FO-400_mm_thru 0.06 0.0580 <100fs
 C2M_TP1a_14_twskew_med_PCB-75_mm_FO-400_mm_thru 1.10 1.1581 0.89
 C2M_TP1a_15_twskew_high_PCB-75_mm_FO-400_mm_thru 2.25 2.3745 1.88
 C2M_TP1a_16_twskew_low_PCB-80_mm_FO-450_mm_thru 0.05 0.0414 -0.12
 C2M_TP1a_17_twskew_med_PCB-80_mm_FO-450_mm_thru 1.18 1.2623 1.03
 C2M_TP1a_18_twskew_high_PCB-80_mm_FO-450_mm_thru 2.44 2.6103 2.23

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 25

## Page 26

Validation results – C2M flipped

 Channel Intel EIPS tool v2.0 (psec) Arista modified EIPS script v1.0 (psec) PLTS (psec)
 C2M_TP1a_1_twskew_low_PCB-55_mm_FO-150_mm_thru 0.09 -0.0913 <100fs
 C2M_TP1a_2_twskew_med_PCB-55_mm_FO-150_mm_thru 0.48 -0.4908 -0.41
 C2M_TP1a_3_twskew_high_PCB-55_mm_FO-150_mm_thru 0.95 -0.9684 -0.83
 C2M_TP1a_4_twskew_low_PCB-60_mm_FO-200_mm_thru 0.09 -0.0916 <100fs
 C2M_TP1a_5_twskew_med_PCB-60_mm_FO-200_mm_thru 0.62 -0.6340 -0.52
 C2M_TP1a_6_twskew_high_PCB-60_mm_FO-200_mm_thru 1.24 -1.2732 -1.05
 C2M_TP1a_7_twskew_low_PCB-65_mm_FO-250_mm_thru 0.09 -0.0853 <100fs
 C2M_TP1a_8_twskew_med_PCB-65_mm_FO-250_mm_thru 0.75 -0.7751 -0.61
 C2M_TP1a_9_twskew_high_PCB-65_mm_FO-250_mm_thru 1.54 -1.5795 -1.24
 C2M_TP1a_10_twskew_low_PCB-70_mm_FO-300_mm_thru 0.08 -0.0776 <100fs
 C2M_TP1a_11_twskew_med_PCB-70_mm_FO-300_mm_thru 0.88 -0.9115 -0.70
 C2M_TP1a_12_twskew_high_PCB-70_mm_FO-300_mm_thru 1.81 -1.8719 -1.43
 C2M_TP1a_13_twskew_low_PCB-75_mm_FO-400_mm_thru 0.06 -0.0580 <100fs
 C2M_TP1a_14_twskew_med_PCB-75_mm_FO-400_mm_thru 1.10 -1.1581 -0.95
 C2M_TP1a_15_twskew_high_PCB-75_mm_FO-400_mm_thru 2.25 -2.3745 -1.93
 C2M_TP1a_16_twskew_low_PCB-80_mm_FO-450_mm_thru 0.05 -0.0414 <100fs
 C2M_TP1a_17_twskew_med_PCB-80_mm_FO-450_mm_thru 1.18 -1.2623 -1.21
 C2M_TP1a_18_twskew_high_PCB-80_mm_FO-450_mm_thru 2.44 -2.6103 -2.40

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 26

## Page 27

Fixture deskew enhancements

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 27

## Page 28

Limitations of current fixture deskew method

• Cable assembly (DUT) skew measurement frequently requires fixtures, which
 have their own skew
• In order to capture DUT-only skew, the fixture skew must be removed
• Cable assembly manufacturers follow the fixture deskew method outlined in
 Intel’s “PCIe Internal Cable Measurement Procedure Specification”, which is
 based on S. -J. Moon, et al. [6]
• This method artificially deskews by adding mathematical delays to only Port 3
 and Port 4 (diff pair N leg), thus altering only specific s4p matrix entries
• This method has two shortcomings:
 • Selective modification of s4p matrix fundamentally changes the 4-port network itself
 • Impact to S-parameter quality metrics unknown (passivity, reciprocity, causality)
 • In the case of negative fixture skew, negative delay must be added to the N leg
 • As per Euler’s formula phase sign convention, this is not normally physically realizable

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 28

## Page 29

Physically consistent fixture deskew method

• A simple solution to resolve these shortcomings is to emulate the VNA
 electrical delay function
• This method attaches lossless delay lines to all ports, and toggles P or N leg
 delay lines depending on required fixture deskew polarity
• Thus, the s4p remains intact and negative fixture skews are correctly handled

 Ingress Egress

 FIX 2 [P] [P] 𝑡𝑑1 1 𝑡𝑑2 +
 DUT
 + [N] 3 4 [N] 𝑡𝑑1 𝑡𝑑2 FIX

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 29

## Page 30

Example – positive fixture skew

 Ingress Egress 𝑡𝑑1
 𝑡𝑑2 P P
 𝑡𝑑1 + 𝑡𝑑2

 1 2 on’t care
 Unchanged

 1 2
 Existing PCIe approach Proposed VNA approach

 S11 S12 S13 S14 S11 S12 S13 S14
 S21 S22 S23 S24 S21 S22 S23 S24
 S31 S32 S33 S34 S31 S32 S33 S34
 S41 S42 S43 S44 S41 S42 S43 S44

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 30

## Page 31

Concluding remarks

• EIPS seems to be the most promising metric for cable assembly
 skew characterization
• This contribution introduced modifications to EIPS to overcome its
 current limitations
• This contribution also proposed a physically consistent fixture
 deskew method
• Modified EIPS MATLAB script P-code available upon request
• Follow-on discussions are welcome

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 31

## Page 32

Thank You

IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 32

## Page 33

References

1. https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0624/phadke_e4ai_01_250624.pdf
2. M. Lai, et al., “Skew metric and BER testing correlation for RZ/PAM signaling”,
 DesignCon 2019.
3. S. -J. Moon, et al., “Intra-Pair Skew Metric, EIPS (Effective Intra-Pair Skew)”, 0 IEEE 5th
 Workshop on Signal and Power Integrity (SPI), Siegen, Germany, 2021, pp. 1-4.
4. S. Krooswyk, et al., “Reflecting on Reflections: An Evaluation of ew and Standardized
 Metrics”, esignCon 0 .
5. H. silva, et al., “Comparing the ifferent Metrics of Intra-pair Skew in Tracking Channel
 Performance”, esignCon 0 .
6. S. -J. Moon, K. Wang and H. Dsilva, "Test Fixture Skew Removal for VNA Measurement,"
 2019 IEEE International Symposium on Electromagnetic Compatibility, Signal & Power
 Integrity (EMC+SIPI), New Orleans, LA, USA, 2019, pp. 40-44.
7. https://www.ieee802.org/3/dj/public/adhoc/electrical/23_1026/gore_3dj_elec_01_231026.
 pdf

 IEEE 802.3 New Ethernet Applications Ad Hoc Aug 19, 2025 33

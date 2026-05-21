# COM Reference Update v4.8 - March 2025

## Page 1

COM Reference Update v4.8
      – March 2025
Kent Lusted, Synopsys, IEEE P802.3dj Task Force Electrical Track Chair,
                   IEEE 802.3 COM Ad Hoc Chair
                       Rich Mellitz, Samtec





                                                IEEE P802.3dj Task Force, March 2025                                                   1

## Page 2

Overview for COM v4.8
• Commit requests:
Commit Request #    Submitter        Description                                   Proposed Disposition
4p7_1                Hossein Shakiba  • Quantization Noise Feature aligned to deferred     Accept
                                  commit request 4p6_5

4p7_2                Richard Mellitz    Align ICN with Clause 92                          Accept
4p7_3                Hossein Shakiba    fixed typo's and updated from                    Accept
                                   shakiba_3dj_COM_02_241001 to
                                   shakiba_3dj_COM_01_241029
4p7_4                Hossein Shakiba  A Follow-up to Quantization Noise Feature in COM   Accept
                                   MatlabCode
4p7_5                Hossein Shakiba  DER_DFE Equation in the “MLSE_U1_c_178A”       Accept
                                         function of the COM MatlabCode
4p7_6                Hossein Shakiba   Re-evaluation of DER_MLSE in COM                Accept
4p7_7                Rich Mellitz     Name change for main program from               Accept
                                     com_ieee8023_93a_version to
                                     com_ieee8023_version

                                                       IEEE P802.3dj Task Force, March 2025                                                       2

## Page 3

New Keywords for COM v4.8

• N_qn : number of bits.  If 0 do not apply quantization.
    • Default=0
    • Notes earlier version used the keyword ENOB
• N_qc : adc clipping probability
    • Default = 2 * DER0





                                                             IEEE P802.3dj Task Force, March 2025                                                   3

## Page 4

New Outputs for Quantization Noise Feature

• sgm_Q - adc_lsb/sqrt(12);
• sigma_before_clip- noise variance before clipping is applied
• peak_clip – adc clip voltage
• p2ptopsigma_clip – peak to peak clip voltage in terms of sigma





                                                             IEEE P802.3dj Task Force, March 2025                                                   4

## Page 5

Summary

• Participants are asked to use COM v4.8 code going forward
    • With these changes [4p7_1 : 4p7_7], COM v4.8beta3 = COM 4.8

• No configuration spreadsheets are included in the COM 4.8
  distribution
    • Item for future work and contributions
• Send bug reports or functional issues to Kent and Rich
    • Or bring them to the COM ad hoc





                                                             IEEE P802.3dj Task Force, March 2025                                                   5

## Page 6

BACKUP





                                                             IEEE P802.3dj Task Force, March 2025                                                   6

## Page 7

Change Management Guidelines





                      https://www.ieee802.org/3/dj/public/24_05/lusted_3dj_03_2405.pdf
                                                           IEEE P802.3dj Task Force, November 2024                                                 7

## Page 8

Request Dispositions





                      https://www.ieee802.org/3/dj/public/24_05/lusted_3dj_03_2405.pdf
                                                           IEEE P802.3dj Task Force, November 2024                                                 8

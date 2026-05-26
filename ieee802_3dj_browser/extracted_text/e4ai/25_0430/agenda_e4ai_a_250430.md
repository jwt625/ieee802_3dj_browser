# Agenda and General Information

## Page 1

When Entering Zoom Session

• Please make sure you have your full name and affiliation (in English
 Characters) noted in the Participants List when entering the meeting
• To Change
 • Right click on name in participants list
 • Click on Rename
 • Pop up window shows – enter info there
 • Hit Change
 • Failure to do so will result in you being expelled from call in accordance with
 802.3 Rules

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 1

## Page 2

Agenda and General Information –
 IEEE 802.3 NEA Ad hoc
 “802.3 Ethernet for AI” Assessment”

 John D’Ambrosia
 Futurewei, U.S. Subsidiary of Huawei
 30 April 2025
 Electronic Meeting

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 2

## Page 3

Agenda
• Approval of Agenda
• Approval of Minutes (28 Mar 2025) – https://www.ieee802.org/3/ad_hoc/E4AI/public/25_0327/minutes_e4ai_250327_unapproved.pdf
• IEEE SA Policies (See Slides 13 – 20)
 • IEEE SA Pre-PAR Patent Policy
 • IEEE SA Copyright Policy
 • IEEE SA Participation Policy
• IEEE 802.3 NEA “Ethernet for AI” Assessment Information
• Meeting Decorum
• Ground Rules
• Important Bylaws, Rules, and References
• IEEE 802.3 NEA Ad Hoc Background (See Appendix)
• IEEE 802.3 COM Ad hoc Status
• Future Meetings
• Presentations
 • 448G Scenarios in Scale-up Optics – Ram Huggahali (Microsoft)
 • Next Generation IO Enabling 400Gbps C2M and CR Channels – Nathan Tracy (TE Connectivity)
 • Measured 400 Gb/s per lane channel files – Andrew Josephson, Brandon Gore, Rich Mellitz (Samtec)
 • Channels for determining 448G performance requirements – Vivek Shah (Molex)
 • Path to successful and rapid 400G projects in Ethernet networking industry - Kent Lusted (Synopsys), Mark Nowell (Cisco), John D’Ambrosia (Futurewei,
 U.S. Subsidiary of Huawei)
 • Initial Thoughts on E4AI PHYs and Interfaces, by Phase - Kent Lusted (Synopsys) and Mark Nowell (Cisco)
• Discussion

 30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 3

## Page 4

IEEE SA Policies

All meeting participants should review the following documents prior to participation in an interim
meeting teleconference:
 • IEEE SA PREPAR policy
 • IEEE SA Copyright Policy
 • IEEE SA Participation Policy

• See slides #13-20

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 4

## Page 5

IEEE 802.3 NEA “Ethernet for AI” Assessment
• Chair, Assessment Activity
 • John D’Ambrosia
• Home Page - https://www.ieee802.org/3/ad_hoc/E4AI/index.html
• Reflector Information –
 https://www.ieee802.org/3/ad_hoc/E4AI/reflector.html
 • Please join reflector if you have not done so yet

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 5

## Page 6

What are the Different Interconnect Requirements?

 Backplane AUI Cu Cable SMF IMDD SMF IMDD SMF (+cabled (C2C / C2M) (PSM) (WDM) Coherent backplanes)

Front –End X X ? ? ? ?

Backend Scale-up X X ? ? ? ?

Backend Scale-out X X ? ? ? ?

 “Inside the box” “Box-to-box”

 • Front-end networks leverage IEEE 802.3 Ethernet. Additional needs?
 • Assumed that all networks will need “inside the box interconnect”
 • What are the box-to-box interconnect reach requirements for each network?
 • Priority for development?

 • Identify latency performance requirements for each network

 30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 6

## Page 7

Meeting Decorum
 
 • An officer is permitted to make an audio or slideshow recording of this meeting exclusively for
 the purpose of generating minutes which shall not be copied or distributed. IEEE 802.3 meetings
 do not use this option. Recording of the proceedings by any other participant or observer, in part
 or in whole, via any means, is prohibited. (Feb 2023 IEEE-SA Standards Board Ops Manual
 5.3.3.2)
 • Press (i.e., anyone reporting publicly on this meeting) are to announce their presence (Feb 2023
 IEEE-SA Standards Board Ops Manual 5.3.3.3)
 • Cell phone ringers off
 • Please observe proper decorum in meetings
 • Please mute your self when not speaking
 • Please do not turn on video

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 7

## Page 8

Ground Rules

• Based upon IEEE 802.3 Rules
 • Foundation based upon Robert’s Rules of Order
 • Anyone in the room may speak
 • Anyone in the room may vote (Ad hoc can’t do motions)
• RESPECT… give it, get it
• NO product pitches
• NO corporate pitches
• NO prices!!!
 • This includes costs, ASPs, etc. no matter what the currency
• NO restrictive notices

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 8

## Page 9

Important Bylaws, Rules, and References
 • IEEE-SA Operations Manual
 http://standards.ieee.org/develop/policies/sa_opman/
 • IEEE-SA Standards Board Bylaws
 http://standards.ieee.org/develop/policies/bylaws/
 • IEEE-SA Standards Board Operations Manual
 http://standards.ieee.org/develop/policies/opman/
 • IEEE 802 LAN/MAN Standards Committee (LMSC) Policies and Procedures
 https://ieee.app.box.com/v/PandP-LMSC
 • IEEE 802 LAN/MAN Standards Committee (LMSC) Operations Manual
 http://www.ieee802.org/devdocs.shtml
 • IEEE 802 LAN/MAN Standards Committee (LMSC) Working Group (WG) Policies and
 Procedures
 http://www.ieee802.org/devdocs.shtml
 • IEEE 802.3 Working Group Operating Rules
 http://ieee802.org/3/rules/P802_3_rules.pdf
 • “Promoting Competition and Innovation: What You Need to Know about the IEEE Standards
 Association's Antitrust and Competition Policy”
 http://standards.ieee.org/develop/policies/antitrust.pdf

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 9

## Page 10

IEEE 802.3 COM Ad hoc Status

• Chair – Kent Lusted
• Webpage - https://www.ieee802.org/3/ad_hoc/COM/index.html
• Charter –
 The IEEE 802.3 Working Group Chair has established an ad hoc regarding the IEEE
 802.3 Channel Operating Margin (COM) Tier 3 open source project approved by IEEE-
 SA OSCOM on 19 December 2024.
• Reflector - https://www.ieee802.org/3/ad_hoc/COM/reflector.html
• Status
 • Initial code commit completed. repository is now publicly visible
 • Working on documentation for accessing code and establishing forks for changes
 • Ad hoc meeting at the May interim meeting. Details to be announced
 • Code change processes in development

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 10

## Page 11

Future Meetings (All NEA Activities)

• Access Information – IEEE 802.3 Call and Meeting Calendar:
 • https://www.ieee802.org/3/calendar.html
• IEEE 802.3 May 2025 Interim
 • NEA –
 • 5/12, 7 – 9 pm CT - 200G/wavelength optical PMDs CFI Consensus Building - Mabud Choudhury
 • 5/13, 7 – 9pm CT - Ethernet Metadata Services – David Ofelt
• NEA – 22 May 2025, 10am to 11am, ET
 • Explore developing a CFI for Optical PHYs for Optical Circuit Switching (OCS) – Frank Effenberger
• E4AI – 29 May 2025, 9am to 1pm, ET
 • Announcement - https://www.ieee802.org/3/ad_hoc/E4AI/email/msg00021.html
 • The agenda for this meeting will be the consideration of presentations analyzing channel data submitted to
 the Assessment activity.

• Future meetings pending contributions and will be scheduled as needed
• Individuals interested in requesting presentation time should contact John D’Ambrosia.

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 11

## Page 12

Thank you!

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 12

## Page 13

IEEE SA Policies

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 13

## Page 14

Guidelines for IEEE SA Meetings
 •All IEEE SA standards meetings shall be conducted in compliance with all applicable laws, including antitrust and
 competition laws.
 •Don’t discuss the interpretation, validity, or essentiality of patents/patent claims.
 •Don’t discuss specific license rates, terms, or conditions.
 costs of different technical approaches that include relative costs of patent licensing terms may be •Relative discussed in standards development meetings.
 •Technical considerations remain the primary focus.
 •Don’t discuss or engage in the fixing of product prices, allocation of customers, or division of sales markets.
 •Don’t discuss the status or substance of ongoing or threatened litigation.
 •Don’t be silent if inappropriate topics are discussed. Formally object to the discussion immediately.
 • --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
 • For more details, see IEEE SA Standards Board Operations Manual, clause 5.3.10 and
 Antitrust and Competition Policy: What You Need to Know at
 http://standards.ieee.org/develop/policies/antitrust.pdf
 • If you have questions, contact the IEEE SA Standards Board Patent
 Committee Administrator at patcom@ieee.org

 08 June 2021

 27 Feb 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 14

## Page 15

Instructions for Chairs of
 standards development activities
 • At the beginning of each standards development
 meeting the chair or a designee is to:

 Show the following slides (or provide them beforehand) •
 Advise the standards development group participants that: •
 IEEE SA’s copyright policy is described in Clause 7 of the IEEE SA •
 Standards Board Bylaws and Clause 6.1 of the IEEE SA Standards Board
 Operations Manual;
 Any material submitted during standards development, whether verbal, •
 recorded, or in written form, is a Contribution and shall comply with
 the IEEE SA Copyright Policy;
 Instruct the Secretary to record in the minutes of the relevant meeting: •
 That the foregoing information was provided and that the copyright •
 slides were shown (or provided beforehand).

27 Feb 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 15

## Page 16

IEEE SA Copyright Policy

• By participating in this activity, you agree to comply with the IEEE Code of Ethics,
 all applicable laws, and all IEEE policies and procedures including, but not limited
 to, the IEEE SA Copyright Policy.

 Previously Published material (copyright assertion indicated) shall not be presented/submitted •
 to the Working Group nor incorporated into a Working Group draft unless permission is
 granted.
 Prior to presentation or submission, you shall notify the Working Group Chair of previously •
 Published material and should assist the Chair in obtaining copyright permission acceptable to
 IEEE SA.
 For material that is not previously Published, IEEE is automatically granted a license to use any •
 material that is presented or submitted.

27 Feb 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 16

## Page 17

IEEE SA Copyright Policy

 The IEEE SA Copyright Policy is described in the IEEE SA Standards•
 Board Bylaws and IEEE SA Standards Board Operations Manual
 • IEEE SA Copyright Policy, see Clause 7 of the IEEE SA Standards Board Bylaws
 https://standards.ieee.org/about/policies/bylaws/sect6-7.html#7
 • Clause 6.1 of the IEEE SA Standards Board Operations Manual
 https://standards.ieee.org/about/policies/opman/sect6.html
 • IEEE SA Copyright Permission
 https://standards.ieee.org/content/dam/ieee-standards/standards/web/documents/other/permissionltrs.zip
 ･IEEE SA Copyright FAQs
 http://standards.ieee.org/faqs/copyrights
 • IEEE SA Best Practices for IEEE Standards Development
 http://standards.ieee.org/content/dam/ieeestandards/standards/web/documents/other/best_practices_for_ieee_standards_development_
 051215.pdf
 • Distribution of Draft Standards (see 6.1.3 of the SASB Operations Manual)
 https://standards.ieee.org/about/policies/opman/sect6.html

 27 Feb 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 17

## Page 18

Participant behavior in IEEE-SA activities is
guided by the IEEE Codes of Ethics & Conduct
 • All participants in IEEE-SA activities are expected to adhere to the core
 principles underlying the:
 • IEEE Code of Ethics
 • IEEE Code of Conduct
 • The core principles of the IEEE Codes of Ethics & Conduct are to:
 • Uphold the highest standards of integrity, responsible behavior, and ethical and
 professional conduct
 • Treat people fairly and with respect, to not engage in harassment, discrimination, or
 retaliation, and to protect people's privacy.
 • Avoid injuring others, their property, reputation, or employment by false or malicious
 action
 • The most recent versions of these Codes are available at
 http://www.ieee.org/about/corporate/governance

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 1818

## Page 19

Participants in the IEEE-SA “individual process” shall
act independently of others, including employers

 • The IEEE-SA Standards Board Bylaws require that “participants in the IEEE
 standards development individual process shall act based on their
 qualifications and experience”
 • This means participants:
 • Shall act & vote based on their personal & independent opinions derived from their
 expertise, knowledge, and qualifications
 • Shall not act or vote based on any obligation to or any direction from any other person
 or organization, including an employer or client, regardless of any external
 commitments, agreements, contracts, or orders
 • Shall not direct the actions or votes of other participants or retaliate against other
 participants for fulfilling their responsibility to act & vote based on their personal &
 independently developed opinions
 • By participating in standards activities using the “individual process”, you are
 deemed to accept these requirements; if you are unable to satisfy these
 requirements then you shall immediately cease any participation

 30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 1919

## Page 20

IEEE-SA standards activities shall allow the
fair & equitable consideration of all viewpoints
 • The IEEE-SA Standards Board Bylaws (clause 5.2.1.3) specifies that “the
 standards development process shall not be dominated by any single
 interest category, individual, or organization”
 • This means no participant may exercise “authority, leadership, or influence by
 reason of superior leverage, strength, or representation to the exclusion of fair and
 equitable consideration of other viewpoints” or “to hinder the progress of the
 standards development activity”
 • This rule applies equally to those participating in a standards
 development project and to that project’s leadership group
 • Any person who reasonably suspects that dominance is occurring in a
 standards development project is encouraged to bring the issue to the
 attention of the Standards Committee or the project’s IEEE-SA Program
 Manager

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 2020

## Page 21

Appendix
IEEE 802.3 NEA Ad hoc Background

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 21

## Page 22

IEEE 802.3 NEA Ad Hoc Information
• Ad Hoc Officers
 • Jon Lewis, IEEE 802.3 NEA Ad Hoc Chair
 • John D’Ambrosia, IEEE 802.3 NEA Ad Hoc Vice-Chair
• Home Page - http://www.ieee802.org/3/ad_hoc/ngrates/index.html
• Reflector Information –
 http://www.ieee802.org/3/ad_hoc/ngrates/reflector.html
• Approved ICAID – https://ieee802.org/3/ad_hoc/ngrates/IC15-005-
 06%20New%20Ethernet%20Applications%20ICAID%20Clean%20V
 ersion%20Approved%20241004_Redacted.pdf

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 22

## Page 23

Key Aspects of IEEE 802.3 NEA Ad Hoc

• Goals
 • Assess emerging requirements
 • identify gaps not currently addressed by IEEE 802.3 standards
 • Facilitate building industry consensus
• Note
 • Any individual with an in-scope activity can leverage this ad hoc. Contact
 ad hoc chair.
 • Does not supersede any existing rules or processes

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 23

## Page 24

IEEE 802.3 NEA Ad Hoc Output

• Multiple types of deliverables –
 • Will provide records of the meetings, including minutes and supporting
 presentations.
 • May be the creation of one or more consensus presentations that are
 used as the basis for one or more Call-for-Interests to study new areas.
 • May be the creation, as appropriate, of white papers documenting the
 findings of the IC activity.
• Groups need to provide guidance on their proposed output

30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 24

## Page 25

Requesting CFIs

 • IEEE 802.3 Ethernet Working Group Operations Manual, See Subclause 4.2
 • A SG is formed when enough interest has been identified for a particular area of study
 within the scope of the WG. The first step in the process is a call for interest. This can be
 made at the WG opening plenary by any member. Any request to make a call for interest
 shall be made to the WG Chair. This request shall be made at least 35 days in advance of
 the start of the WG plenary. A SG can then be initiated by vote of the WG and must be
 approved by the LMSC EC. During this approval process the LMSC EC decides whether a
 SG is within the scope of the WG, should be moved to another Working Group or should
 be set up as an Executive Committee Study Group (ECSG).
 • Translation:
 • Requests must be made by 802.3 Members, i.e. voting members, to the 802.3 WG Chair
 • Requests must be made 35 days in advance of the start of the WG Plenary (suggest using
 Sunday at start of Plenary week)
 • Approved by the 802.3 WG and then by the 802 EC
 • CONSENSUS BUILDING IS KEY

 30 Apr 2025 IEEE 802.3 NEA Ad hoc - Ethernet for AI Assessment 25

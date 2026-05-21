# Channel Operating Margin (COM) Code Pathway to Open Source – July Update

## Page 1

Channel Operating Margin
(COM) Code Pathway to Open
    Source – July Update
                Kent Lusted, Intel Corporation





                                              IEEE P802.3dj Task Force, July 2024                                                    1

## Page 2

Background

• IEEE Std. 802.3 and amendments normatively specify Channel Operating
 Margin (COM) via equations and methods in Annex 93A and 178A
     • This proposal would not impact the continued normative specification of COM
     through equations and methods in Annex 93A and 178A
• There have been and continue to be contributions of software code
  implementations of these equations and methods for participants to use
• The contributed COM software code implementation is being widely used
 by industry participants
• It is increasingly important to ensure that the “reference” code
 implementation is revision controlled, peer reviewed, cross checked, and
 bug free and maintained over time

                                                              IEEE P802.3dj Task Force, July 2024                                                    2

## Page 3

Directional Support

• Much of the Q&A on the

                                                                                                                                                      https://www.ieee802.org/3/dj/public/24_03/lusted_3dj_05_2403.pdf March Plenary presentation
 asked about the next level
  of details
• There was strong consensus
  within the P802.3dj Task
 Force to investigate an open
 source approach for the

                                                                                                                                                     https://www.ieee802.org/3/dj/public/24_03/motions_3cwdj_2403.pdf COM code





                                                              IEEE P802.3dj Task Force, July 2024                                                    3

## Page 4

A Path via IEEE SA Open Source

• Propose to use the IEEE SA BOG Open Source Committee (IEEE
 OSCom) framework for the COM code
    • https://standards.ieee.org/wp-
     content/uploads/import/documents/other/OSCOM_Operations_Manual.pdf
    • The IEEE Open Source Platform consists of the code and document
      repositories, license repositories, communication forums, Project
    management systems, and related administrative and end-user tools
     maintained by IEEE for the purpose of hosting Open Source Projects together
     with the associated governance mechanisms, support mechanisms, and other
      services offered to participants, users, and consumers of Open Source
      Projects.



                                                              IEEE P802.3dj Task Force, July 2024                                                    4

## Page 5

IEEE SA Open Source Repo Option

• Hosted by GitLab
    • https://opensource.ieee.org/
• Free IEEE web account to access
• Full suite of tools available to
 manage:
    • Access and responsibilities
    • Commit or merge requests
    • Forking, branching and merging
    • Issues and problems
    • Security


                                                              IEEE P802.3dj Task Force, July 2024                                                    5

## Page 6

IEEE OSCom Project Tiers





                     https://standards.ieee.org/wp-content/uploads/import/documents/other/OSCOM_Operations_Manual.pdf

Per IEEE SA OSCom Operations Manual Clause 2, “Open Source is incorporated into an IEEE standard if it
is normatively or informatively included as part of the text of the standard or cited in the standard.”


                                                                IEEE P802.3dj Task Force, July 2024                                                    6

## Page 7

IEEE SA OSCom Tier 4

• IEEE Volunteer roles:
     • IEEE Open Source Project Lead
           • Responsible for the vitality, organization, development, evaluation, operation, security, and
          maintenance of an IEEE Open Source Project.
           •  Shall be an Officer of the Standards Committee or Working Group responsible for the Project
     • Contributor
           • Any person who submits any material to an IEEE Open Source Project
           • Every Contributor is required to obtain an IEEE account that requires agreeing to the IEEE
         Code of Ethics and the IEEE Code of Conduct
           • IEEE membership is not required to be a Contributor
     • Maintainer
           • Authority to commit (save changes) to the IEEE code and document repository
           •  Shall also be IEEE members of any grade and a member of IEEE SA

                                                              IEEE P802.3dj Task Force, July 2024                                                    7

## Page 8

Tier 4 Project Form (1/6)





                                Adam Healey





                                                              IEEE P802.3dj Task Force, July 2024                                                    8

## Page 9

(2/6)
                                                   IEEE Std. 802.3 Channel Operating Margin (COM) Code


                                                              IEEE Std. 802.3





                           Defines Ethernet local area network operation for selected speeds of
                          operation from 1 Mb/s to 400 Gb/s using a common media access
                            control (MAC) specification and management information base (MIB).





                                                              IEEE P802.3dj Task Force, July 2024                                                    9

## Page 10

(3/6)

                             Reference software code implementations of the Channel Operating
                           Margin (COM) equations and methods in IEEE 802.3 Annex 93A and
                           178A.  It will also provide branch support to enable the development of
                      new features and new capabilities for IEEE 802.3 participant use.



                          The contributed COM software code implementation is being
                             widely used by industry participants





                                                              IEEE P802.3dj Task Force, July 2024                                                   10

## Page 11

(4/6)


                       none





                        Not applicable





                                                              IEEE P802.3dj Task Force, July 2024                                                   11

## Page 12

(5/6)


                         BSD 3 clause




                           By the IEEE 802.3 Working Group





                                                              IEEE P802.3dj Task Force, July 2024                                                   12

## Page 13

(6/6)


                         The contributed COM software code implementation is being widely used
                          by industry participants for the development of IEEE Std. 802.3
                                 specifications. The IEEE SA Open Source platform provides a viable
                             platform for the development of the code in an open source manner.





                                                              IEEE P802.3dj Task Force, July 2024                                                   13

## Page 14

COM Code Work Flows

• There are three predominant workflows of COM that need to be
  considered in the solution
     • Development - Fast and flexible
           • New features and new capabilities for IEEE 802.3 TF/SG use
           • Align with changes to draft specification, as the spec changes
     • Maintenance - Structured
           • Corrections to existing functions or code related to IEEE 802.3 Std.
           • Stable and “proven” releases
     • Adjacencies
           • Requests for features and capabilities beyond the IEEE 802.3 Std.
           • Workflow for this is TBD
• Developing proposed workflows for these. Draft proposal expected in
 September 2024


                                                              IEEE P802.3dj Task Force, July 2024                                                   14

## Page 15

Summary

• The normative COM specification remains the equations and methods
  in Annex 93A and 178A
    • This proposal would not impact the continued normative specification of
   COM through equations and methods in Annex 93A and 178A
• Plan to use IEEE SA Open Source, Tier 4
    • Welcome feedback on proposed responses to OSCom Tier 4 template
• Target September





                                                              IEEE P802.3dj Task Force, July 2024                                                   15

## Page 16

Thanks!





                                                              IEEE P802.3dj Task Force, July 2024                                                   16

## Page 17

Proposed Short-term COM Code Commit
Request Dispositions (WIP)
• Managed at the Task Force level via COM ad hoc for the short-term

• Proposed short-term disposition designations for COM code commit requests were
  leveraged from the IEEE SA Balloting and Comment Resolution Process Guidelines
     • https://standards.ieee.org/wp-content/uploads/import/governance/revcom/guidelines.pdf
• Disposition Designations:
     • Accepted: The group agreed exactly with the commit request and change proposed by the
       submitter.
     • Revised: The group agrees with the commit request (at least in part) and implements a change
       that is not exactly what the submitter proposed.
     • Rejected: The group does not agree to make the change, or cannot come to a consensus to make
      changes necessary to address the commit request
     • Deferred: The group is unable to review or implement the commit request within the specified
       timeline for the next release
     • Incomplete: The commit request is missing details.



                                                              IEEE P802.3dj Task Force, April 2024                                                   17

## Page 18

Proposed Short-term COM Code Change
Management Guidelines (WIP)
• Managed at the Task Force level via COM ad hoc for the short-term

• Steps
     1.  Requests for changes to the COM code are sent to Kent and Rich as a “Commit Request”
            •  Brief title, submitter, description of desired change, suggested remedy
     2.  Commit Requests are assigned a number associated with the COM version
            •  For tracking purposes
     3.  Commit Requests are introduced in the COM ad hoc
            •  Details are discussed, if time allows
            •  Specific code changes are provided to participants by website or reflector (TBD)
     4.   Participants review the Commit Request(s) offline between the COM ad hoc meetings
            • Use of the 3dj electrical track reflector is encouraged for discussion and debate on Commit Requests
     5.  A straw poll on a Commit Request is taken at a future COM ad hoc meeting to gauge
        support
            •   If there was support, then a Commit Request becomes part of the next formal COM code release


                                                              IEEE P802.3dj Task Force, July 2024                                                   18

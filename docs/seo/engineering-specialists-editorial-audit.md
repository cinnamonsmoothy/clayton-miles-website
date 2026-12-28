# Engineering specialist recruitment: editorial audit

Completed 28 December 2026. Covers the eleven specialist pages requested by the user. Changes are local and have not been published.

## Findings before the rewrite

The generator constructed most sections from a common sentence formula. Across the eleven rendered pages, the baseline audit found **36 distinct sentences shared between pages**, **20 shared paragraphs**, and **internal sentence repetition on all eleven pages**. These counts exclude location-navigation and region-control instructions and consider sentences of at least eight words.

Examples included the hero's “Tell us about your vacancy…” addition, the final introduction paragraph about salary and working arrangements, the entire comparison introduction, the comparison note and the same generic FAQ answers about timing, fees, coverage and contracts. Each page repeated its technical evidence paragraph in several sections. Nearly every introduction used the same “When comparing… recruitment agencies” construction.

The original metadata descriptions used the same sentence with a substituted specialism. Role lists lacked consistent junior-to-leadership coverage. Employer descriptions, geography and hiring-process text changed terminology without sufficiently changing the information provided.

The original generated pages are captured in [the baseline snapshot](engineering-specialists-before.json). It includes paragraph and heading text plus interface fingerprints, so the comparison is against the actual pre-rewrite content rather than a reconstructed baseline.

## Individual page review and resulting search intent

| Page | Original weakness | New commercial and technical focus | Boundary with neighbouring pages |
| --- | --- | --- | --- |
| Maintenance engineering | Repeated instructions to define equipment and assess experience; little explanation of the offer or shift independence. | Rota gaps, electrical/mechanical bias, breakdown diagnosis, planned maintenance, PLC diagnostics versus programming, CMMS records and reliability ownership. Technician through head-of-maintenance roles. | Owns ongoing production-asset maintenance and reliability. Mechanical and electrical pages own design, projects and commissioning. |
| Fire & Security | Generic system lists did not distinguish an installer, service engineer and commissioning hire. | Installed base, conventional/addressable alarms, IP CCTV, access control, panel training, commissioning access, service territory, standby and technical escalation. | Owns electronic fire/security installation, service and commissioning. Fire Safety owns assessment, advice and fire engineering. |
| HVAC | Broad HVAC language obscured equipment and qualification scope. | Splits and VRF/VRV, chillers, refrigeration, heating/ventilation, product training, relevant F-Gas scope and mobile service economics. | Owns specialist equipment engineering. Building Services owns coordinated M&E design/delivery; FM owns the estate/service model. |
| Precision Engineering & CNC | Operator, setter and programmer distinctions were mentioned but not developed into useful hiring questions. | Components, workholding, materials, tolerances, axes, controls, CAM, post-processing, simulation, prove-out and inspection ownership. Includes development appointments and workshop management. | Owns machining production roles. Manufacturing Engineering owns process, production, quality and improvement engineering. |
| Building Services | Blurred modelling, design authority, contractor delivery and operational responsibility. | Project stage, design calculations versus modelling, Revit, IES VE, consultancy/contractor differences, CIBSE commissioning guidance, MEP packages and BMS scope. | Owns engineering of building systems and technical projects. FM owns contracts, estate operations and occupiers. |
| Facilities Management | Building systems vocabulary substituted for a clear explanation of the employer's service model. | In-house versus outsourced delivery, occupiers, CAFM ownership, hard/soft services, suppliers, budgets, KPIs, SLAs, mobilisation and portfolio travel. | Owns service/estate responsibility. Related engineering pages own discipline-specific technical work. |
| Fire Safety | Generic qualifications and assessment wording could imply that broad credentials established suitability. | Building complexity, assessment versus fire-engineering design, report ownership, technical review, BS 8674 as a relevant framework, development supervision and passive-fire roles. | Owns risk assessment, advisory, engineering and programme responsibilities, not alarm servicing or general HSE. |
| Health & Safety | Acronym-driven coverage and generic questions hid differences between advisory, systems and leadership appointments. | Operational influence, management backing, NEBOSH qualification levels, ISO 45001/14001 scope, audits versus site work, and HSE/SHEQ/EHS/QHSE responsibility. | Owns workplace/operational safety and integrated systems. Fire risk and fire engineering stay on Fire Safety. |
| Mechanical Engineering | Repeated equipment/CAD references did not explain design ownership or the route into manufacturing. | CAD versus engineering judgement, drawings, GD&T, tolerance analysis, BOMs, design changes, prototypes, analysis review, fitting and workshop collaboration. | Owns product/equipment design, build and mechanical projects. Maintenance owns the recurring site-maintenance workload. |
| Electrical Engineering | General electrical experience and qualification wording lacked system boundaries. | Panels versus installations versus equipment, schematics, EPLAN/AutoCAD Electrical, design outputs, test responsibility, review and authorisation. | Owns electrical design/projects/test/commissioning. Maintenance owns production breakdowns; Building Services owns building M&E. |
| Manufacturing Engineering | Repeated process lists offered little help choosing among production, quality and improvement hires. | Bottlenecks, scrap, new-product introduction, tooling, line balance, OEE, capability, SPC, PFMEA, APQP/PPAP where relevant, implementation resources and output ownership. | Owns production/process/quality/improvement engineering and management. CNC owns machinists; Maintenance owns equipment upkeep. |

## What changed in the source

All eleven hero descriptions, introductions, section headings, role lists, comparison rows and notes, employer descriptions, process steps, geographic introductions, final CTA copy and FAQs are now authored explicitly in `tools/engineering_specialism_editorial.py`.

`tools/engineering_specialism_content.py` assembles that copy with stable structural data. It no longer generates editorial paragraphs by substituting industry terms into a prose template. `tools/engineering_specialism_structure.json` holds the existing role-anchor keys, related-service destinations and industry links. Shared rendering remains responsible for markup and components.

The same trust strip, navigation, related-service names and map instructions remain intentionally consistent. Permanent recruitment, no upfront fees and payment upon successful placement remain visible. The existing 48-hour CTA theme remains qualified as an aim for candidate introductions, not a promised appointment or start date.

## Technical references checked

Technical terminology is used to explain hiring scope, not to claim agency accreditation, certification, technical testing capability or guaranteed candidate credentials. Standards are not presented as blanket requirements for every role, and editions are not hard-coded into the copy.

- Maintenance and electrical responsibilities: [HSE maintenance guidance](https://www.hse.gov.uk/work-equipment-machinery/maintenance.htm) and [HSE work on electrical equipment](https://www.hse.gov.uk/Electricity/withequip.htm).
- HVAC credentials: [GOV.UK F-Gas qualification guidance](https://www.gov.uk/guidance/qualifications-required-to-work-on-equipment-containing-f-gas) and [registered gas engineer scope](https://www.regulated-professions.service.gov.uk/professions/registered-gas-engineer).
- Fire alarm scope: [BSI's BS 5839-1 description](https://landingpage.bsigroup.com/LandingPage/Undated?UPI=000000000000862786).
- CNC controls and programming: [HEIDENHAIN CNC controls](https://www.heidenhain.com/products/cnc-controls-and-digital-readouts/cnc-controls) and [Mastercam Mill-Turn](https://www.mastercam.com/solutions/products/mill-turn/).
- Building services tools and commissioning: [Autodesk MEP documentation](https://help.autodesk.com/view/RVT/2027/ENU/?guid=GUID-195C2C6C-5E2C-422E-A44D-FB3FDFDE276A), [IES Virtual Environment](https://www.iesve.com/software/virtual-environment), and [CIBSE Commissioning Codes](https://www.cibse.org/knowledge-research/knowledge-resources/engineering-guidance/cibse-commissioning-codes/).
- FM/CAFM terminology: [IWFM glossary](https://www.iwfm.org.uk/about/glossary.html).
- Fire-assessor competence boundaries: [IFE guidance on selecting assessors](https://www.ife.org.uk/Home/Membership/Professional-registration/Fire-Risk-registration/Find-the-right-fire-risk-assessor-for-your-building).
- Safety qualifications and management systems: [NEBOSH General Certificate](https://www.nebosh.org.uk/qualifications/national-general-certificate-in-occupational-health-and-safety), [NEBOSH Diploma](https://www.nebosh.org.uk/qualifications/nebosh-level-6-national-diploma-for-occupational-health-and-safety-management-professionals), [ISO 45001](https://www.iso.org/standard/45001) and [ISO 14001](https://www.iso.org/standard/14001).
- Mechanical and electrical design tools: [SOLIDWORKS engineering design](https://www.solidworks.com/domain/design-engineering), [EPLAN electrical engineering](https://www.eplan.com/us-en/industry-solutions/panel-building/value-chain/engineering/) and [IET BS 7671 scope](https://electrical.theiet.org/bs-7671-18th-edition-wiring-regulations/about-bs-7671/).
- Manufacturing quality tools: [AIAG Quality Core Tools](https://www.aiag.org/expertise-areas/quality/quality-core-tools).

## Second cross-page audit

The second pass checks all **55 page pairs**, alongside individual-page checks. Results are saved in [the machine-readable audit](engineering-specialists-audit.json).

- All **142 supplied primary/supporting keyword phrases** remain represented naturally, including the first five priorities for every page. Acronyms retain their correct capitalisation.
- **110 FAQ questions** and **66 principal editorial section headings** are distinct. Each page retains six technical questions and adds four commercial questions about fees, turnaround, nationwide coverage and permanent appointments. Related-service destination labels and other interface copy are intentionally excluded from this uniqueness requirement.
- No identical editorial paragraphs, or sentences of eight or more words, remain within or across the eleven pages after excluding shared map instructions and location-navigation text.
- The highest pairwise five-word-sequence Jaccard overlap is **1.84%** after the commercial refinements. This is a transparent lexical comparison, not a search-engine score or proof of semantic quality.
- All existing link destinations, role/map IDs, section classes, scripts, stylesheets and animations match the baseline. Canonicals, one-H1 structure, structured-data JSON and sitemap inclusion are checked.
- Each page now owns a clear hiring intent, as shown in the matrix above. Related disciplines are connected through the existing links rather than competing full-length explanations of the same service.

Rendered verification passed in Chrome at desktop and mobile widths for all eleven pages, with additional 320px checks for the longest layouts. The checks covered horizontal overflow, six role cards with 24 positions per page, three related-service cards, the trust strip, animation readiness, region selection and FAQ expansion. No page JavaScript errors were observed.

Actual keyword cannibalisation cannot be established from copy alone. Once published, Search Console query-to-page data is needed to see whether Google consistently selects the relevant URL. This audit addresses avoidable content overlap and intent ambiguity without making a ranking claim.

## Commercial refinements

Following the user's review, all eleven pages now use more approachable hero descriptions and comparison tables explaining Clayton Miles's recruitment support: candidate search, relevant vacancy conversations, availability, interview coordination, offer communication and no upfront search fees. The tables describe the agency service rather than presenting hiring advice as the main benefit.

Industries grids contain six relevant employer groups, with eight on HVAC to include HVAC contractors and refrigeration contractors alongside data centres, commercial property, supermarkets, manufacturing, hospitality and facilities management providers. CNC's second medical category has been replaced with defence and automotive manufacturers. All grids use the existing components and link destinations. These are employer categories, not claims of existing clients or placement history.

All eleven process sections now describe work Clayton Miles performs: understanding the vacancy, speaking with relevant candidates, arranging interviews and supporting offers. An employer enquiry CTA follows each comparison table. CNC's visible heading now reads “Precision Engineering & CNC Recruitment Agency”, and its introduction uses more direct language about operator, setter and programmer responsibilities.

Each specialist hero has four relevant rotating job titles, with the primary title present as ordinary text in the generated HTML. The existing animation fits against the full role list, and the primary role remains when JavaScript is unavailable or reduced motion is requested. This preserves crawlable primary content without claiming that a crawler will ignore subsequently rendered text.

Reproduce the content checks with:

```powershell
python tools/build_brief_pages.py
python tools/audit_engineering_content.py
```

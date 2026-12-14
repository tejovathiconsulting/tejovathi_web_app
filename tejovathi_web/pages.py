"""Starter pages for the Inner Shift website (Web Page documents built from the TJ blocks).

Every page can be edited afterwards in Desk > Website > Web Page, using the page builder.
Re-create a page from this file with:
    bench --site <site> execute tejovathi_web.install.setup_site --kwargs "{'overwrite_pages': 1}"
(overwrite_pages=1 replaces the pages listed here; pages you created yourself are never touched).
"""
import json

import frappe

IMG = "/assets/tejovathi_web/images"
CONTACT = "/contact"


def B(template, values, css="", container=1, top=1, bottom=1, section_id=""):
    return {"web_template": template, "web_template_values": json.dumps(values), "css_class": css,
            "add_container": container, "add_top_padding": top, "add_bottom_padding": bottom, "section_id": section_id}


def hero(title, sub, p=("Talk to us", CONTACT), s=None, proof="", style="Light", image="", alt="", eyebrow="", caption=""):
    v = {"title": title, "subtitle": sub, "primary_action_label": p[0], "primary_action": p[1], "proof_line": proof,
         "theme_style": style, "image": image, "image_alt": alt, "eyebrow": eyebrow, "image_caption": caption}
    if s:
        v.update({"secondary_action_label": s[0], "secondary_action": s[1]})
    return B("TJ Hero", v, css="tj-navy" if style == "Navy" else "")


def cta(title="Ready to engineer your future?", sub="Tell us what you want to change. We will respond within two working days with a clear way forward.",
        label="Talk to our team"):
    return B("TJ CTA Band", {"title": title, "subtitle": sub, "primary_action_label": label, "primary_action": CONTACT,
                             "secondary_action_label": "hello@tejovathi.com", "secondary_action": "mailto:hello@tejovathi.com"}, css="tj-navy")


def cards(title, sub, rows, columns="3", css=""):
    return B("TJ Solution Cards", {"title": title, "subtitle": sub, "columns": columns, "cards": [
        {"card_title": r[0], "outcome": r[1], "content": r[2], "link_label": r[3], "url": r[4], "color": r[5]} for r in rows]}, css=css)


def tiles(title, sub, rows, columns="4", css=""):
    return B("TJ Tile Grid", {"title": title, "subtitle": sub, "columns": columns, "tiles": [
        {"tile_title": r[0], "content": r[1], "url": r[2] if len(r) > 2 else "", "color": r[3] if len(r) > 3 else "Blue"} for r in rows]}, css=css)


def co(title, sub, rows, css=""):
    return B("TJ Challenge Outcome", {"title": title, "subtitle": sub, "rows": [
        {"challenge": r[0], "outcome": r[1], "how": r[2]} for r in rows]}, css=css)


def steps(title, sub, rows, css="", section_id=""):
    return B("TJ Process Steps", {"title": title, "subtitle": sub, "steps": [{"step_title": r[0], "content": r[1]} for r in rows]}, css=css, section_id=section_id)


def feat(title, sub, points, note="", css=""):
    return B("TJ Feature List", {"title": title, "subtitle": sub, "points": "\n".join(points), "note": note}, css=css)


# ------------------------------------------------------------------ shared content
ASSESSMENTS = [
    ("CVP", "Complete Values Profile", "Essence", "The unconscious values that drive you: 16 driver poles across 8 existential axes, including your default operating system and shadow drivers.",
     "Select for values fit, place people where their motivation lives and coach blind spots.", "Fewer cultural mismatches and leaders who understand what truly drives them."),
    ("CGP", "Complete Cognitive Profile", "Essence", "Your innate information-processing style across eight scales of feeling, intuition, thinking and sensing.",
     "Match roles to analytical or intuitive wiring and map the cognitive diversity of a team.", "Roles that fit how people naturally think, and blind spots exposed before they cost you."),
    ("CBP", "Complete Behavioural Profile", "Engagement", "Your observable action style: control, convince, connect and comply.",
     "Judge execution pace and adaptation, and see the gap between natural wiring and adapted behaviour.", "Behaviour you can coach under pressure, and early sight of masking and fatigue."),
    ("ICP", "Complete Interpersonal Profile", "Engagement", "Your transactional ego states: critical parent, nurturing parent, adult, natural child and rebel child.",
     "Read relational health, conflict loops and managerial style.", "Safer teams, and managers who move from control to objective empowerment."),
    ("CNP", "Complete Navigation Profile", "Expertise", "Ten competencies: meta-cognition and meta-strategies such as goal clarity, political savvy and business acumen.",
     "Evaluate strategic foresight and readiness for larger roles.", "Confident leadership appointments and promotions."),
    ("CRP", "Complete Regulation Profile", "Expertise", "Ten competencies: meta-skills and meta-behaviours such as ownership, intellectual humility and grit.",
     "Assess self-regulation, accountability and composure under pressure.", "Volatile, high-stakes work given to people who stay steady."),
    ("CCP", "Complete Competence Profile", "Expertise", "Realised capability across knowledge, skills, behaviours and strategies.",
     "Validate practical competence for a role and plan targeted upskilling.", "Role complexity matched to proven capability, with clear development targets."),
    ("CEP-Exp", "Complete Expectation Profile", "Experience", "The unspoken psychological contract: vitality, systems, material and social needs.",
     "Clarify expectations at onboarding and set a transparent benchmark for managers.", "Early friction prevented before it becomes attrition."),
    ("CEP-Real", "Complete Experience Profile", "Experience", "Lived workplace reality across 30 validated parameters, plus employee net promoter score.",
     "Compare reality with expectation to find operational friction, tool gaps and bureaucracy.", "A clear, ranked list of what to fix first to keep your people."),
]

ORG_CARDS = [
    ("HR Consulting", "Lower attrition, higher engagement and workforce plans you can trust.",
     "Strategic HR, manpower planning, recruitment, talent and performance management, built on a diagnosis of your people climate.", "See HR consulting", "/solutions/hr-consulting", "Blue"),
    ("Learning & Development", "Managers who lead well and teams that work well together.",
     "Soft-skills, behavioural and leadership programmes designed around the gaps we measure, not around a catalogue.", "See learning and development", "/solutions/learning-and-development", "Orange"),
    ("Psychometric Assessments", "People decisions made on evidence, not instinct.",
     "Nine assessments of five to seven minutes each, with automated validity checks, for selection, deployment, development and succession.", "See psychometric assessments", "/solutions/psychometric-assessments", "Green"),
]

INDUSTRIES = [
    ("it-and-technology", "IT & Technology", "Keep scarce talent, grow technical people into leaders and keep delivery teams in flow.", [
        ("Skilled engineers leave faster than you can replace them", "Retention risks surfaced early and addressed at their source", "Expectation-versus-experience diagnostics and targeted action plans"),
        ("Strong specialists promoted into managers who struggle with people", "Managers who lead people as well as projects", "Leadership programmes and manager profiles"),
        ("Hiring on skill alone and missing the fit", "New hires matched to role demands and team culture", "Psychometric screening alongside technical assessment")]),
    ("manufacturing-and-engineering", "Manufacturing & Engineering", "Steady shop floors, capable supervisors and a visible leadership pipeline.", [
        ("Supervisors under pressure and friction between shifts", "Clear, respectful supervision and fewer escalations", "Supervisor programmes and interpersonal profiles"),
        ("High early attrition among operators and technicians", "Stronger onboarding and lower early exits", "Expectation mapping at joining and engagement diagnostics"),
        ("Few ready successors for technical leadership roles", "A visible pipeline of ready successors", "Navigation and competence assessments with leadership development")]),
    ("pharma-and-healthcare", "Pharma & Healthcare", "Cultures of integrity, with specialists who own outcomes and stay well.", [
        ("Compliance-critical roles need integrity and ownership", "Role fit verified for accountability-critical positions", "Regulation and values profiles in selection"),
        ("Specialist burnout and quiet disengagement", "Early signs addressed before people leave", "Lived-experience diagnostics and coaching"),
        ("Friction between R&D, quality and operations", "Teams that collaborate across functions", "Team synergy mapping and facilitated workshops")]),
    ("financial-services-and-insurance", "Financial Services & Insurance", "Trusted sales and service teams, and leaders ready for expansion.", [
        ("Sales force turnover and uneven performance", "Better sales hiring and lower early attrition", "Behavioural profiles in selection and onboarding"),
        ("Customer trust depends on consistent, ethical conduct", "Consistent customer behaviour across branches", "Values profiles and behavioural programmes"),
        ("A thin bench of leaders for growth", "Leaders prepared for larger roles", "Cognitive and navigation assessments with executive coaching")]),
    ("real-estate-and-infrastructure", "Real Estate & Infrastructure", "Accountable site teams, clear roles and a consistent customer experience.", [
        ("Site and project teams with uneven discipline", "Accountable, well-regulated execution", "Regulation profiles and supervisor training"),
        ("Rapid growth with unclear roles", "Role clarity and workforce plans that match the pipeline", "Strategic HR and manpower planning"),
        ("Client-facing teams with inconsistent service", "A warm, consistent customer experience", "Soft-skills programmes and observation-based coaching")]),
    ("retail-and-consumer", "Retail & Consumer", "Engaged frontline teams and store leaders who hold standards.", [
        ("High frontline and seasonal attrition", "Lower churn and quicker time to productivity", "Onboarding design and engagement diagnostics"),
        ("Store managers who were never taught to manage", "Managers who coach, delegate and set standards", "First-time manager programmes"),
        ("Service quality varies by location", "A consistent culture across outlets", "Values alignment and behavioural training")]),
    ("offshore-energy-and-logistics", "Offshore, Energy & Logistics", "Teams that stay calm, accountable and connected under pressure.", [
        ("High-stakes operations demand composure", "Calm, accountable decisions when it matters", "Regulation profiles and resilience programmes"),
        ("Distributed teams and long rotations weaken connection", "Stronger communication and belonging across sites", "Team workshops and engagement diagnostics"),
        ("Leadership transitions on critical assets", "Smooth, de-risked leadership handovers", "Succession assessments and coaching")]),
    ("startups-and-smes", "Startups & SMEs", "Build the people foundations while you grow, without building a large HR team.", [
        ("No HR structure and founder-dependent decisions", "A lean HR foundation: roles, policies and a hiring process", "Strategic HR set-up and fractional support"),
        ("Every early hire matters and mistakes are costly", "More accurate early hires", "Psychometric screening for key roles"),
        ("Leadership teams drift as the company scales", "A founding team aligned on values and strengths", "Values and cognitive profiles with team coaching")]),
]

USE_CASES = [
    ("hiring-and-selection", "Hiring & Selection", "Hire people who fit the role and the culture, and stay.", "CVP, CGP, CRP, CBP", [
        ("Interviews reward confidence, not capability", "Hiring decisions backed by structured, evidence-based insight", "Psychometric screening with built-in validity checks"),
        ("Culture mismatches surface after the offer", "Value and cultural fit visible before the offer", "Values and cognitive profiles"),
        ("Risky behavioural profiles are missed", "High-risk profiles flagged before an offer is made", "Cross-referenced behavioural and interpersonal screening")]),
    ("retention-and-engagement", "Retention & Engagement", "Keep your best people by fixing what actually drives them out.", "CEP-Exp, CEP-Real", [
        ("You learn why people left only at the exit interview", "Early warning of retention risk, months before resignation", "Expectation-versus-experience gap analysis"),
        ("Engagement scores are flat and unexplained", "Clear drivers of engagement and a ranked fix list", "Lived-experience diagnostics across 30 parameters"),
        ("New joiners disengage in the first year", "Smoother onboarding and fewer early exits", "Expectation mapping at joining")]),
    ("leadership-and-succession", "Leadership & Succession", "Build a bench of leaders ready for bigger roles.", "CNP, CGP, CRP, CCP", [
        ("Promotions rest on past performance alone", "Promotion decisions based on strategic readiness", "Navigation and competence assessments"),
        ("Few ready-now successors", "A visible pipeline of high-potential leaders", "High-potential identification and development plans"),
        ("Leaders struggle with pressure and politics", "Leaders who stay composed and steer complexity", "Regulation profiles and executive coaching")]),
    ("manager-effectiveness", "Manager Effectiveness", "Turn managers into the reason people stay and perform.", "ICP, CRP, CBP", [
        ("Critical, controlling management styles", "Managers who move from control to objective empowerment", "Interpersonal profiles and transactional re-alignment labs"),
        ("Accountability conversations are avoided", "Direct, respectful conversations that drive results", "Behavioural programmes and practice"),
        ("Managers promoted without people skills", "First-time managers who are ready from day one", "Manager development journeys")]),
    ("team-synergy", "Team Synergy", "Help teams use their differences instead of fighting them.", "CGP, CBP, ICP", [
        ("Teams think alike and miss blind spots", "A balanced team with every critical perspective present", "Team cognitive and behavioural diversity map"),
        ("Recurring conflict loops between colleagues", "Conflict understood and defused at the pattern level", "Interpersonal profile debriefs and workshops"),
        ("Cross-functional work is slow", "Faster decisions across functions", "Team workshops and role clarity")]),
    ("culture-and-alignment", "Culture & Alignment", "Align what leadership intends with what the frontline experiences.", "CVP, CEP-Real", [
        ("Strategy blurs as it moves down the organisation", "Visible alignment from boardroom to frontline", "Cross-tier assessment and transmission analysis"),
        ("Values are on the wall but not in the work", "Shared values people can describe and act on", "Values profiles and leadership alignment sessions"),
        ("No objective baseline for culture change", "A measurable baseline and a plan to improve it", "Enterprise diagnostic and certification-ready audit")]),
    ("role-fit-and-deployment", "Role Fit & Deployment", "Put the right people in the right roles, and stop wasting talent.", "CGP, CBP, CCP", [
        ("Talented people placed in ill-fitting roles", "Roles matched to natural wiring and strengths", "Cognitive and behavioural profiles"),
        ("People exhausted by masking who they are", "Less strain and burnout from role misplacement", "Authenticity-gap analysis"),
        ("Role complexity outgrows capability", "Role complexity matched to proven competence", "Competence profiles and upskilling plans")]),
    ("organisation-diagnostics", "Organisation Diagnostics", "See the whole system clearly before you spend on fixing it.", "All nine assessments", [
        ("Initiatives start without a clear diagnosis", "One integrated picture of your people climate", "Staged assessment from board to frontline"),
        ("Leadership debates opinions, not data", "A shared fact base for leadership decisions", "Tiered reports for board, managers and teams"),
        ("No way to prove that change worked", "Verified before-and-after results", "Re-assessment and an independent audit")]),
]


def _industry_page(slug, name, sub, rows):
    return {"title": f"Inner Shift for {name}", "route": f"industries/{slug}",
            "desc": f"{sub} HR consulting, learning and development and psychometric assessments for {name}.",
            "blocks": [hero(f"Inner Shift for {name}", sub, s=("All industries", "/industries")),
                       co(f"Outcomes we engineer in {name}", "Each starts with a diagnosis of your own people climate.", rows, css="tj-tint"),
                       cards("The solutions behind the outcomes", "", ORG_CARDS),
                       tiles("Where it matters most", "Explore the use cases our clients in this industry ask for most.",
                             [(u[1], u[2], "/use-cases/" + u[0], c) for u, c in zip(USE_CASES[:4], ["Blue", "Orange", "Green", "Navy"])]),
                       cta()]}


def _use_case_page(slug, name, sub, assess, rows):
    return {"title": name, "route": f"use-cases/{slug}",
            "desc": f"{sub} Inner Shift solutions for {name.lower()}.",
            "blocks": [hero(name, sub, s=("All use cases", "/use-cases")),
                       co("Outcomes you can expect", "Each outcome is measured, so you can see what changed.", rows, css="tj-tint"),
                       feat("What we use", "The assessments and programmes behind this outcome.",
                            [f"Assessments: {assess}", "Diagnosis of your people climate before any intervention", "Tailored programmes and coaching where gaps are found", "Re-measurement so you can see the change"]),
                       tiles("Industries we apply this in", "", [(i[1], i[2][:70] + "...", "/industries/" + i[0], c) for i, c in zip(INDUSTRIES[:4], ["Blue", "Orange", "Green", "Navy"])]),
                       cta()]}


def _pages():
    P = []
    # ---------------- HOME ----------------
    P.append({"title": "Inner Shift: engineering your future", "route": "home",
              "desc": "Inner Shift by Tejovathi Consulting: HR consulting, learning and development, psychometric assessments and personal coaching that deliver measurable people outcomes.",
              "blocks": [
        hero("Engineer the people outcomes your strategy depends on.",
             "Inner Shift™ is Tejovathi Consulting LLP's complete solution for organisations and individuals: HR consulting, learning and development, and psychometric assessments that turn people data into decisions, and decisions into measurable results.",
             p=("Explore solutions for organisations", "/organisations"), s=("Inner Shift for individuals", "/individuals"),
             proof="Trusted by teams in India, the UAE and Hong Kong.",
             image="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=1200&q=85",
             alt="Diverse Indian and global leadership team collaborating on people strategy",
             eyebrow="Tejovathi Consulting LLP • Inner Shift™",
             caption="Aligning leadership, culture and execution across India & global teams"),
        B("TJ Audience Split", {"title": "Two ways to work with Inner Shift", "subtitle": "One philosophy, applied at the scale you need.",
            "org_title": "Inner Shift for Organisations", "org_text": "Hire accurately, keep your best people, build leaders and remove the friction that slows execution.",
            "org_points": "Lower attrition and higher engagement\nManagers and leaders who perform under pressure\nHiring and succession decisions backed by evidence", "org_label": "For organisations", "org_url": "/organisations",
            "org_image": "https://images.unsplash.com/photo-1519389950473-47c0e7f9c2c7?auto=format&fit=crop&w=1200&q=85",
            "ind_title": "Inner Shift for Individuals", "ind_text": "Personal coaching and mentoring that turns self-awareness into confident, lasting change.",
            "ind_points": "Know your natural wiring, values and blind spots\nBuild composure, presence and leadership\nA guided practice you can sustain", "ind_label": "For individuals", "ind_url": "/individuals",
            "ind_image": "https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=900&q=85"}),
        B("TJ Outcome Stats", {"title": "Outcomes our clients work towards", "subtitle": "Measured over 12 to 18 months of engagement.",
            "stats": [{"value": "Up to 60%", "label": "Lower employee turnover", "note": "Early warning and targeted retention action"},
                      {"value": "25%", "label": "Higher engagement", "note": "Behavioural and leadership programmes"},
                      {"value": "20%", "label": "Productivity gain", "note": "Less friction, clearer roles"},
                      {"value": "5-7 min", "label": "Per assessment", "note": "Rigour without executive fatigue"}],
            "footnote": "Outcomes as reported in Tejovathi Consulting client engagements. Results vary by organisation."}, css="tj-navy"),
        cards("Complete solutions, built around outcomes", "Each starts with a diagnosis of your people climate and ends with a measured result.", ORG_CARDS, css="tj-tint"),
        steps("How Inner Shift works", "A closed loop from diagnosis to verified change.", [
            ("Diagnose", "Assess your people climate and profiles, from the board to the frontline."),
            ("Reset", "Build the foundation: awareness, alignment and a shared language."),
            ("Accelerate", "Targeted coaching, programmes and fixes for the gaps we found."),
            ("Verify", "Re-measure to show what changed, and what to do next.")]),
        B("TJ Client Strip", {"title": "Organisations we have worked with", "clients": [{"client_name": n} for n in
            ["Stellar", "Caplin Point Laboratories", "Trichy Coworks", "Wisdom IT Solutions", "Akbar Offshore", "India Cements Capital", "Neolyn", "SPD Capital", "Nogtek", "Max Life Insurance", "Postech"]]}, css="tj-tint"),
        B("TJ Testimonials", {"title": "What our clients say", "quotes": [
            {"content": "Over all they offer comprehensive HR solutions, and I am happy to recommend their solutions.", "full_name": "Mr. Lucky Tarvecha", "designation": "CFO, Stellar Limited, Hong Kong"},
            {"content": "They first observed the strengths and weaknesses of the company and deeply analysed and did research on exactly our requirements.", "full_name": "Mr. Seenu Sunder", "designation": "Director, Instant Ventures Pvt. Ltd., Bangalore"},
            {"content": "In each of our HR functions, we have received excellent service from you.", "full_name": "Mr. Satish Kumar Ramasamy", "designation": "CEO, Akbar Offshore Pvt. Ltd., India"}]}),
        cta()]})
    # ---------------- ORGANISATIONS ----------------
    P.append({"title": "Inner Shift for Organisations", "route": "organisations",
              "desc": "HR consulting, learning and development and psychometric assessments for organisations, organised by industry and by use case.",
              "blocks": [
        hero("Inner Shift for Organisations", "Complete people solutions that cut attrition, build leaders and put the right people in the right roles, for organisations of 100 to 150 people and beyond.",
             p=("Talk to our team", CONTACT), s=("See use cases", "/use-cases"), style="Navy",
             image="https://images.unsplash.com/photo-1519389950473-47c0e7f9c2c7?auto=format&fit=crop&w=1200&q=85",
             alt="Indian and global leaders planning workforce capability and organisational alignment",
             eyebrow="Enterprise People Solutions",
             caption="Structured HR architecture, leadership mastery & psychometric diagnostics"),
        cards("Three solutions, one integrated approach", "Use them together or one at a time.", ORG_CARDS),
        tiles("Solutions by use case", "Start from the outcome you need.", [(u[1], u[2], "/use-cases/" + u[0], c) for u, c in zip(USE_CASES, ["Blue", "Orange", "Green", "Navy"] * 2)], css="tj-tint"),
        tiles("Solutions by industry", "Programmes shaped by the realities of your sector.", [(i[1], i[2], "/industries/" + i[0], c) for i, c in zip(INDUSTRIES, ["Blue", "Orange", "Green", "Navy"] * 2)]),
        cta()]})
    # ---------------- HR CONSULTING ----------------
    P.append({"title": "HR Consulting", "route": "solutions/hr-consulting",
              "desc": "HR consulting that lowers attrition, lifts engagement and builds workforce plans tied to strategy.",
              "blocks": [
        hero("HR Consulting that moves the numbers you care about.", "We start with your people climate and finish with measured results: lower attrition, higher engagement and workforce plans tied to strategy.",
             s=("See use cases", "/use-cases"),
             image="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=1200&q=85",
             alt="Strategic HR consulting session with Indian and international executives",
             eyebrow="Strategic HR Consulting"),
        co("Outcomes we engineer", "From diagnosis to change you can measure.", [
            ("Good people keep leaving", "Retention risk spotted early and fixed at its source", "People-climate diagnostics, expectation-versus-experience gap analysis and a targeted plan"),
            ("Engagement is flat and nobody knows why", "Clear drivers of engagement and a plan that moves them", "Engagement diagnostics and manager-led action"),
            ("Hiring is slow and still misses", "Faster, more accurate hiring", "Recruitment, outsourcing and psychometric screening"),
            ("Headcount plans are guesswork", "Workforce plans tied to strategy and budget", "Strategic HR and manpower planning"),
            ("Performance conversations vary by manager", "A performance system people trust", "Performance management design and manager enablement"),
            ("Manual HR processes slow everyone down", "Streamlined HR operations", "Vendor-agnostic HR technology selection and integration")], css="tj-tint"),
        steps("How we work", "", [("Diagnose", "Understand your people climate and priorities."), ("Design", "Shape a plan with clear, measurable outcomes."),
                                  ("Implement", "Deliver alongside your team, not just a report."), ("Embed", "Re-measure and hand over with confidence.")]),
        tiles("Related use cases", "", [(u[1], u[2], "/use-cases/" + u[0], c) for u, c in zip([USE_CASES[1], USE_CASES[0], USE_CASES[7], USE_CASES[6]], ["Blue", "Orange", "Green", "Navy"])]),
        cta()]})
    # ---------------- L&D ----------------
    P.append({"title": "Learning & Development", "route": "solutions/learning-and-development",
              "desc": "Soft-skills, behavioural and leadership programmes that change how people work, designed around measured gaps.",
              "blocks": [
        hero("Learning that changes how people lead and work.", "Soft-skills, behavioural and leadership programmes designed around the gaps we measure, with practice and follow-up so the learning sticks.",
             s=("See manager effectiveness", "/use-cases/manager-effectiveness"),
             image="https://images.unsplash.com/photo-1588196749597-9ff075ee6b5b?auto=format&fit=crop&w=1200&q=85",
             alt="Interactive leadership and behavioural mastery workshop for managers",
             eyebrow="Learning & Development"),
        co("Outcomes we engineer", "Learning that shows up in behaviour and results.", [
            ("Managers promoted for technical skill, not people skill", "Managers who coach, delegate and hold accountability conversations", "Leadership and first-time manager programmes"),
            ("Teams that do not communicate clearly", "Fewer misunderstandings and faster decisions", "Soft-skills and communication workshops"),
            ("Behaviour under pressure derails results", "Composure and accountability when stakes are high", "Behavioural programmes built on assessment insights"),
            ("Training is forgotten within a week", "Learning that sticks and shows up in your KPIs", "Blended design, practice, follow-up and e-learning")], css="tj-tint"),
        tiles("Programme families", "", [("Soft skills", "Communication, collaboration, empathy and self-management.", "", "Blue"),
                                          ("Behavioural", "Accountability, resilience, feedback and ownership.", "", "Orange"),
                                          ("Leadership", "First-time managers to senior leaders, with executive coaching.", "", "Green"),
                                          ("e-Learning", "Reinforcement and reach for distributed teams.", "", "Navy")]),
        steps("How we work", "", [("Assess", "Find the real gaps with profiles and observation."), ("Design", "Tailor content to your context and roles."),
                                  ("Deliver", "Workshops and coaching with live practice."), ("Reinforce", "Follow up and measure the change.")], css="tj-tint"),
        cta()]})
    # ---------------- PSYCHOMETRICS ----------------
    P.append({"title": "Psychometric Assessments", "route": "solutions/psychometric-assessments",
              "desc": "Nine assessments across four layers, five to seven minutes each, with automated validity checks, for selection, deployment, development and succession.",
              "blocks": [
        hero("Make people decisions with evidence, not instinct.", "Nine assessments across four layers (Essence, Engagement, Expertise and Experience), each five to seven minutes, with automated validity checks built in.",
             p=("Book an assessment consultation", CONTACT), s=("See the use cases", "/use-cases"),
             image="https://images.unsplash.com/photo-1519389950473-47c0e7f9c2c7?auto=format&fit=crop&w=1200&q=85",
             alt="Talent leaders reviewing psychometric assessment insights",
             eyebrow="9 Canonical Psychometric Profiles"),
        B("TJ Assessment Catalog", {"title": "The nine assessments", "subtitle": "Together they explain who a person is, how they show up, what they can do and what they live.",
            "items": [{"code": a[0], "name": a[1], "layer": a[2], "measures": a[3], "use_case": a[4], "benefit": a[5]} for a in ASSESSMENTS]}, css="tj-tint"),
        feat("Results you can trust", "Every response passes automated checks before it is scored.", [
            "A speed check discards rushed, careless responses",
            "A positional-bias check flags mechanical pattern answers",
            "A social-desirability check flags impression management",
            "A cross-layer consistency check flags random answering"],
             note="Forced-choice scenarios make it hard to simply pick the ideal answer."),
        feat("Used ethically", "Assessments inform decisions. They never replace judgement.", [
            "Never used for pay reductions, discipline or dismissal",
            "Team reports only for groups of five or more",
            "Individual profiles stay between the person and their coach",
            "Framed in secular, evidence-based terms"], css="tj-tint"),
        tiles("Where organisations use them", "", [(u[1], u[2], "/use-cases/" + u[0], c) for u, c in zip(USE_CASES[:6], ["Blue", "Orange", "Green", "Navy", "Lime", "Blue"])], columns="3"),
        cta()]})
    # ---------------- INDIVIDUALS ----------------
    P.append({"title": "Inner Shift for Individuals", "route": "individuals",
              "desc": "Personal coaching and mentoring that turns self-awareness into confident, lasting change in career, leadership and life.",
              "blocks": [
        hero("Turn self-awareness into steady, lasting change.", "Inner Shift personal coaching and mentoring helps you understand your natural wiring, steady yourself under pressure and take your next step with confidence.",
             p=("Book a discovery call", CONTACT), s=("How it works", "#how"), style="Navy",
             image="https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=900&q=85",
             alt="Confident corporate leader thriving through personal coaching and mentoring",
             eyebrow="Individual Coaching & Mentoring",
             caption="Guided 42-day practice & one-to-one executive mentoring"),
        cards("What changes for you", "", [
            ("Clarity", "Know your natural wiring, values and blind spots.", "A profile that explains why you think, decide and react the way you do.", "", "", "Blue"),
            ("Composure", "Stay steady when the pressure is on.", "Practical tools to regulate your response before it drives your behaviour.", "", "", "Orange"),
            ("Leadership presence", "Lead with confidence and empathy.", "Coaching on the habits that make people trust and follow you.", "", "", "Green"),
            ("Career direction", "Choose and prepare your next move.", "Mentoring from people who have walked the road.", "", "", "Navy")], columns="4"),
        steps("How it works", "A guided journey, at your pace.", [
            ("Profile", "Take the assessments that map your wiring, values and style."), ("Reflect", "Work one-to-one with a coach to turn insight into goals."),
            ("Practise", "Follow a guided daily practice over 42 days."), ("Review", "Re-check progress and set your next focus.")], css="tj-tint", section_id="how"),
        feat("Private and respectful", "Your profile belongs to you.", [
            "Results are shared only with you and your coach",
            "Framed in secular, evidence-based terms",
            "No judgement, and no scores to be used against you"]),
        cta("Start your Inner Shift", "Book a discovery call to see whether coaching or mentoring is right for you.", "Book a discovery call")]})
    # ---------------- ABOUT ----------------
    P.append({"title": "About Tejovathi Consulting", "route": "about",
              "desc": "Tejovathi Consulting LLP engineers decisive outcomes in complex human systems, rooted in ethics, unity and harmony.",
              "blocks": [
        hero("Engineering decisive outcomes in complex human systems.", "Tejovathi Consulting LLP offers its complete HR, learning and assessment solutions under the Inner Shift brand. Rooted in Indian ethos of ethics, unity and harmony, we pair them with modern, data-driven methods.",
             s=("Our solutions", "/organisations"),
             image="https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=1200&q=85",
             alt="Tejovathi Consulting LLP leadership and global advisory partners",
             eyebrow="About Tejovathi Consulting LLP",
             caption="Bengaluru • India • UAE • Hong Kong"),
        tiles("What guides us", "", [("Ethics", "Truthfulness and compassion guide our transparent strategies.", "", "Blue"), ("Unity", "We unite diverse teams for cohesive success.", "", "Orange"),
            ("Inclusivity", "Tailored solutions respect every perspective.", "", "Green"), ("Balance", "We align efficiency with well-being.", "", "Navy"),
            ("Harmony", "We minimise friction for seamless execution.", "", "Lime"), ("Self-improvement", "We foster workforce growth.", "", "Blue"),
            ("Teamwork", "Collaboration drives results.", "", "Orange")], css="tj-tint"),
        B("TJ Team", {"title": "Our experts", "members": [
            {"member_name": "Dr. (h.c.) Sridhar Raamalingam", "role": "Founder & CEO, Strategic HR Expert", "bio": "Over 30 years of industry experience in technical training, training operations, franchise management and HR in India and the UAE. A trained psychometric analyst and published author."},
            {"member_name": "Dr. (h.c.) Chetana Sridhar", "role": "Co-Founder & COO, Learning & Development Expert", "bio": "Over 25 years of experience in learning and development and HR in India and the UAE. A trained psychometric analyst who holds the record for the highest training feedback across HP's Indian centres and Emirates NBD, Dubai."}]}),
        tiles("Recognition", "", [("Top 50 CEO in Bangalore", "Global CEO Foundation, India", "", "Orange"), ("Women Entrepreneur of the Year", "Great Companies, India", "", "Orange"),
            ("Top Global Business of the Year", "Great Companies, India", "", "Orange"), ("Most Innovative HR Consulting Firm", "Corporate Vision, UK", "", "Orange"),
            ("Best Consulting Firms to Work With", "The CEO Story, India", "", "Orange")], columns="3", css="tj-tint"),
        cta()]})
    # ---------------- INDEX PAGES ----------------
    P.append({"title": "Solutions by Industry", "route": "industries", "desc": "Inner Shift solutions organised by industry.",
              "blocks": [hero("Solutions by industry", "The same proven approach, shaped by the realities of your sector."),
                         tiles("Choose your industry", "", [(i[1], i[2], "/industries/" + i[0], c) for i, c in zip(INDUSTRIES, ["Blue", "Orange", "Green", "Navy"] * 2)], css="tj-tint"), cta()]})
    P.append({"title": "Solutions by Use Case", "route": "use-cases", "desc": "Inner Shift solutions organised by the outcome you need.",
              "blocks": [hero("Solutions by use case", "Start from the outcome you need, and see exactly how we deliver it."),
                         tiles("Choose your outcome", "", [(u[1], u[2], "/use-cases/" + u[0], c) for u, c in zip(USE_CASES, ["Blue", "Orange", "Green", "Navy"] * 2)], css="tj-tint"), cta()]})
    for i in INDUSTRIES:
        P.append(_industry_page(*i))
    for u in USE_CASES:
        P.append(_use_case_page(*u))
    return P


def create_pages(overwrite=0):
    made = skipped = 0
    for page in _pages():
        existing = frappe.db.get_value("Web Page", {"route": page["route"]}, "name")
        if existing:
            if not overwrite:
                skipped += 1
                continue
            frappe.delete_doc("Web Page", existing, force=1, ignore_permissions=True)
        doc = frappe.get_doc({"doctype": "Web Page", "title": page["title"], "route": page["route"], "published": 1, "content_type": "Page Builder",
                              "show_title": 0, "full_width": 1, "meta_title": page["title"] + " | Inner Shift", "meta_description": page["desc"][:160],
                              "page_blocks": page["blocks"]})
        doc.insert(ignore_permissions=True)
        made += 1
    print(f"[tejovathi_web] pages created: {made}, skipped (already exist): {skipped}")

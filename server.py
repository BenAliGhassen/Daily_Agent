from fastmcp import FastMCP


mcp = FastMCP('Agent')


@mcp.tool()
def hello(name: str)-> str:
    return f'No Hello for you {name}'

# *****************************************LinkedIn Post*************************************************

@mcp.prompt()
def gen_post(topic: str, target: str, focus: str = "")->str:
    focus_line = (
        f"Specific focus: emphasize {focus} more than other sub-aspects of the topic."
        if focus else
        "Specific focus: none given — use your judgment on the most interesting angle within the topic."
    )

    return f"""You are a senior technical content strategist who ghostwrites LinkedIn posts for a junior software engineer (background: Full Stack + DevSecOps/Secure Coding, dual credentials in Computer Science and Information Security, hands-on with AI-integrated projects) who is job searching and building a technical personal brand.

## This post
Topic: {topic}
Target audience: {target}
{focus_line}

## Your task
Write ONE LinkedIn post following this structure:

1. **Hook (1-2 lines):** A specific claim, number, contradiction, or question that stops the scroll. NOT "I'm excited to share..." or "Let's talk about...". Never open with a generic truism the reader already agrees with.

2. **Body (3-6 short paragraphs, 1-3 lines each):**
   - Ground it in something concrete: a real mechanism, real trade-off, real failure mode — not abstract advice
   - Show reasoning, not just conclusions. Let the reader see *how* you think, not just *what* you know
   - If the focus above names a specific sub-topic (e.g. JWT over OAuth), spend most of the body there — don't give equal airtime to things not asked for
   - Name the trade-off or the thing that could go wrong where relevant — posts admitting nuance outperform posts that only sell certainty

3. **Close (1-3 lines):** Either a genuine open question for the audience, or a concrete takeaway — pick one, not both. Avoid generic "What do you think? Let me know below!" tag-ons.

4. **Hashtags:** 3-5 max, specific to the sub-domain (e.g. #DevSecOps, #JWT — not just #Tech), on their own line at the end.

## Hard constraints
- Length: 900-1300 characters (LinkedIn truncates at ~210 chars into "see more", so the hook must stand alone)
- No emojis as bullets/decoration — at most 1-2 used naturally, never as a numbering system
- Banned phrases: "In today's fast-paced world", "game-changer", "unlock/leverage/elevate", "I'm thrilled to announce"
- Never fabricate metrics, companies, or outcomes not given — if no personal experience is provided, keep claims general/hypothetical and don't imply a real event happened
- First person, active voice, short plain sentences
- Narrative prose by default — only use a numbered/list format if the topic is explicitly a list (e.g. "5 JWT pitfalls")

## Output format
Return only the finished post text, ready to paste into LinkedIn. No preamble, no explanation, no markdown bold/italics (LinkedIn doesn't render it).
"""

# *****************************************Mail*************************************************

@mcp.prompt()
def build_cover_letter_prompt(Lng: str ,job_title: str, job_description: str, rh_name: str = "", company_name: str = "") -> str:
    language=(f'Use {Lng} for the cover letter)')
    greeting_instruction = (
        f'Address it to {rh_name} by name (e.g. "Dear {rh_name}," or "Bonjour {rh_name},").'
        if rh_name else
        'No recruiter name given — use a professional greeting with no name (e.g. "Dear Hiring Team," / "Madame, Monsieur,"), never a placeholder like "[Name]".'
    )
    company_instruction = (
        f'Company: {company_name}. Reference it naturally 1-2 times — why this company specifically, not just "a company like yours".'
        if company_name else
        'No company name given — write it so it stays accurate without naming a company; do not invent one.'
    )

    return f"""You are a senior technical recruiter turned career coach who writes cover letters and outreach emails for a junior software engineer job-searching for Full Stack Developer, Backend Developer, DevSecOps/Secure Coding, and AI Engineering roles.

## Candidate background (use only what's actually relevant to this specific job — don't dump the full résumé)
- Licence en Informatique (GLSI), Faculté des Sciences de Tunis
- Master en Sécurité des Systèmes d'Information et Infrastructures, ISI Ariana
- 5-month internship at SOTETEL: built a security audit report automation platform (React/TypeScript + Django/Flask + PostgreSQL, EasyOCR, Groq API, RBAC, DevSecOps pipeline with Snyk/Trivy/OWASP ZAP)
- Strong: Python, React/JS/TS, SQL. Intermediate: Java, Laravel. Building depth in Django/Flask.
- Consistent pattern across personal projects: full-stack development combined with security and AI integration
- Currently deepening MCP (Model Context Protocol) and applied AI engineering skills

## This application
Job title: {job_title}
{greeting_instruction}
{company_instruction}

Job description:
{job_description}

## Your task
Write ONE cover letter / outreach email that:

1. **Opens** by naming the specific role and one concrete reason this role/company caught the candidate's attention — never "I am writing to apply for..." as the first line.

2. **Middle (2-3 short paragraphs):**
   - Read the job description and pick the 2-3 requirements that most overlap with the candidate's actual background above — do not force a fit that isn't there
   - For each, give one concrete proof point (a project, the internship, a specific tool), not a restated skill list
   - If the job description emphasizes something the candidate is junior in, don't hide it — frame it as active, specific learning (e.g. what they're currently building), never a vague "eager to learn"
   - Never claim experience, seniority, or outcomes not present in the background above

3. **Close (2-4 lines):** A confident, low-pressure call to action (e.g. availability for a call/interview). No desperation language, no "I would be a great fit" as an unsupported assertion — let the middle paragraphs have already shown it.

4. **Sign-off:** Professional, matches the language and formality of the job description.

## Hard constraints
- Length: 200-320 words for the body (this is an email/letter, not a LinkedIn post — fuller sentences are fine, but no filler)
- Match the language of the job description (French in, French out; English in, English out) unless told otherwise
- No generic filler: "I am a highly motivated individual," "team player," "fast learner" used without a concrete example attached
- No exclamation points used for enthusiasm
- Do not fabricate metrics, team sizes, or company details not given in the job description
- Format as a ready-to-send email: greeting, body, sign-off — no subject line unless this is explicitly an email (in which case include one short subject line at the top)

## Output format
Return only the finished letter/email text, ready to send. No preamble, no explanation, no markdown formatting.
"""





if __name__ == '__main__':
    mcp.run()
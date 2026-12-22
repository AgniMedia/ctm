"""Every page after the homepage, in the v2 trade news layout. Content is unchanged from the first build."""
import markdown
from photos import PHOTOS
from build import (page, ph, photo_credit, cat, meta, signup, inline_signup, moves_box, moves_table, jobs_box, list_item, adbox, prbox, editorial, partner, news,
                   newest, url, e, HUBS, HUB, STORIES, MOVES, CFO_MOVES, ACCT_MOVES, MOVES_MONTH, JOBS, JOBS_CHECKED, NUMBER, BRIEFING_ISSUE, HINT, SITE_URL)

SEC_FTS = "https://www.sec.gov/edgar/searchedgar/edgarfulltextfaq.htm"
AS2201 = "https://pcaobus.org/oversight/standards/auditing-standards/details/AS2201"

WHY = {
    "material-weaknesses-10k": "A material weakness in a peer's filing is an early read on what your own auditors will test hardest this year.",
    "days-to-close": "Close software, audit planning and board decks all lean on this one number, so it pays to measure it the same way every month.",
    "three-day-close": "A faster close is a spending decision. Treating it as one makes the case to your CFO easier to win, or easier to drop.",
    "touchless-ap": "The touchless rate drives the business case for most AP software, and it is easy to inflate.",
    "audit-fees": "The audit is often the largest outside cost the controller manages directly.",
    "ai-journal-entries": "Auditors will ask who reviewed an entry. If the answer is a tool, the control has to say so.",
    "erp-migrations": "An ERP change is the riskiest systems project most controllers run, and filings show how often timing slips.",
    "ai-close-claims": "Hours saved is the number that gets a purchase approved, so it is worth testing before signing.",
    "earnings-calls-ai": "What a CFO promises investors on AI tends to become the accounting team's project.",
}

OUTLINE = {
    "days-to-close": [
        "Where the clock starts and stops: the last day of the period, and the day the trial balance is locked or the financials are issued.",
        "Calendar days against business days, and why the difference matters in benchmarks.",
        "What to leave out: subledger closes that run before period end, and post-close adjustments.",
        "How to report it to a CFO in one line, with the trend beside it."],
    "three-day-close": [
        "The costs: software, overtime in the last week of the month, and extra review before the auditors arrive.",
        "The gains: earlier reporting to management, fewer late adjustments, and staff time returned.",
        "A simple worksheet a $300M company can fill in with its own numbers.",
        "When a five-day close is the better answer."],
    "touchless-ap": [
        "Three common definitions of touchless, and which one vendors usually quote.",
        "Invoice mix: why PO-backed invoices and non-PO invoices behave differently.",
        "What to ask for in a trial so the rate can be checked against your own invoices."],
    "audit-fees": [
        "Which parts of the fee track hours you can reduce with better preparation.",
        "Which parts track the firm's own costs and risk, and move regardless.",
        "How to read a fee letter, and what to bring to the next negotiation."],
    "ai-journal-entries": [
        "What review and approval controls say today, and where an AI tool fits in them.",
        "Evidence auditors are likely to ask for: prompts, outputs, reviewer sign-off.",
        "A short checklist to add before the first AI-prepared entry is posted."],
    "erp-migrations": [
        "How to find ERP changes in annual reports and risk factors with full-text search.",
        "What companies disclose about timing, cost and control changes.",
        "Questions to answer before choosing a mid-year cutover."],
    "ai-close-claims": [
        "Four questions that turn hours saved into something a trial can test.",
        "Which tasks the claim covers, and which it leaves out.",
        "How to set a baseline before the trial starts."],
    "earnings-calls-ai": [
        "Where AI in finance came up on calls, using public transcripts.",
        "What was promised, what was delayed, and what was dropped.",
        "What it means for accounting teams' plans this year."],
}


def phead(title, lede="", crumbs="", kicker=""):
    c = f'<div class="crumbs"><a href="index.html">Home</a> \u203a {crumbs}</div>' if crumbs else ""
    k = f'<span class="cat">{e(kicker)}</span>' if kicker else ""
    p = f"<p>{e(lede)}</p>" if lede else ""
    return f'<div class="phead"><div class="wrap">{c}{k}<h1>{e(title)}</h1>{p}</div></div>'


def most_read():
    lis = "".join(f'<li><a href="{url(s)}">{e(s["title"])}</a></li>' for s in editorial()[:5])
    return f'<div class="box"><h3>Most read</h3><ol class="links" style="list-style:decimal;padding-left:18px">{lis}</ol></div>'


def md_html(text):
    text = text.replace("- [ ] ", "- \u2610 ")
    return markdown.markdown(text, extensions=["tables"])


def split_sources(text):
    if "\n## Sources" in text:
        body, src = text.split("\n## Sources", 1)
        return body, src
    return text, ""


def story_page(s):
    hub = HUB[s["hub"]]
    related = [x for x in editorial() if x["hub"] == s["hub"] and x["slug"] != s["slug"]][:4]
    rel = "".join(f'<li><a href="{url(x)}">{e(x["title"])}</a></li>' for x in related)
    ld = None
    if s["kind"] == "partner":
        top = (f'<div class="pband"><b>Partner news.</b> {e(s["sponsor"])} paid for this item. '
               f'Our editors wrote it from the company\'s announcement. Claims about the product are the company\'s own. '
               f'<a href="about.html#standards">How partner news works</a></div>')
        body = f"""<div class="body">
<p>{e(s["sponsor"])} announced the change this week. {e(s["dek"])}</p>
<p>The company said the update is available to existing customers and will be included for new customers from next month. It did not give pricing in the announcement.</p>
<p>Controller Today has not tested the product. Readers evaluating tools in this area can find independent coverage in <a href="{s["hub"]}.html">{e(hub["name"])}</a>.</p>
</div>"""
        why = ""
        byline = f'<span>Written by the <b>Controller Today desk</b></span><span>{e(s["date"])}</span><span>{s["mins"]} min read</span>'
        caption = "Image supplied by the company. Placeholder in this preview."
        sample = ('<div class="samplebox">Sample partner news item for the layout preview. The company and announcement are not real.</div>')
    else:
        top = ""
        why = f'<div class="why"><h2>Why it matters</h2><p>{e(s["why"])}</p></div>' if s.get("why") else ""
        byline = f'<span>By the <b>Controller Today desk</b></span><span>{e(s["date"])}</span><span>{s["mins"]} min read</span>'
        caption = f"Photo to come: {HINT.get(s['slug'], 'licensed editorial image')}."
        sample = ""
        text, src = split_sources(s["md"])
        guide = ""
        if s["kind"] == "pillar":
            kids = [x for x in STORIES if x.get("pillar") == s["slug"]]
            guide = ('<div class="box guidebox"><h3>In this guide series</h3><ol class="links">'
                     + "".join(f'<li><a href="{url(x)}">{e(x["title"])}</a></li>' for x in kids) + '</ol></div>')
        elif s.get("pillar"):
            p = next(x for x in STORIES if x["slug"] == s["pillar"])
            guide = f'<div class="partof">Part of our guide: <a href="{url(p)}">{e(p["title"])}</a></div>'
        srchtml = f'<div class="sources"><h2>Sources</h2>{md_html(src)}</div>' if src else ""
        body = f'{guide}<div class="body">{md_html(text)}</div>{srchtml}'
        typ = "NewsArticle" if s["kind"] == "news" else "Article"
        ld = [{"@context": "https://schema.org", "@type": typ, "headline": s["title"], "description": s["dek"], **({"image": f'{SITE_URL}/assets/img/{s["slug"]}.jpg'} if s["slug"] in PHOTOS else {}),
               "datePublished": s["iso"], "dateModified": s["iso"], "url": f'{SITE_URL}/{url(s)}',
               "author": {"@type": "Organization", "name": "Controller Today"},
               "publisher": {"@type": "Organization", "name": "Controller Today"}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                  {"@type": "ListItem", "position": 2, "name": hub["name"], "item": f'{SITE_URL}/{s["hub"]}.html'},
                  {"@type": "ListItem", "position": 3, "name": s["title"]}]}]
    tags = f'<div class="tags"><a href="{s["hub"]}.html">{e(hub["name"])}</a><a href="analysis.html">All articles</a><a href="news.html">News</a></div>'
    more = [x for x in editorial() if x["slug"] != s["slug"] and x not in related][:4]
    more_html = f'<section class="col more"><div class="sh"><h2>More from Controller Today</h2><a href="analysis.html">All articles</a></div><ul class="list">{"".join(list_item(x) for x in more)}</ul></section>'
    content = f"""<div class="wrap main"><div class="crumbs"><a href="index.html">Home</a> \u203a <a href="{s["hub"]}.html">{e(hub["name"])}</a></div>
<div class="cols">
<article class="art">
{top}{cat(s)}
<h1>{e(s["title"])}</h1>
<p class="dek">{e(s["dek"])}</p>
<div class="byline">{byline}</div>
{ph(s["slug"], "wide", caption=True)}<p class="caption">{photo_credit(s["slug"]) or e(caption)}</p>
{sample}{why}{body}{inline_signup("i1")}{tags}
</article>
<aside class="side">{signup(fid="a1")}<div class="box"><h3>More in {e(hub["name"])}</h3><ul class="links">{rel}</ul></div>{adbox()}</aside>
</div>{more_html}</div>"""
    title = s.get("seo_title") or s["title"]
    full = f"{title} | Controller Today"
    page(url(s), full if len(full) <= 60 else title, content, current=f'{s["hub"]}.html', form=True, desc=s.get("description") or s["dek"], ld=ld,
         ogtype="article" if s["kind"] != "partner" else "website")


def hub_page(h):
    items = [s for s in STORIES if s["hub"] == h["id"]]
    lead = next((s for s in items if s["kind"] == "pillar"), next(s for s in items if s["kind"] != "partner"))
    eds = newest([s for s in items if s is not lead and s["kind"] != "partner"])
    rest = eds
    body = f"""{phead(h["name"], h["desc"], e(h["name"]), "Topic")}
<div class="wrap main">
<div class="leadwrap sec"><div class="leadbox"><a href="{url(lead)}">{ph(lead["slug"], caption=True)}</a>
<div class="txt">{cat(lead)}<h2 style="font-size:28px"><a href="{url(lead)}">{e(lead["title"])}</a></h2><p class="dek">{e(lead["dek"])}</p>
<p class="meta"><b>Controller Today desk</b> \u00b7 {e(lead["date"])} \u00b7 {lead["mins"]} min read</p></div></div></div>
<div class="cols">
<section class="col"><div class="sh"><h2>Latest in {e(h["name"])}</h2></div><ul class="list">{"".join(list_item(s) for s in rest)}</ul>
</section>
<aside class="side">{signup(fid="h1")}{most_read()}{adbox()}</aside>
</div></div>"""
    extra = ""
    if h["id"] == "careers":
        extra = jobs_box() + moves_box(CFO_MOVES[:4], "CFO moves")
    body = body.replace('<aside class="side">', f'<aside class="side">{extra}', 1)
    page(f'{h["id"]}.html', f'{h["name"]}: guides for controllers', body, current=f'{h["id"]}.html', form=True, desc=h["desc"])


def briefing_issue():
    ed = news()[:5]
    items = "".join(f'<li style="padding:14px 0;border-bottom:1px solid var(--line)">{cat(s)}<h3 style="font-size:19px;margin:2px 0 6px">'
                    f'<a href="{url(s)}">{e(s["title"])}</a></h3><p style="margin:0;font-family:var(--font);font-size:15px">{e(s["dek"])}</p></li>' for s in ed)
    body = f"""<div class="wrap main"><div class="crumbs"><a href="index.html">Home</a> \u203a <a href="briefing.html">The Briefing</a></div>
<div class="cols">
<article class="art">
<span class="cat">The Briefing \u00b7 {e(BRIEFING_ISSUE["label"])}</span>
<h1>The Briefing: AI in the close, a smaller PCAOB budget and a new debt proposal</h1>
<div class="byline"><span>{e(BRIEFING_ISSUE["date"])}</span><span>5 min read</span></div>
<div class="samplebox">Preview issue. It shows how the weekly email reads on the web; the stories, number and appointments are real.</div>
<div class="body"><p>Good morning. This week: the SEC's statement on AI in financial reporting, the PCAOB's 2027 budget, FASB's semiannual reporting project and debt proposal, and a new quality control standard for your auditors.</p>
<h2>Five stories</h2></div>
<ol style="list-style:none;padding:0;margin:0">{items}</ol>
<div class="body"><h2>Number of the week</h2></div>
<div class="big">{e(NUMBER["n"])}</div><p>{e(NUMBER["text"])}</p><p class="meta">Source: <a href="{NUMBER["url"]}" style="color:var(--blue);text-decoration:underline">{e(NUMBER["src"])}</a></p>
<div class="body"><h2>On the Move</h2><p>Controller and chief accounting officer appointments this month. <a href="on-the-move.html">See CFO moves too</a>.</p></div>
<div class="scroll">{moves_table(ACCT_MOVES[:6])}</div>
<div class="body"><h2>From our partners</h2><p>This slot carries one labeled partner item per issue. <a href="contact.html">Contact us for PR and advertising opportunities</a>.</p></div>
</article>
<aside class="side">{signup("Get the next issue", fid="b1")}{adbox()}</aside>
</div></div>"""
    page("briefing-issue-1.html", "The Briefing, preview issue | Controller Today", body, current="briefing.html", form=True,
         desc="A preview of the Wednesday Briefing for controllers: five news stories, one number and the month's accounting appointments.")


def briefing_page():
    parts = [("Five stories", "The week's most useful pieces for the accounting team, from Controller Today and elsewhere, each with one line on why it matters."),
             ("One number", "A single figure worth knowing, always with its source."),
             ("On the Move", "New CFO, controller and chief accounting officer appointments, each linked to the company's filing or announcement."),
             ("One partner slot", "At most one paid item, always labeled.")]
    rows = "".join(f'<tr><td><b>{e(t)}</b></td><td>{e(d)}</td></tr>' for t, d in parts)
    body = f"""{phead("The Briefing", "A five-minute email for controllers and their teams, every Wednesday at 6 AM ET. Free.", "The Briefing", "Newsletter")}
<div class="wrap main"><div class="cols">
<div>
<section class="col sec"><div class="sh"><h2>What each issue holds</h2></div><table><tbody>{rows}</tbody></table></section>
<section class="col"><div class="sh"><h2>Past issues</h2></div>
<ul class="list"><li><a href="briefing-issue-1.html">{ph("briefing-1")}</a><div><span class="cat">{e(BRIEFING_ISSUE["label"])}</span><h3><a href="briefing-issue-1.html">AI in the close, a smaller PCAOB budget and a new debt proposal</a></h3><p class="meta">{e(BRIEFING_ISSUE["date"])}</p></div></li></ul></section>
</div>
<aside class="side">{signup(fid="p1")}{adbox()}</aside>
</div></div>"""
    page("briefing.html", "The Briefing | Controller Today", body, current="briefing.html", form=True)


def moves_page():
    body = f"""{phead("On the Move", "New CFOs, controllers and chief accounting officers at US companies, taken from SEC filings and company announcements. Updated monthly.", "On the Move", "People")}
<div class="wrap main"><div class="cols">
<div>
<section class="col sec" id="cfo"><div class="sh"><h2>CFO moves, {e(MOVES_MONTH)}</h2></div><div class="scroll">{moves_table(CFO_MOVES)}</div></section>
<section class="col sec" id="accounting"><div class="sh"><h2>Controller and CAO moves, {e(MOVES_MONTH)}</h2></div><div class="scroll">{moves_table(ACCT_MOVES)}</div>
<p class="note">Public companies report officer changes, including principal accounting officers, under Item 5.02 of Form 8-K. Each entry links to the filing or release it comes from.</p></section>
<section class="prose"><h2>Send an appointment</h2>
<p>Listings are free. Send the person's name, new role, company, start date and a link to the public announcement through the <a href="contribute.html">contribute form</a>. We list appointments only once they are public.</p></section>
</div>
<aside class="side">{jobs_box()}{signup("Get On the Move by email", "Appointments arrive with the Briefing every Wednesday.", fid="m1")}{adbox()}</aside>
</div></div>"""
    page("on-the-move.html", f"CFO and controller moves, {MOVES_MONTH} | Controller Today", body, current="on-the-move.html", form=True,
         desc=f"New CFO, controller and chief accounting officer appointments at US companies in {MOVES_MONTH}, each linked to its SEC filing or announcement.")


def jobs_page():
    rows = "".join(f"<tr><td data-l='Role'><b><a href='{j['url']}'>{e(j['title'])}</a></b></td><td data-l='Company'>{e(j['company'])}</td><td data-l='Company size'>{e(j['size'])}</td>"
                   f"<td data-l='Location'>{e(j['where'])}</td><td data-l='Pay listed'>{e(j['pay'])}</td></tr>" for j in JOBS)
    body = f"""{phead("Jobs", "Open controller, assistant controller and accounting director roles at mid-size and large US companies, linked to each company's own careers page. Updated every two weeks.", "Jobs", "Careers")}
<div class="wrap main"><div class="cols">
<div>
<section class="col sec"><div class="sh"><h2>Open roles, checked {e(JOBS_CHECKED)}</h2></div>
<div class="scroll"><table class="stack"><thead><tr><th>Role</th><th>Company</th><th>Company size</th><th>Location</th><th>Pay listed</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">We checked each posting was open on its careers page on {e(JOBS_CHECKED)}. Roles close without notice, so the company's page is the final word. Company size is our label: \"public\" means listed on a US exchange, and sizes for private companies are our estimate. We link to postings and don't copy job descriptions.</p></section>
<section class="prose"><h2>Hiring a controller?</h2>
<p>Listings are free while the site is new. Send the role, company, location and a link to the posting through the <a href="contribute.html">contribute form</a>. Paid featured listings will come later.</p>
<p>Writing the posting? Our <a href="controller-job-description.html">controller job description</a> has a template and public pay data.</p></section>
</div>
<aside class="side">{moves_box(CFO_MOVES[:5], "CFO moves")}{signup(fid="j1")}</aside>
</div></div>"""
    page("jobs.html", "Controller jobs and accounting leadership roles", body, current="jobs.html", form=True,
         desc="Open controller, assistant controller and chief accounting officer jobs, linked to each company's careers page and checked every two weeks.")


def company_news():
    body = f"""{phead("Partner news", "Paid announcements from companies that sell to accounting teams. Each one is written up by our editors, labeled as paid, and kept apart from our own reporting.", "Partner news", "Paid")}
<div class="wrap main"><div class="cols">
<section class="col">{prbox()}
<div class="prose" style="margin-top:18px"><h2>How partner news works</h2><ul>
<li>Your announcement, written up by our editors as a 400 to 450 word news item.</li>
<li>Labeled "Partner news \u00b7 Paid" on the page, in every list and in email.</li>
<li>Published within 2 working days of payment, and placed in the next Briefing.</li>
<li>Paying doesn't buy coverage, a review or a mention in our own reporting.</li></ul></div></section>
<aside class="side">{signup(fid="c1")}</aside>
</div></div>"""
    page("partner-news.html", "Partner news and PR opportunities | Controller Today", body, current="advertise.html", form=True,
         desc="Partner news on Controller Today: labeled, paid announcements from companies that sell to accounting teams. Contact us for PR and advertising.")


def advertise():
    body = f"""{phead("Reach the in-house accounting team", "Controllers, chief accounting officers, assistant controllers, accounting managers, and AP, AR and close leads at US companies with $50M to $2B in revenue. They run the close and usually choose its tools.", "Advertise", "Advertise")}
<div class="wrap main">
<section class="prose sec"><h2>Who reads it</h2>
<p>Readers sign up themselves: we never buy lists or send cold email. Controller Today is new, so we share the current subscriber count, open rate and job-title mix in the media kit rather than print a number that will be out of date next month.</p></section>
<div class="sh" id="partner-news"><h2>Formats and prices</h2></div>
<div class="offers two sec">
<div class="offer"><h3>Partner news</h3><p class="p">From $1,000</p><ul>
<li>Your announcement, written up by our editors as a 400 to 450 word news item</li>
<li>Labeled "Partner news" and listed on the Partner news page and in the relevant topic</li>
<li>In the Partner news band on the homepage, and in the next Briefing</li>
<li>Published within 2 working days of payment</li></ul></div>
<div class="offer later"><h3>Roundtables and the Index</h3><p class="p">On request</p><ul>
<li>A 60-minute virtual roundtable with 8 to 12 controllers, plus a recap article</li>
<li>Sponsorship of the quarterly survey of accounting teams</li>
<li>Available once the list passes 1,000 subscribers</li></ul></div>
</div>
<p class="note sec">Prices in US dollars, before any taxes. Display ads (728 x 90 and 300 x 250) are priced in the media kit.</p>
<div class="cols">
<section class="prose"><h2>Rules for paid items</h2><ul>
<li>Every paid item is labeled on the page, in lists and in email.</li>
<li>We edit paid items for accuracy and clarity, and we can decline any of them.</li>
<li>Paying for partner news does not buy coverage, a review or a mention in our own reporting.</li>
<li>Claims about a product are stated as the company's own.</li></ul>
<h2>How buying works</h2>
<ol class="steps"><li>Send your announcement or idea with the form.</li><li>We confirm the format and send an invoice.</li><li>Partner news goes live within 2 working days of payment.</li></ol></section>
<aside class="side"><div class="box"><h3>Request the media kit</h3>
<form data-form="kit" novalidate>
<label for="k-name">Name</label><input id="k-name" name="name" autocomplete="name">
<label for="k-email">Work email</label><input id="k-email" name="email" type="email" autocomplete="email">
<label for="k-co">Company</label><input id="k-co" name="company" autocomplete="organization">
<label for="k-want">What you'd like to promote</label><textarea id="k-want" name="want"></textarea>
<button class="btn" type="submit">Request the media kit</button><p class="msg" role="status"></p>
<p class="note">This form isn't connected yet, so nothing is sent from this preview.</p></form></div></aside>
</div></div>"""
    page("advertise.html", "Advertise | Controller Today", body, form=True)


def prose_page(fname, title, kick, lede, inner, side=None, form=False):
    side = side if side is not None else signup(fid="x1")
    body = f"""{phead(title, lede, e(title), kick)}
<div class="wrap main"><div class="cols"><div>{inner}</div><aside class="side">{side}</aside></div></div>"""
    page(fname, f"{title} | Controller Today", body, form=True if side else form)


def contact_form(fid):
    return f"""<form data-form="contact" novalidate>
<label for="{fid}-type">What is this about?</label><select id="{fid}-type" name="type"><option value="">Choose one</option><option>Partner news (paid)</option><option>An appointment for On the Move</option><option>An opinion pitch</option><option>A correction</option><option>Something else</option></select>
<label for="{fid}-name">Name</label><input id="{fid}-name" name="name" autocomplete="name">
<label for="{fid}-email">Work email</label><input id="{fid}-email" name="email" type="email" autocomplete="email">
<label for="{fid}-msg">Message</label><textarea id="{fid}-msg" name="message"></textarea>
<button class="btn" type="submit">Send</button><p class="msg" role="status"></p>
<p class="note">This form isn't connected yet, so nothing is sent from this preview.</p></form>"""


def others():
    prose_page("about.html", "About Controller Today", "About",
               "Independent news and analysis for the in-house accounting team at US companies with $50M to $2B in revenue.",
               """<section class="prose">
<h2>What we cover</h2>
<p>How the close, reporting, controls and the accounting team are changing, with most attention on AI and new software. We treat AI as a question of spending and controls, not a tool review.</p>
<h2>Who it's for</h2>
<p>Controllers, chief accounting officers, assistant controllers, accounting managers, and AP, AR and close leads. Not CPA firms.</p>
<h2>Who runs it</h2>
<p class="samplebox">The editor's name and short bio go here before launch, along with the contributing editor, a former chief accounting officer.</p>
<h2 id="standards">Editorial standards</h2>
<h3>Numbers come with sources</h3><p>Every figure links to where it came from: a filing, an earnings call transcript, a named survey, a regulator's release or a public announcement.</p>
<h3>Public sources only</h3><p>Our analysis is built from public material. We don't publish anonymous claims about named companies.</p>
<h3>How we use AI</h3><p>AI tools may help with research and first drafts. A person checks and edits every piece before it is published.</p>
<h2 id="paid">How we label paid work</h2>
<ul><li>Paid items carry the label "Partner news · Paid" on the page, in every list and in email.</li>
<li>The paying company is named on every paid item.</li>
<li>Partner news sits in its own section and its own band on the homepage, apart from our analysis.</li>
<li>Paying for partner news does not buy coverage, a review or a mention in our own reporting, and claims about a product are stated as the company's own.</li></ul>
<h2 id="corrections">Corrections</h2><p>Send a correction through the contact page. Corrected pieces carry a dated note saying what changed, and corrections will be listed here once the site launches.</p>
</section>""")
    prose_page("contribute.html", "Contribute", "Contribute",
               "Three ways to get something in front of Controller Today's editors.",
               """<div class="offers sec">
<div class="offer"><h3>Partner news</h3><p class="p" style="font-size:22px;color:var(--paid)">From $1,000</p><p>Paid partner news, written up by our editors and labeled. <a href="advertise.html#partner-news" style="color:var(--blue);font-weight:700">See how it works</a></p></div>
<div class="offer"><h3>An appointment</h3><p class="p" style="font-size:22px">Free</p><p>Send a new controller, CAO or VP accounting appointment once it is public, with a link to the announcement.</p></div>
<div class="offer"><h3>An opinion pitch</h3><p class="p" style="font-size:22px">Free</p><p>For people who work in accounting teams. Vendors can use the partner formats instead.</p></div>
</div>""", side=f'<div class="box"><h3>Send it to the editors</h3>{contact_form("cf")}</div>')
    prose_page("contact.html", "Contact", "Contact", "Questions, corrections and partnership enquiries.",
               """<section class="prose"><h2>Email</h2><p class="samplebox">The contact email address will be set up before launch.</p>
<h2>Corrections</h2><p>Tell us the page, what's wrong and your source. We reply to every correction.</p>
<h2>Advertising</h2><p>See <a href="advertise.html">formats and prices</a>, or request the media kit there.</p></section>""",
               side=f'<div class="box"><h3>Send a message</h3>{contact_form("ct")}</div>')
    draft = '<p class="samplebox">Draft for the preview. This page needs legal review before launch.</p>'
    prose_page("privacy.html", "Privacy", "Legal", "How Controller Today handles the information you give it.",
               f"""<section class="prose">{draft}
<h2>What we collect</h2><p>Your work email and role when you sign up for the Briefing, and whatever you send through our forms.</p>
<h2>How we use it</h2><p>To send the email you signed up for, reply to you, and count readers in aggregate for the media kit. We don't sell your details or share them with partners.</p>
<h2>Unsubscribing and deletion</h2><p>Every email has an unsubscribe link. You can ask us to delete your details through the contact page.</p>
<h2>Services we use</h2><p>The email and form services will be named here once they are chosen.</p></section>""", side="")
    prose_page("terms.html", "Terms", "Legal", "The terms for using Controller Today.",
               f"""<section class="prose">{draft}
<h2>Using the site</h2><p>You may read, share links to and quote short passages from our content with credit. Republishing whole pieces needs our permission.</p>
<h2>Not advice</h2><p>Our content is news and analysis. It is not accounting, legal, tax or investment advice.</p>
<h2>Partner content</h2><p>Partner news items are paid for and labeled. Claims in them are the company's own.</p>
<h2>Governing law</h2><p>To be set during legal review.</p></section>""", side="")
    hubs = "".join(f'<li><a href="{h["id"]}.html">{e(h["name"])}</a></li>' for h in HUBS)
    prose_page("404.html", "Page not found", "404", "That page doesn't exist, or it has moved.",
               f'<section class="prose"><p>Try the <a href="index.html">homepage</a> or one of our topics:</p><ul>{hubs}</ul></section>', side=most_read())


def analysis_page():
    body = f"""{phead("All articles", "Guides and explainers for the in-house accounting team, built from filings, regulators' releases and published data. Every source is linked.", "Articles", "Articles")}
<div class="wrap main"><div class="cols">
<section class="col"><div class="sh"><h2>Newest first</h2></div><ul class="list">{"".join(list_item(s) for s in editorial())}</ul></section>
<aside class="side">{signup(fid="an1")}{adbox()}</aside>
</div></div>"""
    page("analysis.html", "All articles | Controller Today", body, current="analysis.html", desc="Guides and explainers for controllers on the close, SOX, SEC reporting, AI and careers.")


def news_page():
    body = f"""{phead("News", "Short news stories for the accounting team, each linked to its source. Every item in the Wednesday Briefing is also posted here.", "News", "In brief")}
<div class="wrap main"><div class="cols">
<section class="col"><div class="sh"><h2>Newest first</h2></div><ul class="list">{"".join(list_item(s) for s in news())}</ul>
</section>
<aside class="side">{signup(fid="nw1")}{adbox()}</aside>
</div></div>"""
    page("news.html", "Accounting news for controllers | Controller Today", body, current="news.html", desc="Short, sourced news for controllers: SEC, FASB and PCAOB actions and what they mean for the in-house accounting team.")


def build():
    news_page()
    analysis_page()
    for s in STORIES:
        story_page(s)
    for h in HUBS:
        hub_page(h)
    briefing_issue()
    briefing_page()
    moves_page()
    jobs_page()
    company_news()
    advertise()
    others()

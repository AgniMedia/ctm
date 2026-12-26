"""Every page after the homepage, in the v2 trade news layout. Content is unchanged from the first build."""
import os
import launch
from build import OUT
import markdown
from photos import PHOTOS, img_path
from build import (nice, month_name, added_note, MONTHS, page, ph, photo_credit, cat, meta, signup, inline_signup, moves_box, moves_table, jobs_box, list_item, adbox, prbox, editorial, partner, news,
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
        if s["kind"] == "news":
            arch = (f'<span>Added to the <a href="2026.html#m{s["month"]}">2026 archive</a> {nice(s["added"])}</span>' if added_note(s) else "")
            byline = f'<span>By the <b>Controller Today desk</b></span><span>Event date {e(s["date"])}</span>{arch}<span>{s["mins"]} min read</span>'
        else:
            arch = f'<span>Filed under <a href="2026.html#m{s["month"]}">{month_name(s["month"])}</a></span>' if s.get("month") else ""
            chk = f'<span>Facts checked {e(s["checked"])}</span>' if s.get("checked") else ""
            byline = f'<span>By the <b>Controller Today desk</b></span><span>Added {e(s["date"])}</span>{chk}{arch}<span>{s["mins"]} min read</span>'
        caption = f"Photo to come: {HINT.get(s['slug'], 'licensed editorial image')}."
        sample = ""
        text, src = split_sources(s["md"])
        guide = ""
        if s["kind"] == "pillar":
            kids = [x for x in STORIES if x.get("pillar") == s["slug"]]
            guide = ('<div class="box guidebox"><h3>In this guide series</h3><ol class="links">'
                     + "".join(f'<li><a href="{url(x)}">{e(x["title"])}</a></li>' for x in kids) + '</ol></div>')
        elif s.get("pillar") and any(x["slug"] == s["pillar"] for x in STORIES):
            p = next(x for x in STORIES if x["slug"] == s["pillar"])
            guide = f'<div class="partof">Part of our guide: <a href="{url(p)}">{e(p["title"])}</a></div>'
        srchtml = f'<div class="sources"><h2>Sources</h2>{md_html(src)}</div>' if src else ""
        body = f'{guide}<div class="body">{md_html(text)}</div>{srchtml}'
        typ = "NewsArticle" if s["kind"] == "news" else "Article"
        if s["kind"] == "wiki":
            guide = '<div class="partof">Part of the <a href="controller-wiki.html">Controller Wiki</a>, the encyclopedia and glossary for controllers.</div>' + guide
        ld = [{"@context": "https://schema.org", "@type": typ, "headline": s["title"], "description": s["dek"], **({"image": f'{SITE_URL}/{img_path(s["slug"])}'} if s["slug"] in PHOTOS else {}),
               "datePublished": s.get("added") or s["iso"], "dateModified": s.get("added") or s["iso"], "url": f'{SITE_URL}/{url(s)}',
               "author": {"@type": "Organization", "name": "Controller Today"},
               "publisher": {"@type": "Organization", "name": "Controller Today"}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                  ({"@type": "ListItem", "position": 2, "name": "Controller Wiki", "item": f"{SITE_URL}/controller-wiki.html"} if s["kind"] == "wiki" else {"@type": "ListItem", "position": 2, "name": "Software guide", "item": f"{SITE_URL}/software-guide.html"} if s.get("items") else {"@type": "ListItem", "position": 2, "name": hub["name"], "item": f'{SITE_URL}/{s["hub"]}.html'}),
                  {"@type": "ListItem", "position": 3, "name": s["title"]}]}]
        if s.get("items"):
            ld.append({"@context": "https://schema.org", "@type": "ItemList", "name": s["title"],
                       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n} for i, n in enumerate(s["items"].split("|"))]})
        if s["kind"] == "wiki":
            ld.append({"@context": "https://schema.org", "@type": "DefinedTerm", "name": s["keyword"].capitalize() if s["keyword"].islower() else s["keyword"],
                       "description": s["dek"].split(". ")[0] + ".", "url": f'{SITE_URL}/{url(s)}',
                       "inDefinedTermSet": f"{SITE_URL}/controller-wiki.html"})
    tags = f'<div class="tags"><a href="{s["hub"]}.html">{e(hub["name"])}</a><a href="analysis.html">All articles</a><a href="news.html">News</a></div>'
    more = [x for x in editorial() if x["slug"] != s["slug"] and x not in related][:4]
    more_html = f'<section class="col more"><div class="sh"><h2>More from Controller Today</h2><a href="analysis.html">All articles</a></div><ul class="list">{"".join(list_item(x) for x in more)}</ul></section>'
    crumb = ('<a href="software-guide.html">Software guide</a>' if s.get("items") else f'<a href="{s["hub"]}.html">{e(hub["name"])}</a>')
    content = f"""<div class="wrap main"><div class="crumbs"><a href="index.html">Home</a> \u203a {crumb}</div>
<div class="cols">
<article class="art">
{top}{cat(s)}
<h1>{e(s["title"])}</h1>
<p class="dek">{e(s["dek"])}</p>
<div class="byline">{byline}</div>
{(ph(s["slug"], "wide", caption=True) + "<p class=\"caption\">" + (photo_credit(s["slug"]) or e(caption)) + "</p>") if s["slug"] in PHOTOS else ""}
{sample}{why}{body}{inline_signup("i1")}{tags}
</article>
<aside class="side">{signup(fid="a1")}<div class="box"><h3>More in {e(hub["name"])}</h3><ul class="links">{rel}</ul></div>{adbox()}</aside>
</div>{more_html}</div>"""
    title = s.get("seo_title") or s["title"]
    full = f"{title} | Controller Today"
    page(url(s), full if len(full) <= 60 else title, content, current=f'{s["hub"]}.html', form=True, desc=s.get("description") or s["dek"], ld=ld,
         ogtype="article" if s["kind"] != "partner" else "website")


def hub_page(h):
    items = [s for s in STORIES if s["hub"] == h["id"] and s["kind"] != "wiki"]
    if not items:  # live builds: a topic page appears once it has something in it
        return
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
<h1>The Briefing: a new debt proposal, QC 1000 takes effect and a smaller PCAOB budget</h1>
<div class="byline"><span>{e(BRIEFING_ISSUE["date"])}</span><span>5 min read</span></div>
<div class="samplebox">Preview issue. It shows how the weekly email reads on the web; the stories, number and appointments are real.</div>
<div class="body"><p>Good morning. This week: FASB's debt proposal and its new reporting frequency project, a new quality control standard for your auditors, FASB's 2027 XBRL taxonomies and the PCAOB's 2027 budget.</p>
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
    past = "" if launch.live() else f"""<section class="col"><div class="sh"><h2>Past issues</h2></div>
<ul class="list"><li><a href="briefing-issue-1.html">{ph("briefing-1")}</a><div><span class="cat">{e(BRIEFING_ISSUE["label"])}</span><h3><a href="briefing-issue-1.html">A new debt proposal, QC 1000 takes effect and a smaller PCAOB budget</a></h3><p class="meta">{e(BRIEFING_ISSUE["date"])}</p></div></li></ul></section>"""
    body = f"""{phead("The Briefing", "A five-minute email for controllers and their teams. It launches soon and will go out on Wednesdays. Free.", "The Briefing", "Newsletter")}
<div class="wrap main"><div class="cols">
<div>
<section class="col sec"><div class="sh"><h2>What each issue holds</h2></div><table><tbody>{rows}</tbody></table></section>
{past}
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
<p class="note">Public companies report changes in certain officers, including the principal accounting officer, under Item 5.02 of Form 8-K. Each entry links to the filing or release it comes from.</p></section>
<section class="prose"><h2>Send an appointment</h2>
<p>Listings are free. Send the person's name, new role, company, start date and a link to the public announcement through the <a href="contribute.html">contribute form</a>. We list appointments only once they are public.</p></section>
</div>
<aside class="side">{jobs_box()}{signup("Get On the Move by email", "Appointments will also come with the Briefing on Wednesdays once it launches.", fid="m1")}{adbox()}</aside>
</div></div>"""
    page("on-the-move.html", f"CFO and controller moves, {MOVES_MONTH} | Controller Today", body, current="on-the-move.html", form=True,
         desc=f"New CFO, controller and chief accounting officer appointments at US companies in {MOVES_MONTH}, each linked to its SEC filing or announcement.")


def jobs_page():
    def mode(w):
        w = w.lower()
        return "remote" if "remote" in w else ("hybrid" if "hybrid" in w else "site")
    nr = sum(1 for j in JOBS if mode(j["where"]) == "remote"); nh = sum(1 for j in JOBS if mode(j["where"]) == "hybrid")
    filt = (f'<div class="jobfilter" role="group" aria-label="Filter by work arrangement"><button type="button" class="on" data-f="all">All ({len(JOBS)})</button>'
            f'<button type="button" data-f="remote">Remote ({nr})</button><button type="button" data-f="hybrid">Hybrid ({nh})</button></div>')
    fjs = ('<script>document.querySelectorAll(".jobfilter button").forEach(b=>b.addEventListener("click",()=>{'
           'document.querySelectorAll(".jobfilter button").forEach(x=>x.classList.toggle("on",x===b));'
           'const f=b.dataset.f;document.querySelectorAll("tr[data-mode]").forEach(r=>{r.hidden=!(f==="all"||r.dataset.mode===f);});}));</script>')
    rows = "".join(f"<tr data-mode='{mode(j['where'])}'><td data-l='Role'><b><a href='{j['url']}'>{e(j['title'])}</a></b></td><td data-l='Company'>{e(j['company'])}</td><td data-l='Company size'>{e(j['size'])}</td>"
                   f"<td data-l='Location'>{e(j['where'])}</td><td data-l='Pay listed'>{e(j['pay'])}</td></tr>" for j in JOBS)
    body = f"""{phead("Jobs", "Open controller, assistant controller and accounting director roles at US companies, linked to each company's own careers page. Updated every two weeks.", "Jobs", "Careers")}
<div class="wrap main"><div class="cols">
<div>
<section class="col sec"><div class="sh"><h2>Open roles, checked {e(JOBS_CHECKED)}</h2></div>
{filt}<div class="scroll"><table class="stack"><thead><tr><th>Role</th><th>Company</th><th>Company size</th><th>Location</th><th>Pay listed</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">We checked each posting was open on its careers page on {e(JOBS_CHECKED)}. Roles close without notice, so the company's page is the final word. The filter uses the location as each posting states it; a role with no remote or hybrid mention shows under All only. Company size is our label: \"public\" means listed on a US exchange, and sizes for private companies are our estimate. We link to postings and don't copy job descriptions.</p></section>
<section class="prose"><h2>Hiring a controller?</h2>
<p>Listings are free while the site is new. Send the role, company, location and a link to the posting through the <a href="contribute.html">contribute form</a>. Paid featured listings will come later.</p>
<p>Writing the posting? Our <a href="controller-job-description.html">controller job description</a> has a template and public pay data.</p></section>
</div>
<aside class="side">{moves_box(CFO_MOVES[:5], "CFO moves")}{signup(fid="j1")}</aside>
</div></div>{fjs}"""
    page("jobs.html", "Controller jobs and accounting leadership roles", body, current="jobs.html", form=True,
         desc="Open controller, assistant controller and accounting director jobs, linked to each company's careers page and checked every two weeks.")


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
<p>Readers sign up themselves: we never buy lists or send cold email. Controller Today launched in December 2026, so we don't publish subscriber or open-rate figures yet.</p></section>
<div class="sh" id="partner-news"><h2>Formats and prices</h2></div>
<div class="offers two sec">
<div class="offer"><h3>Partner news</h3><p class="p">From $1,000</p><ul>
<li>Your announcement, written up by our editors as a 400 to 450 word news item</li>
<li>Labeled "Partner news" and listed on the <a href="partner-news.html">Partner news page</a> and in the relevant topic</li>
<li>In the Partner news band on the homepage, and in the next Briefing</li>
<li>Published within 2 working days of payment</li></ul></div>
<div class="offer later"><h3>Roundtables and the Index</h3><p class="p">On request</p><ul>
<li>A 60-minute virtual roundtable with 8 to 12 controllers, plus a recap article</li>
<li>Sponsorship of the quarterly survey of accounting teams</li></ul></div>
</div>
<p class="note sec">Prices in US dollars, before any taxes. Display ads (728 x 90 and 300 x 250) are priced on request.</p>
<div class="cols">
<section class="prose"><h2>Rules for paid items</h2><ul>
<li>Every paid item is labeled on the page, in lists and in email.</li>
<li>We edit paid items for accuracy and clarity, and we can decline any of them.</li>
<li>Paying for partner news does not buy coverage, a review or a mention in our own reporting.</li>
<li>Claims about a product are stated as the company's own.</li></ul>
<h2>How buying works</h2>
<ol class="steps"><li>Send your announcement or idea with the form.</li><li>We confirm the format and send an invoice.</li><li>Partner news goes live within 2 working days of payment.</li></ol></section>
<aside class="side"><div class="box"><h3>Ask about advertising</h3>
<form data-form="kit" novalidate>
<label for="k-name">Name</label><input id="k-name" name="name" autocomplete="name">
<label for="k-email">Work email</label><input id="k-email" name="email" type="email" autocomplete="email">
<label for="k-co">Company</label><input id="k-co" name="company" autocomplete="organization">
<label for="k-want">What you'd like to promote</label><textarea id="k-want" name="want"></textarea>
<button class="btn" type="submit">Send</button><p class="msg" role="status"></p>
<p class="note">This form isn't connected yet. Please email <a href="mailto:contactus@controllertoday.com">contactus@controllertoday.com</a> instead.</p></form></div></aside>
</div></div>"""
    page("advertise.html", "Advertise | Controller Today", body, form=True)


def prose_page(fname, title, kick, lede, inner, side=None, form=False):
    side = side if side is not None else signup(fid="x1")
    body = f"""{phead(title, lede, e(title), kick)}
<div class="wrap main"><div class="cols"><div>{inner}</div><aside class="side">{side}</aside></div></div>"""
    page(fname, f"{title} | Controller Today", body, form=True if side else form)


def contact_form(fid):
    return f"""<form data-form="contact" novalidate>
<label for="{fid}-type">What is this about?</label><select id="{fid}-type" name="type"><option value="">Choose one</option><option>An appointment for On the Move</option><option>An opinion pitch</option><option>A correction</option><option>Something else</option></select>
<label for="{fid}-name">Name</label><input id="{fid}-name" name="name" autocomplete="name">
<label for="{fid}-email">Work email</label><input id="{fid}-email" name="email" type="email" autocomplete="email">
<label for="{fid}-msg">Message</label><textarea id="{fid}-msg" name="message"></textarea>
<button class="btn" type="submit">Send</button><p class="msg" role="status"></p>
<p class="note">This form isn't connected yet. Please email <a href="mailto:contactus@controllertoday.com">contactus@controllertoday.com</a> instead.</p></form>"""


def others():
    prose_page("about.html", "About Controller Today", "About",
               "Independent news and analysis for the in-house accounting team at US companies with $50M to $2B in revenue.",
               """<section class="prose">
<h2>What we cover</h2>
<p>How the close, reporting, controls and the accounting team are changing, with most attention on AI and new software. We treat AI as a question of spending and controls, not a tool review.</p>
<h2>Who it's for</h2>
<p>Controllers, chief accounting officers, assistant controllers, accounting managers, and AP, AR and close leads. Not CPA firms.</p>
<h2 id="standards">Editorial standards</h2>
<h3>Numbers come with sources</h3><p>Every figure links to where it came from: a filing, an earnings call transcript, a named survey, a regulator's release or a public announcement.</p>
<h3>Public sources only</h3><p>Our analysis is built from public material. We don't publish anonymous claims about named companies.</p>
<h3>How we use AI</h3><p>AI tools may help with research and first drafts. Every piece is checked against its sources before it is published.</p>
<h2 id="paid">How we label paid work</h2>
<ul><li>Paid items carry the label "Partner news · Paid" on the page, in every list and in email.</li>
<li>The paying company is named on every paid item.</li>
<li>Partner news sits in its own section, apart from our analysis.</li>
<li>Paying for partner news does not buy coverage, a review or a mention in our own reporting, and claims about a product are stated as the company's own.</li></ul>
<h2 id="corrections">Corrections</h2><p>Email corrections to <a href="mailto:contactus@controllertoday.com">contactus@controllertoday.com</a>. Corrected pieces carry a dated note saying what changed.</p>
</section>""")
    prose_page("contribute.html", "Contribute", "Contribute",
               "Two ways to get something in front of Controller Today's editors.",
               """<div class="offers sec">
<div class="offer"><h3>An appointment</h3><p class="p" style="font-size:22px">Free</p><p>Send a new controller, CAO or VP accounting appointment once it is public, with a link to the announcement.</p></div>
<div class="offer"><h3>An opinion pitch</h3><p class="p" style="font-size:22px">Free</p><p>For people who work in accounting teams.</p></div>
</div>""", side=f'<div class="box"><h3>Send it to the editors</h3>{contact_form("cf")}</div>')
    prose_page("contact.html", "Contact", "Contact", "Questions and corrections.",
               """<section class="prose"><h2>Email</h2><p>Write to us at <a href="mailto:contactus@controllertoday.com">contactus@controllertoday.com</a>. The forms on this site aren't connected yet, so please use email for now.</p>
<h2>Corrections</h2><p>Tell us the page, what's wrong and your source. We read every correction and fix confirmed errors.</p></section>""",
               side=f'<div class="box"><h3>Send a message</h3>{contact_form("ct")}</div>')
    mail = '<a href="mailto:contactus@controllertoday.com">contactus@controllertoday.com</a>'
    prose_page("privacy.html", "Privacy", "Legal", "How Controller Today handles the information you give it.",
               f"""<section class="prose"><p class="meta">Last updated December 25, 2026</p>
<h2>Who this covers</h2><p>This page covers www.controllertoday.com and email you exchange with us. "We" means Controller Today, the publisher of this site. For anything about your information, write to {mail}.</p>
<h2>Reading the site</h2><p>You can read everything here without an account. We don't use advertising trackers, and we don't set cookies for readers.</p>
<p>The site is hosted on GitHub Pages. GitHub logs and stores visitors' IP addresses for security, as described in the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a>.</p>
<h2>When you email us</h2><p>We receive your email address, your name if you give it, and whatever you write. We use it to reply, to check a correction or to consider the news you sent.</p>
<h2>The Briefing and forms</h2><p>Sign-up for the Briefing and the forms on this site aren't open yet, so they don't collect anything. Before they open, we will update this page to say what they collect and which services handle it.</p>
<h2>People named in our coverage</h2><p>On the Move and our news stories name people in their professional roles, using company filings and public announcements. If something about you is wrong or out of date, email us with a source and we will check it.</p>
<h2>Sharing</h2><p>We don't sell your information or give it to advertisers. We may share it if the law requires it, or with a service that runs our email or website for us.</p>
<h2>How long we keep it</h2><p>We keep emails for as long as we need them to deal with your message and to keep a record of corrections.</p>
<h2>Your choices</h2><p>You can ask us what we hold about you, or ask us to correct or delete it, by writing to {mail}. Depending on where you live, the law may give you further rights, and you can also complain to your local data protection authority.</p>
<h2>Children</h2><p>This site is written for working accountants. It isn't meant for children, and we don't knowingly collect their information.</p>
<h2>Links to other sites</h2><p>We link to regulators, companies and other publishers. Their own privacy policies apply once you leave this site.</p>
<h2>Changes</h2><p>If we change this page, we will change the date at the top.</p></section>""", side="")
    prose_page("terms.html", "Terms", "Legal", "The terms for using Controller Today.",
               f"""<section class="prose"><p class="meta">Last updated December 25, 2026</p>
<h2>About these terms</h2><p>These terms apply when you use www.controllertoday.com. "We" means Controller Today, the publisher of this site. If you don't agree with them, please don't use the site.</p>
<h2>Using our content</h2><p>You may read our pages, share links to them and quote short passages with credit and a link. Republishing whole pieces, or copying the site in bulk, needs our written permission. Photos belong to their photographers and are used under license.</p>
<h2>Templates</h2><p>You may download our templates and use and adapt them inside your own company, free of charge. Please don't sell them or publish them as your own. Check every formula and date against your own policies before you rely on them.</p>
<h2>Not advice</h2><p>Our content is news and general information. It is not accounting, audit, legal, tax or investment advice. Rules and deadlines change, so check the linked source and ask a qualified adviser before you act.</p>
<h2>Accuracy</h2><p>We check pieces against their sources and correct confirmed errors, but we can't promise that every page is complete, current or free of mistakes. Email corrections to {mail}.</p>
<h2>What you send us</h2><p>If you send us news, an appointment or an opinion piece, you confirm that you have the right to share it. You allow us to edit and publish it. You keep ownership of it.</p>
<h2>Paid content</h2><p>Anything a company pays for is labeled. Claims in a paid item are the company's own.</p>
<h2>Company names and links</h2><p>Product and company names belong to their owners. Naming or linking to a company doesn't mean we endorse it, or that it endorses us. We aren't responsible for other sites.</p>
<h2>Fair use of the site</h2><p>Don't try to break, overload or gain unauthorized access to the site, and don't use it to break the law.</p>
<h2>Our responsibility</h2><p>The site is free and is provided as it is. As far as the law allows, we aren't liable for losses that come from using it or relying on it. Nothing here limits any right or liability that the law doesn't allow us to limit.</p>
<h2>Changes and contact</h2><p>We may update these terms, and the date at the top shows the latest version. Questions go to {mail}.</p></section>""", side="")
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
    groups = ""
    items = news()
    for m in sorted({x["month"] for x in items}, reverse=True):
        g = [x for x in items if x["month"] == m]
        groups += f'<div class="sh" id="m{m}"><h2>{month_name(m)}</h2><a href="2026.html#m{m}">Month in the archive</a></div><ul class="list">{"".join(list_item(x) for x in g)}</ul>'
    note = ('<p class="note archnote">Dates on news stories are the date of the event. We started Controller Today in December 2026, '
            'so stories about earlier events were written and added to the <a href="2026.html">2026 archive</a> on December 21, 2026, using what is known now.</p>')
    body = f"""{phead("News", "Short news stories for the accounting team, each linked to its source. Every item in the Wednesday Briefing is also posted here.", "News", "In brief")}
<div class="wrap main"><div class="cols">
<section class="col">{note}{groups}
</section>
<aside class="side">{signup(fid="nw1")}{adbox()}</aside>
</div></div>"""
    page("news.html", "Accounting news for controllers | Controller Today", body, current="news.html", desc="Short, sourced news for controllers: SEC, FASB and PCAOB actions and what they mean for the in-house accounting team.")


def archive_page():
    nav_m = "".join(f'<a href="#m2026-{i:02d}">{MONTHS[i-1][:3]}</a>' for i in range(1, 13))
    secs = ""
    for i in range(12, 0, -1):
        m = f"2026-{i:02d}"
        nw = [x for x in news() if x["month"] == m]
        ar = [x for x in editorial() if x.get("month") == m]
        nl = "".join(f'<li><span class="meta">{e(x["date"])}</span><a href="{url(x)}">{e(x["title"])}</a></li>' for x in nw) or '<li class="meta">No news stories for this month yet.</li>'
        al = "".join(f'<li><a href="{url(x)}">{e(x["title"])}</a></li>' for x in ar) or '<li class="meta">No articles filed here yet.</li>'
        secs += (f'<section class="archmonth" id="m{m}"><h2>{MONTHS[i-1]} 2026</h2><div class="archcols">'
                 f'<div><h3>News <span class="meta">({len(nw)})</span></h3><ul class="inbrief">{nl}</ul></div>'
                 f'<div><h3>Articles for this month <span class="meta">({len(ar)})</span></h3><ul class="links">{al}</ul></div></div></section>')
    intro = ("Every news story and article, filed by month. News is filed under the month the event happened. "
             "Articles are filed under the month they are most useful for, such as audit preparation in January. "
             "We started the site in December 2026, so everything here was written and added on or after December 21, 2026, using what is known now.")
    body = f"""{phead("The 2026 archive", intro, "2026 archive", "Archive")}
<div class="wrap main"><nav class="monthnav" aria-label="Months">{nav_m}</nav>{secs}</div>"""
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Controller Today 2026 archive", "url": f"{SITE_URL}/2026.html"}
    page("2026.html", "2026 accounting news and guides by month | Controller Today", body, current="2026.html", ld=ld,
         desc="2026 news for controllers month by month: SEC, FASB, PCAOB, AICPA and IRS actions, plus guides filed under the month they help with.")


def wiki_page():
    import wiki, re as _re
    def sl(t):
        return _re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    E = sorted(wiki.E, key=lambda x: x["t"].lower())
    letters = sorted({x["t"][0].upper() for x in E})
    az = "".join(f'<a href="#{sl(x["t"])}">{e(x["t"])}</a>' for x in E)
    chips = "".join(f'<button type="button" class="chip" data-g="{e(g)}">{e(g)}</button>' for g in wiki.GROUPS)
    secs = ""
    for g in wiki.GROUPS:
        items = ""
        for x in [y for y in E if y["g"] == g]:
            rel = ", ".join(f'<a href="#{sl(r)}">{e(r)}</a>' for r in x["rel"])
            more = f'<p class="wk-more"><a href="{x["link"]}">Read more</a></p>' if x["link"] else ""
            if x["link"] and x["link"].startswith(("controllership", "financial-controller.html")):
                more = f'<p class="wk-more"><a href="{x["link"]}">Read the full entry</a></p>'
            src = f'<p class="wk-src">Source: <a href="{x["src"][1]}" rel="nofollow">{e(x["src"][0])}</a></p>' if x.get("src") else ""
            items += (f'<article class="wk" id="{sl(x["t"])}" data-g="{e(g)}"><h3>{e(x["t"])}</h3><p class="wk-a">{e(x["a"])}</p>'
                      + (f'<p><b>For controllers:</b> {e(x["c"])}</p>' if x.get("c") else "")
                      + (f'<p><b>Example:</b> {e(x["ex"])}</p>' if x.get("ex") else "")
                      + (f'<p class="wk-rel">Related: {rel}</p>' if rel else "") + more + src + "</article>")
        secs += f'<section class="wkgroup" data-g="{e(g)}"><h2>{e(g)}</h2>{items}</section>'
    script = """<script>
(function(){var q=document.getElementById('wq'),cur='';function run(){var t=(q.value||'').toLowerCase();
document.querySelectorAll('.wk').forEach(function(a){var ok=(!t||a.textContent.toLowerCase().indexOf(t)>-1)&&(!cur||a.dataset.g===cur);a.hidden=!ok;});
document.querySelectorAll('.wkgroup').forEach(function(s){s.hidden=!s.querySelector('.wk:not([hidden])');});
document.getElementById('wcount').textContent=document.querySelectorAll('.wk:not([hidden])').length+' entries';}
q.addEventListener('input',run);document.querySelectorAll('.chip').forEach(function(b){b.addEventListener('click',function(){cur=(cur===b.dataset.g)?'':b.dataset.g;
document.querySelectorAll('.chip').forEach(function(c){c.setAttribute('aria-pressed',c.dataset.g===cur);});run();});});run();})();
</script>"""
    intro = ("Short, plain answers to the terms, standards and organizations controllers deal with, each linked to a fuller guide where we have one. "
             "Definitions of technical terms follow the standard or the regulator that sets them, in our own words.")
    body = f"""{phead("Controller Wiki", "The encyclopedia and glossary for controllers. " + intro, "Controller Wiki", "Wiki")}
<div class="wrap main wiki">
<div class="wtools"><label for="wq">Search the wiki</label><input id="wq" type="search" placeholder="Search terms, for example accrual or PCAOB" autocomplete="off"><span id="wcount" class="meta"></span>
<div class="chips" role="group" aria-label="Filter by topic">{chips}</div></div>
<details class="az"><summary>All {len(E)} entries, A to Z</summary><div class="azlist">{az}</div></details>
{secs}
<p class="note">See something wrong or missing? <a href="contact.html">Tell us</a>. Last reviewed December 23, 2026.</p>
</div>{script}"""
    ld = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "Controller Wiki", "url": f"{SITE_URL}/controller-wiki.html",
          "description": "The encyclopedia and glossary for controllers.",
          "hasDefinedTerm": [{"@type": "DefinedTerm", "name": x["t"], "description": x["a"], "url": f'{SITE_URL}/controller-wiki.html#{sl(x["t"])}'} for x in E]}
    page("controller-wiki.html", "Controller Wiki: glossary of accounting terms for controllers", body, current="controller-wiki.html", ld=ld,
         desc="Controller Wiki: plain definitions of accounting terms, standards and authorities such as GAAP, ASC 606, SOX 404, the SEC, FASB and PCAOB.")


def templates_pages():
    import tools_data as T
    cards = ""
    for t in T.TEMPLATES:
        meta = ('<p class="meta">Word file \u00b7 works in Word, Google Docs and LibreOffice</p>' if t.get("fmt") == "docx" else '<p class="meta">Excel file \u00b7 works in Excel, Google Sheets and LibreOffice</p>')
        cards += (f'<article class="tcard"><h2><a href="{t["slug"]}.html">{e(t["title"])}</a></h2><p>{e(t["answer"])}</p>'
                  f'{meta}'
                  f'<p><a class="btn" href="assets/templates/{t["file"]}" download>Download</a> <a class="btn ghost" href="{t["slug"]}.html">What\'s inside</a></p></article>')
    signnote = ('<div class="box signnote"><h3>Downloads are free</h3><p>Every template downloads directly, with no sign-up.</p></div>')
    body = f"""{phead("Templates", "Free Excel templates for the month-end close, reconciliations and accruals, and a Word resume template. Each has sample content marked in grey and a short how-to.", "Templates", "Tools")}
<div class="wrap main"><div class="cols"><section class="col"><div class="tgrid">{cards}</div>
<p class="note">We made these templates ourselves. They are free to use and change. Check the results before you rely on them.</p></section>
<aside class="side">{signnote}{adbox()}</aside></div></div>"""
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Controller Today templates", "url": f"{SITE_URL}/templates.html"}
    page("templates.html", "Free templates for controllers | Controller Today", body, current="templates.html", ld=ld,
         desc="Free templates for controllers: month-end close checklist, balance sheet reconciliation, accrual schedule, controller checklist and a resume template.")
    for t in T.TEMPLATES:
        inside = "".join(f"<li>{e(x)}</li>" for x in t["inside"])
        steps = "".join(f"<li>{e(x)}</li>" for x in t["steps"])
        others = "".join(f'<li><a href="{o["slug"]}.html">{e(o["title"])}</a></li>' for o in T.TEMPLATES if o is not t)
        body = f"""{phead(t["title"], t["answer"], '<a href="templates.html">Templates</a> \u203a ' + e(t["title"]), "Template")}
<div class="wrap main"><div class="cols"><section class="col"><div class="body">
<p><a class="btn" href="assets/templates/{t["file"]}" download>Download the {e(t["kw"])} ({".docx" if t.get("fmt") == "docx" else ".xlsx"})</a></p>
<h2>What's in the {e(t["kw"])}</h2><ul>{inside}</ul>
<h2>How to use it</h2><ol>{steps}</ol>
<h2>Example from the sample data</h2><p>{e(t["example"])}</p>
<h2>Notes</h2><p>{"Grey text is sample wording and every [bracket] is a fact to replace. The sample person is invented. The file has no macros and nothing connects to the internet." if t.get("fmt") == "docx" else "Blue text marks values you type, yellow cells are settings to change first, and black text is a formula. Grey rows are sample data to replace. The file has no macros and nothing connects to the internet."}</p>
<p>For the method behind it, read our guide: <a href="{t["guide"][0]}">{e(t["guide"][1])}</a>.</p>
</div></section><aside class="side"><div class="box"><h3>More templates</h3><ul class="links">{others}</ul></div>{adbox()}</aside></div></div>"""
        ld = [{"@context": "https://schema.org", "@type": "DigitalDocument", "name": t["title"], "description": t["answer"],
               "encodingFormat": ("application/vnd.openxmlformats-officedocument.wordprocessingml.document" if t.get("fmt") == "docx" else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"), "url": f'{SITE_URL}/assets/templates/{t["file"]}',
               "dateCreated": ("2026-12-22" if t.get("fmt") == "docx" else "2026-12-21"), "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": "Controller Today"}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
                  {"@type": "ListItem", "position": 2, "name": "Templates", "item": f"{SITE_URL}/templates.html"},
                  {"@type": "ListItem", "position": 3, "name": t["title"]}]}]
        page(f'{t["slug"]}.html', t["title"].replace(" (Excel)", "").replace(" (Word)", "") + (": free Word download" if t.get("fmt") == "docx" else ": free Excel download"), body, current="templates.html", ld=ld,
             desc=(t["answer"][:150].rsplit(" ", 1)[0] + ".") if len(t["answer"]) > 155 else t["answer"])


def key_dates_page():
    import tools_data as T, datetime as _dt
    CAT = {"sec": "SEC filing", "standards": "Standard takes effect", "comments": "Comment deadline", "tax": "Tax", "events": "Event"}
    rows = sorted(T.KEY_DATES, key=lambda x: (x["d"], x["cat"]))
    chips = "".join(f'<button type="button" class="chip" data-c="{k}">{v}</button>' for k, v in CAT.items())
    groups, cur = "", None
    for r in rows:
        d = _dt.date.fromisoformat(r["d"]); m = d.strftime("%B %Y")
        if m != cur:
            if cur: groups += "</tbody></table>"
            groups += f'<h2 class="kdm">{m}</h2><table class="kd"><thead><tr><th>Date</th><th>What</th><th>Applies to</th><th>Source</th></tr></thead><tbody>'
            cur = m
        more = f' <a href="{r["link"]}">Our coverage</a>' if r.get("link") else ""
        sh = ' <span class="meta">(moved to the next business day)</span>' if r.get("shifted") else ""
        groups += (f'<tr data-c="{r["cat"]}"><td><b>{d.strftime("%a, %b")} {d.day}</b><br><span class="tag">{CAT[r["cat"]]}</span></td>'
                   f'<td>{e(r["what"])}{sh}{more}</td><td>{e(r["who"])}</td><td><a href="{r["src"][1]}" rel="nofollow">{e(r["src"][0])}</a></td></tr>')
    groups += "</tbody></table>"
    now = "".join(f'<li>{e(t)} <a href="{u}">Read more</a></li>' for t, u in T.NOW_ITEMS)
    # calendar file
    ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Controller Today//Key dates//EN", "CALSCALE:GREGORIAN", "X-WR-CALNAME:Controller Today key dates"]
    for i, r in enumerate(rows):
        d = _dt.date.fromisoformat(r["d"])
        ics += ["BEGIN:VEVENT", f"UID:ct-keydate-{i}-{r['d']}@controllertoday", "DTSTAMP:20261222T000000Z",
                f"DTSTART;VALUE=DATE:{d.strftime('%Y%m%d')}", f"DTEND;VALUE=DATE:{(d + _dt.timedelta(1)).strftime('%Y%m%d')}",
                "SUMMARY:" + r["what"].replace(",", "\\,")[:180], "DESCRIPTION:" + ("Applies to: " + r["who"] + ". Source: " + r["src"][1]).replace(",", "\\,"), "END:VEVENT"]
    ics.append("END:VCALENDAR")
    with open(os.path.join(OUT, "assets", "controller-today-key-dates.ics"), "w") as f:
        f.write("\r\n".join(ics) + "\r\n")
    script = """<script>(function(){var cur='';document.querySelectorAll('.kdtools .chip').forEach(function(b){b.addEventListener('click',function(){cur=(cur===b.dataset.c)?'':b.dataset.c;
document.querySelectorAll('.kdtools .chip').forEach(function(c){c.setAttribute('aria-pressed',c.dataset.c===cur);});
document.querySelectorAll('table.kd tr[data-c]').forEach(function(t){t.hidden=!!cur&&t.dataset.c!==cur;});
document.querySelectorAll('table.kd').forEach(function(t){var v=t.querySelector('tr[data-c]:not([hidden])');t.hidden=!v;t.previousElementSibling.hidden=!v;});});});})();</script>"""
    intro = ("SEC filing deadlines, new accounting and auditing standards, open comment periods, federal tax dates and finance events from now into 2028, each linked to the regulator's or organizer's own page.")
    body = f"""{phead("Key dates for controllers", intro, "Key dates", "Tools")}
<div class="wrap main"><div class="cols"><section class="col">
<div class="box keyassume"><h3>Read this first</h3><ul>
<li>Filing and tax dates assume a December 31 year-end. Companies with another year-end should count from their own date.</li>
<li>When a deadline falls on a weekend or federal holiday, it moves to the next business day. We have already applied that rule and say so where it changed a date.</li>
<li>Standards dates show the first day of the year the standard applies to a calendar-year company.</li>
<li>Checked December 23, 2026. Rules and events can change, so confirm on the linked page before you rely on a date.</li></ul></div>
<h2>Applies now</h2><ul class="links">{now}</ul>
<div class="kdtools"><span class="meta">Show only:</span>{chips}<a class="btn ghost" href="assets/controller-today-key-dates.ics" download>Add all to your calendar (.ics)</a></div>
{groups}
</section><aside class="side">{signup(fid="kd1")}{adbox()}</aside></div></div>{script}"""
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Key dates for controllers", "url": f"{SITE_URL}/key-dates.html", "dateModified": "2026-12-22"}
    page("key-dates.html", "Key dates for controllers: SEC, tax and standards 2027", body, current="key-dates.html", ld=ld,
         desc="2027 key dates for controllers: 10-K and 10-Q deadlines by filer type, new standards, comment deadlines, IRS dates and finance events.")


def software_page():
    import tools_data as T
    nav = "".join(f'<a href="#{c["id"]}">{e(c["name"])}</a>' for c in T.SOFTWARE)
    secs = ""
    for c in T.SOFTWARE:
        rows = "".join(f'<tr><td><a href="{t["url"]}" rel="nofollow"><b>{e(t["n"])}</b></a></td><td>{e(t["does"])}</td><td>{e(t["erp"])}</td><td>{e(t["who"])}</td><td>{e(t["price"])}</td></tr>' for t in c["tools"])
        secs += (f'<section class="swcat" id="{c["id"]}"><h2>{e(c["name"])}</h2><p>{e(c["intro"])} <a href="{c["guide"]}">Our guide</a>.</p>'
                 f'<div class="tblwrap"><table class="sw"><thead><tr><th>Tool</th><th>What the vendor says it does</th><th>ERPs named on its site</th><th>Who it says it serves</th><th>Pricing</th></tr></thead><tbody>{rows}</tbody></table></div></section>')
    method = ("<h2>How we chose and checked these tools</h2><ul>"
              "<li>We picked tools that are widely named in close, reporting, lease and AP software for US mid-size companies. The list is not complete, and leaving a tool out says nothing about it.</li>"
              "<li>Every fact comes from the vendor's own website, checked December 23, 2026, and is described in our words. Where a site doesn't publish prices, we say so.</li>"
              "<li>We have not tested any of these tools, so there are no scores, ratings or rankings. Tools are listed alphabetically within each category.</li>"
              "<li>No vendor paid to be listed. If we ever sell placements on this page, they will be labeled as paid, as all our <a href=\"about.html#paid\">paid work</a> is.</li>"
              "<li>Vendors can send corrections through our <a href=\"contact.html\">contact page</a>.</li></ul>")
    body = f"""{phead("Software guide for controllers", "Close, reconciliation, reporting, lease and accounts payable software, by category, with what each vendor says its tool does and whether it publishes prices.", "Software guide", "Tools")}
<div class="wrap main"><nav class="monthnav" aria-label="Categories">{nav}</nav>
<p>For how to choose and trial close software, read our guide to <a href="financial-close-software.html">financial close software</a>. This page is the directory that goes with it.</p>
<div class="box compbox"><h3>Comparisons and shortlists</h3><ul class="links"><li><a href="best-month-end-close-software.html">Best month-end close software</a></li><li><a href="blackline-alternatives.html">BlackLine alternatives</a></li><li><a href="floqast-alternatives.html">FloQast alternatives</a></li><li><a href="blackline-vs-floqast.html">BlackLine vs FloQast</a></li><li><a href="account-reconciliation-software.html">Account reconciliation software</a></li><li><a href="ap-automation-software.html">AP automation software</a></li><li><a href="bill-vs-tipalti.html">BILL vs Tipalti</a></li></ul></div>
{secs}<div class="body">{method}</div></div>"""
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Software guide for controllers", "url": f"{SITE_URL}/software-guide.html",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t["n"], "url": t["url"]} for i, t in enumerate([t for c in T.SOFTWARE for t in c["tools"]])]}
    page("software-guide.html", "Accounting software guide for controllers | Controller Today", body, current="software-guide.html", ld=ld,
         desc="Close, reconciliation, SEC reporting, lease and AP software for controllers, by category, with facts from each vendor's site and pricing where public.")


def build():
    wiki_page()
    templates_pages()
    key_dates_page()
    software_page()
    news_page()
    archive_page()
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

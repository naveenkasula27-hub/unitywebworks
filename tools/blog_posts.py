# -*- coding: utf-8 -*-
"""Content for the UnityWebWorks blog.

Edit here, then run `python tools/build_blog.py` from the repo root.

Each post is a dict:
  slug          file name without .html (keep existing slugs so links survive)
  title         H1 and card title
  seo_title     <title> tag
  description   meta description and card summary (~150 chars)
  lede          one-sentence intro under the H1
  category      key from CATEGORIES
  date          YYYY-MM-DD first published
  updated       YYYY-MM-DD last meaningful edit (optional)
  read          reading time in minutes
  image         path to the cover image
  image_alt     alt text (empty string on decorative covers)
  body          HTML. Use plain <h2> — ids and the table of contents are
                generated. Put {{CTA}} where the mid-article CTA should go.
  cta           {title, text, buttons: [(label, href, btn-class)]}
  faqs          [(question, answer html)] -> rendered + FAQPage schema
  related       list of slugs
"""

SITE = "https://www.unitywebworks.com"

CATEGORIES = {
    "automation": "WhatsApp & automation",
    "ads": "Google & Meta Ads",
    "websites": "Websites & SEO",
    "industry": "Industry guides",
}

AUTHOR = {
    "name": "Naveen Kasula",
    "role": "Founder, UnityWebWorks · MERN developer, Hyderabad",
    "url": f"{SITE}/#about",
    "bio": (
        "I build websites, apps, ad systems and WhatsApp automation for businesses "
        "in Medak, Hyderabad and across India — on my own, end to end. Everything "
        "written here comes from work I have actually shipped, not from a content plan."
    ),
    "links": [
        ("Book a 30-min call", "https://calendly.com/naveenkasula27/30min"),
        ("WhatsApp", "https://wa.me/917729069137"),
        ("LinkedIn", "https://www.linkedin.com/in/kasula-naveen-kumar-65073226b/"),
        ("GitHub", "https://github.com/naveenkasula27-hub"),
    ],
    "same_as": [
        "https://www.linkedin.com/in/kasula-naveen-kumar-65073226b/",
        "https://github.com/naveenkasula27-hub",
        "https://www.instagram.com/unitywebworks/",
    ],
}

CTA_AUTOMATION = {
    "title": "Want this running on your own WhatsApp number?",
    "text": (
        "I set up the official WhatsApp Cloud API on your number, build the flows, "
        "and hand over the dashboard. You pay Meta directly for messages — I add no markup."
    ),
    "buttons": [
        ("See how WhatsApp automation works →", "service-ai-automation.html", "btn-primary"),
        ("Connect your number", "connect-whatsapp.html", "btn-secondary"),
    ],
}

CTA_ADS = {
    "title": "Want your ads set up this way?",
    "text": (
        "I build the campaign, the landing page and the conversion tracking together, "
        "so you can see which keyword produced which phone call."
    ),
    "buttons": [
        ("See the ads service →", "service-marketing-seo.html", "btn-primary"),
        ("Book a 30-min call", "https://calendly.com/naveenkasula27/30min", "btn-secondary"),
    ],
}


def _product_cta(name, text, href):
    return {
        "title": f"See {name} running",
        "text": text,
        "buttons": [
            (f"Explore {name} →", href, "btn-primary"),
            ("WhatsApp me", "https://wa.me/917729069137", "btn-secondary"),
        ],
    }


POSTS = [
    # ------------------------------------------------------------------
    {
        "slug": "whatsapp-business-api-pricing-india",
        "title": "What WhatsApp automation actually costs in India",
        "seo_title": "WhatsApp Business API Pricing in India (2026) | UnityWebWorks",
        "description": (
            "Meta charges per message, not per month. Here is how the categories work, "
            "what is free, where resellers add markup, and a worked monthly cost example."
        ),
        "lede": (
            "Every quote you get for WhatsApp automation hides the same three numbers. "
            "Here they are, so you can check whether you are being overcharged."
        ),
        "category": "automation",
        "date": "2026-12-27",
        "read": 7,
        "image": "media/blog/whatsapp-pricing-cover.svg",
        "image_alt": "",
        "body": """
<p>Almost every business I talk to about WhatsApp automation asks the price question in the same shape: <em>"so what's the monthly fee?"</em> It is the wrong question, and the reason people end up overpaying.</p>

<p>There is no monthly fee from Meta. WhatsApp's Business Platform charges <strong>per message</strong>. What you pay each month depends on how many messages you send and which category they fall into. Everything else on your invoice — the platform fee, the "setup charge", the per-message markup — comes from whoever sits between you and Meta.</p>

<h2>The three things you are actually paying for</h2>

<p>Split any WhatsApp automation quote into three lines and it gets much easier to judge:</p>

<ol>
  <li><strong>Messages.</strong> Paid to Meta, per message, at a published rate.</li>
  <li><strong>The platform.</strong> A monthly fee for the dashboard, templates and flows — unless you own the setup, in which case there isn't one.</li>
  <li><strong>The build.</strong> One-time work: connecting your number, writing the flows, wiring it to your website, your sheets or your CRM.</li>
</ol>

<p>Resellers (BSPs) bundle all three into one number. That is convenient, and it is also where the margin hides.</p>

<h2>How Meta's per-message pricing works</h2>

<p>Since mid-2025 Meta bills per message rather than per 24-hour conversation. Each template message falls into one of three categories, and the category decides the rate:</p>

<div class="post-table-wrap">
<table>
  <thead>
    <tr><th>Category</th><th>What it is</th><th>India rate*</th></tr>
  </thead>
  <tbody>
    <tr><td>Marketing</td><td>Offers, promotions, re-engagement, anything you are selling with</td><td>≈ ₹0.86 per message</td></tr>
    <tr><td>Utility</td><td>Order confirmations, booking confirmations, fee reminders, delivery updates</td><td>≈ ₹0.115 per message</td></tr>
    <tr><td>Authentication</td><td>OTPs and login codes</td><td>≈ ₹0.115 per message</td></tr>
    <tr><td>Service</td><td>Your replies inside a conversation the customer started</td><td>First 1,000 a month free, then utility rate</td></tr>
  </tbody>
</table>
</div>

<p class="post-note">*Meta's published India rates as of late 2026, before 18% GST. Meta revises these — check the current <a href="https://developers.facebook.com/docs/whatsapp/pricing" target="_blank" rel="noopener">WhatsApp pricing page</a> before you budget for a year.</p>

<p>The gap between marketing and utility is roughly seven to one. That single fact should shape your whole setup.</p>

<h2>The mistake that costs the most</h2>

<p>Sending as marketing what could have been sent as utility.</p>

<p>A fee reminder, an appointment confirmation, a "your report is ready" alert, an order update — these are utility messages. They cost about 13 paise. But if the template is written like an advertisement, Meta reclassifies it as marketing and the same message costs about 86 paise.</p>

<p>For a school sending 2,000 fee reminders a month, that is the difference between roughly ₹230 and roughly ₹1,720. Same message, same parents, seven times the bill — because of how the template was worded when it was submitted for approval.</p>

{{CTA}}

<h2>A worked example: a diagnostic lab</h2>

<p>Say a lab books 600 tests a month online and sends four messages per booking — booking confirmed, collection reminder, report ready, feedback request. The first three are utility. The feedback request, if it asks for a Google review, is marketing.</p>

<div class="post-table-wrap">
<table>
  <thead>
    <tr><th>Message</th><th>Category</th><th>Count</th><th>Cost</th></tr>
  </thead>
  <tbody>
    <tr><td>Booking confirmed</td><td>Utility</td><td>600</td><td>≈ ₹69</td></tr>
    <tr><td>Collection reminder</td><td>Utility</td><td>600</td><td>≈ ₹69</td></tr>
    <tr><td>Report ready</td><td>Utility</td><td>600</td><td>≈ ₹69</td></tr>
    <tr><td>Review request</td><td>Marketing</td><td>600</td><td>≈ ₹518</td></tr>
    <tr><td>Patient replies handled</td><td>Service</td><td>~400</td><td>Free</td></tr>
    <tr><td colspan="3"><strong>Monthly message spend</strong></td><td><strong>≈ ₹725 + GST</strong></td></tr>
  </tbody>
</table>
</div>

<p>Under ₹1,000 a month in messages, for a lab running its entire booking flow on WhatsApp. Now compare that against the ₹2,000–₹5,000 monthly platform fee most resellers quote on top, plus their per-message markup.</p>

<h2>Where resellers add markup</h2>

<p>Most WhatsApp providers in India resell Meta's rates with a margin. Published reseller rates sit around ₹1.09 for marketing and ₹0.145 for utility against Meta's ≈₹0.86 and ≈₹0.115 — roughly 25% on each message, on top of the monthly platform fee.</p>

<p>That is a legitimate business model. They are carrying support, infrastructure and billing. But you should know you are paying it, and it is worth doing the arithmetic at your volume: at 20,000 messages a month, a 25% markup is real money for a difference you cannot see.</p>

<p>The alternative is to own the setup — your Meta Business account, your WhatsApp Business Account, your number, your billing relationship with Meta. Then the markup is zero and the only ongoing cost is the messages themselves. That is how I set it up for clients, and it is the main reason this is cheaper than it looks.</p>

<h2>What you still have to pay for</h2>

<p>Being straight about this: owning the setup does not make it free.</p>

<ul>
  <li><strong>The build.</strong> Connecting the number, getting templates approved, writing the flows, connecting your site and your sheets or CRM. One-time.</li>
  <li><strong>Hosting for the automation.</strong> An n8n instance or similar. Small, but not nothing.</li>
  <li><strong>Changes.</strong> New templates need Meta approval, which takes a day or two. If your flows change every month, someone has to do that.</li>
</ul>

<p>Where it pays off is the second year, when you are not paying a platform fee for software you have already finished using.</p>

<h2>How to sanity-check any quote</h2>

<p>Three questions:</p>

<ol>
  <li><strong>"Whose Meta account is this on?"</strong> If the answer is not yours, you do not own the number or the message history, and you cannot leave without losing both.</li>
  <li><strong>"What is your per-message rate against Meta's list rate?"</strong> A provider who will not tell you is telling you.</li>
  <li><strong>"Which of my messages are utility and which are marketing?"</strong> If they cannot answer, they have not read your use case.</li>
</ol>

<p>You do not need to become an expert in this. You need enough of it to know what you are signing.</p>
""",
        "cta": CTA_AUTOMATION,
        "faqs": [
            (
                "Is there a monthly fee for the WhatsApp Business API?",
                "Not from Meta. Meta charges per message. Any monthly fee on your invoice comes from the provider sitting between you and Meta — which you can avoid by owning the setup yourself.",
            ),
            (
                "Are replies to customers free on WhatsApp?",
                "Service messages — your replies inside a conversation the customer started — are free for the first 1,000 per business number each month, then billed at the utility rate.",
            ),
            (
                "Can I use my existing WhatsApp number?",
                "Yes, but a number can only live in one place at a time. Moving a number onto the Cloud API means it leaves the WhatsApp Business app on the phone. Many businesses keep the old number on the app and put automation on a second one.",
            ),
            (
                "How long does it take to get set up?",
                "Usually a few days. The slow part is Meta's template approval and business verification, not the build. Template approval typically takes a day or two per template.",
            ),
        ],
        "related": ["n8n-vs-zapier-small-business", "blog-whatsapp-bookings", "blog-labbook"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "n8n-vs-zapier-small-business",
        "title": "n8n or Zapier: which one a small business should actually pick",
        "seo_title": "n8n vs Zapier for Small Business (2026) | UnityWebWorks",
        "description": (
            "Zapier is faster to start and gets expensive with volume. n8n is cheaper to run "
            "and needs someone to look after it. How to tell which side you are on."
        ),
        "lede": (
            "Both will send the email. The real difference shows up at the 10,000th run, "
            "and in who fixes it when it breaks at 11pm."
        ),
        "category": "automation",
        "date": "2026-12-27",
        "read": 6,
        "image": "media/blog/n8n-vs-zapier-cover.svg",
        "image_alt": "",
        "body": """
<p>I build automation on both. The choice is not really about features any more — both will connect your form to your sheet to your WhatsApp to your CRM. It comes down to two things: <strong>how much you run</strong>, and <strong>who maintains it</strong>.</p>

<h2>The short version</h2>

<div class="post-table-wrap">
<table>
  <thead>
    <tr><th></th><th>Zapier</th><th>n8n</th></tr>
  </thead>
  <tbody>
    <tr><td>Pricing model</td><td>Per task (each step counts)</td><td>Per execution, or free if self-hosted</td></tr>
    <tr><td>Cost at low volume</td><td>Fine</td><td>Fine</td></tr>
    <tr><td>Cost at high volume</td><td>Climbs steeply</td><td>Roughly flat</td></tr>
    <tr><td>Setup effort</td><td>Minutes</td><td>A server, or their cloud</td></tr>
    <tr><td>App integrations</td><td>Far more, ready to go</td><td>Fewer, but any HTTP API works</td></tr>
    <tr><td>Custom logic</td><td>Limited without paying up</td><td>Write JavaScript anywhere in the flow</td></tr>
    <tr><td>Where your data sits</td><td>Zapier's servers</td><td>Yours, if self-hosted</td></tr>
    <tr><td>Who fixes it</td><td>Zapier support</td><td>You, or whoever built it</td></tr>
  </tbody>
</table>
</div>

<h2>Pick Zapier if…</h2>

<ul>
  <li>You are automating a handful of things and the volume is low — a few hundred runs a month.</li>
  <li>You need an app that only Zapier supports properly, and you need it this week.</li>
  <li>Nobody on your side will ever log into a server, and you want someone to call when it breaks.</li>
  <li>The automation is useful but not load-bearing. If it stops for a day, nothing catches fire.</li>
</ul>

<p>Zapier's real product is not the integrations. It is not having to think about infrastructure. For a lot of businesses that is worth the price, and I will happily set it up that way.</p>

<h2>Pick n8n if…</h2>

<ul>
  <li>Volume is high or growing. Thousands of runs a month is where per-task billing starts to hurt.</li>
  <li>Your flows have real branching — conditions, loops, retries, a step that calls an API nobody has heard of.</li>
  <li>The data is sensitive enough that you would rather it stayed on your own server.</li>
  <li>The automation <em>is</em> the product. Bookings, orders, fee reminders — things that must run.</li>
</ul>

<p>Everything I build for clients that touches WhatsApp runs on n8n, for exactly those reasons: the volume is high, the flows branch a lot, and if a booking confirmation does not go out, a customer notices.</p>

{{CTA}}

<h2>The cost crossover, roughly</h2>

<p>Zapier counts <strong>tasks</strong>, not workflows. A five-step zap that runs 1,000 times is 5,000 tasks, not 1,000. That multiplier is what catches people out.</p>

<p>Take one booking flow: receive the form, look up the customer, write to the sheet, send the WhatsApp, notify the owner. Five steps. At 1,000 bookings a month that is 5,000 tasks — a mid-tier Zapier plan. At 5,000 bookings it is 25,000 tasks, and you are into the expensive plans.</p>

<p>A self-hosted n8n handling the same load runs on a small VPS for a few hundred rupees a month, plus whatever it costs to have someone maintain it. The crossover usually lands somewhere between 2,000 and 5,000 monthly runs, depending on how many steps your flows have.</p>

<h2>The honest downside of n8n</h2>

<p>Self-hosting means somebody owns it. The server needs updates. A failed workflow needs someone to notice. When n8n ships a breaking change, someone reads the release notes.</p>

<p>If that person is a contractor, you need to agree up front what happens when they are unavailable. Cheaper to run is not the same as free, and an automation nobody is watching is worse than no automation at all — because you stop checking the thing it replaced.</p>

<p>This is the question I ask clients before recommending either: <em>if this breaks on a Sunday, who finds out, and how?</em> The answer decides the tool more often than the feature list does.</p>

<h2>What I usually end up doing</h2>

<p>For most of the businesses I work with: n8n for the flows that matter — bookings, orders, confirmations, reminders — because volume is high and the logic is specific. Zapier stays useful for the odd one-off connection to an app n8n does not cover, where the volume is ten runs a month and nobody wants to write an HTTP node for it.</p>

<p>It is not a religious choice. Use the expensive convenient thing where convenience is worth more than the money, and the cheap thing you control where it isn't.</p>
""",
        "cta": CTA_AUTOMATION,
        "faqs": [
            (
                "Is n8n really free?",
                "The self-hosted community edition is free to use, but you pay for the server it runs on and for someone to maintain it. n8n Cloud is a paid hosted version with no server to manage.",
            ),
            (
                "Can I move my Zapier automations to n8n later?",
                "There is no one-click import — the flows have to be rebuilt. It is usually a day or two of work per serious workflow, which is worth doing once the Zapier bill passes what the rebuild costs.",
            ),
            (
                "Which one works with the WhatsApp Business API?",
                "Both can call the WhatsApp Cloud API. n8n is the easier fit for a full booking or reminder flow because of the branching and retry logic involved.",
            ),
        ],
        "related": ["whatsapp-business-api-pricing-india", "blog-whatsapp-bookings", "blog-dumvaya-kitchen"],
    },
    # ------------------------------------------------------------------
    {
        "slug": "google-ads-budget-local-business-india",
        "title": "How much a local service business should spend on Google Ads",
        "seo_title": "Google Ads Budget for a Local Business in India | UnityWebWorks",
        "description": (
            "Work the budget backwards from what one customer is worth, not forwards from "
            "what you can spare. A method, with real numbers from a Hyderabad campaign."
        ),
        "lede": (
            "Most local businesses pick an ad budget by guessing. There is a better way, "
            "and it takes about ten minutes with a calculator."
        ),
        "category": "ads",
        "date": "2026-12-26",
        "read": 6,
        "image": "media/blog/google-ads-budget-cover.svg",
        "image_alt": "",
        "body": """
<p>"How much should I spend on Google Ads?" is usually answered with a number someone can afford to lose. That is why so many local campaigns run at ₹5,000 a month, produce nothing, and get switched off with the conclusion that Google Ads does not work.</p>

<p>It works. ₹5,000 a month just was not enough to find out either way.</p>

<h2>Work backwards from one customer</h2>

<p>Four numbers, in this order:</p>

<ol>
  <li><strong>What is one customer worth to you?</strong> Not the first invoice — the whole relationship. A pest control customer on an annual contract is worth more than one spray.</li>
  <li><strong>How many enquiries turn into customers?</strong> For local services with phone enquiries, somewhere between 1 in 4 and 1 in 10 is normal. Ask your own team; they know.</li>
  <li><strong>What does one click cost in your category?</strong> Competitive local service keywords in Hyderabad typically run ₹15–₹60. High-intent commercial terms go higher.</li>
  <li><strong>How many clicks produce one enquiry?</strong> With a landing page that matches the search, 1 in 10 to 1 in 20. With a generic homepage, much worse — and this is the number most businesses never fix.</li>
</ol>

<p>Multiply it out and you get your cost per customer. Compare that to what a customer is worth. If the first number is smaller, spend more. If it is bigger, fix the page before you raise the budget.</p>

<h2>A worked example</h2>

<p>A pest control business in Hyderabad:</p>

<div class="post-table-wrap">
<table>
  <tbody>
    <tr><td>Average customer value</td><td>₹4,000</td></tr>
    <tr><td>Enquiry → customer</td><td>1 in 4</td></tr>
    <tr><td>Cost per click</td><td>₹30</td></tr>
    <tr><td>Clicks → enquiry</td><td>1 in 12</td></tr>
    <tr><td><strong>Cost per enquiry</strong></td><td><strong>₹360</strong></td></tr>
    <tr><td><strong>Cost per customer</strong></td><td><strong>₹1,440</strong></td></tr>
  </tbody>
</table>
</div>

<p>₹1,440 to win ₹4,000 of work. That is a campaign worth running, and worth scaling.</p>

<p>Now the budget question answers itself. To get 20 customers a month you need 80 enquiries, 960 clicks, about ₹29,000 of spend. Not ₹5,000.</p>

<h2>The minimum that tells you anything</h2>

<p>Below roughly ₹20,000–₹25,000 a month, a local campaign does not gather enough data to learn from. You get a handful of clicks spread across keywords, no pattern, and no basis for deciding what to cut.</p>

<p>If that is more than you want to risk, do not run a smaller campaign — run a <em>narrower</em> one. One city, one service, one landing page, the full budget behind it. A focused ₹20,000 beats a scattered ₹20,000 every time, and it beats a scattered ₹50,000 too.</p>

{{CTA}}

<h2>Where the money actually leaks</h2>

<p>Three things, in order of how much they cost:</p>

<p><strong>1. Sending every ad to the homepage.</strong> Somebody searches "termite control hyderabad", lands on a homepage listing fourteen services, and leaves. Each pest problem needs its own page, and the ad for that search needs to point at it. This is the single biggest change you can make, and it is free apart from the build.</p>

<p><strong>2. No conversion tracking.</strong> If you cannot see which keyword produced the phone call, you are optimising on clicks — and clicks are what Google is happy to sell you. Phone call tracking, form tracking, WhatsApp click tracking. Without it you are guessing with a budget.</p>

<p><strong>3. Broad match with no negative keywords.</strong> Broad match will cheerfully spend your budget on "pest control jobs", "pest control course", "how to kill cockroaches at home". Someone has to read the search terms report every week and add negatives for a month or two until it settles.</p>

<h2>What to expect in the first 90 days</h2>

<ul>
  <li><strong>Weeks 1–2:</strong> expensive and noisy. Google is learning, you are adding negatives. Do not judge anything yet.</li>
  <li><strong>Weeks 3–6:</strong> cost per enquiry starts dropping as the waste gets cut. You should see which keywords actually convert.</li>
  <li><strong>Weeks 7–12:</strong> budget concentrates on what works. This is where you find out the real cost per customer.</li>
</ul>

<p>Judging a campaign at week two is the second most common reason local businesses conclude Google Ads does not work. The first is the homepage thing.</p>

<h2>Ads and SEO are not an either/or</h2>

<p>The service pages you build for ads are the same pages that rank. Running ads to a page tells you, within weeks, whether the page converts — which is information SEO takes months to give you. Then you keep the winner and let it earn traffic for free in the background.</p>

<p>Spending on ads while building out service pages is the same work twice over, and it is why I quote them together rather than as separate projects.</p>
""",
        "cta": CTA_ADS,
        "faqs": [
            (
                "What is the minimum Google Ads budget for a local business in India?",
                "Around ₹20,000–₹25,000 a month for a single city and service, which is roughly the point where a campaign produces enough data to optimise. Below that, narrow the targeting rather than cutting the budget.",
            ),
            (
                "How long before Google Ads produces enquiries?",
                "Enquiries can arrive in the first week, but a stable cost per enquiry usually takes six to twelve weeks, once negative keywords are in place and the budget has concentrated on what converts.",
            ),
            (
                "Do I need a separate landing page for each service?",
                "For paid search, yes. Pointing every ad at the homepage is the most expensive mistake in a local campaign — the ad, the search and the page all have to match.",
            ),
            (
                "Should I do SEO or Google Ads first?",
                "Build the service pages once and use ads to test which ones convert. Those same pages become your SEO asset, so the work is not duplicated.",
            ),
        ],
        "related": ["whatsapp-business-api-pricing-india", "blog-labbook", "blog-indias-4-wheel"],
    },
    # ------------------------------------------------------------------
    # Migrated product guides — same slugs as before so links keep working.
    # ------------------------------------------------------------------
    {
        "slug": "blog-whatsapp-bookings",
        "title": "A practical guide to running appointments through WhatsApp",
        "seo_title": "Running Appointments Through WhatsApp: A Practical Guide | UnityWebWorks",
        "description": "Set up a shareable booking flow your customers can use and your team can manage, without losing track of phone bookings.",
        "lede": "Set up a booking flow customers can use on their own, and that your team can still manage when the phone rings.",
        "category": "industry",
        "date": "2026-12-15",
        "read": 3,
        "image": "general-booking-preview.jpg",
        "image_alt": "WhatsApp Bookings customer booking page and owner dashboard",
        "body": """
<h2>Define what customers can book</h2>
<p>List the services that have a predictable length, such as a consultation or follow-up. Decide whether you need a buffer between appointments and when staff should block time. Keep exceptions on a separate contact path so a customer can still ask about a complex booking.</p>

<h2>Give customers one link to use</h2>
<p>Add the link to your website, Google Business profile, and social bio where appropriate. Teach the team to use it in replies. When bookings come in by phone, decide who adds them to the same schedule so online slots stay accurate.</p>

{{CTA}}

<h2>Test the booking and cancellation experience</h2>
<p>Make a sample appointment as a customer. Check that the business sees it, the confirmation names the correct time, and the owner knows how to respond to a cancellation. Decide whether a reminder should go out and who will handle a message that fails.</p>

<h2>Start with one clear measure</h2>
<p>Track how many appointments come through the link and how many still require a phone call. Compare similar weeks. If people abandon the flow, check whether the available slots, service names, or required fields are causing confusion.</p>
""",
        "cta": _product_cta(
            "WhatsApp Bookings",
            "Customers pick a time from a link. Your team gets a shared schedule and the customer gets a WhatsApp confirmation they can refer back to.",
            "product-whatsapp-bookings.html",
        ),
        "faqs": [],
        "related": ["whatsapp-business-api-pricing-india", "blog-labbook", "blog-dumvaya-kitchen"],
    },
    {
        "slug": "blog-labbook",
        "title": "How to introduce online test booking at a diagnostic lab",
        "seo_title": "Introducing Online Test Booking at a Diagnostic Lab | UnityWebWorks",
        "description": "Start small, set realistic slot capacity, and make the reception handoff easy to follow when patients start booking online.",
        "lede": "Start small, set realistic slot capacity, and make the reception handoff easy to follow.",
        "category": "industry",
        "date": "2026-12-15",
        "read": 3,
        "image": "media/image-043be39d47dd.webp",
        "image_alt": "LabBook patient booking screen, lab dashboard and WhatsApp confirmation",
        "body": """
<h2>Choose a manageable launch scope</h2>
<p>Start with one location, a small test list, and the hours your collection team can reliably cover. Use plain test names and tell patients how to contact your lab if they cannot find a service. Any preparation instructions should come from your clinical team.</p>

<h2>Decide how capacity will work</h2>
<p>Identify who sets availability and who updates it on holidays or short-staffed days. If your lab accepts walk-ins or phone bookings, reserve capacity for them or record them in the same workflow. Make the rules clear to reception before sharing the booking link.</p>

{{CTA}}

<h2>Walk through the handoff</h2>
<p>Create a sample booking using fictional details. Check that the reference, test name and time match on the booking page, the confirmation and the staff dashboard. Decide who answers changes or cancellations and keep the instructions where staff can find them.</p>

<h2>Measure the questions reception gets</h2>
<p>Track which booking questions still need a phone call and where staff manually adjust slots. Those notes help you decide whether to rename a test, change availability, or expand to another location.</p>
""",
        "cta": _product_cta(
            "LabBook",
            "Patients pick a test and a time online. Staff see appointments in the lab dashboard and control how many bookings each slot can take.",
            "product-labbook.html",
        ),
        "faqs": [],
        "related": ["whatsapp-business-api-pricing-india", "blog-hospital-management", "blog-whatsapp-bookings"],
    },
    {
        "slug": "blog-dumvaya-kitchen",
        "title": "How to organise online orders and table requests during service",
        "seo_title": "Organising Online Orders and Table Requests | UnityWebWorks",
        "description": "Design a clear handoff from the customer's request to the staff member who owns it, so nothing gets lost during a busy service.",
        "lede": "Design a clear handoff from the customer's request to the staff member who owns it.",
        "category": "industry",
        "date": "2026-12-15",
        "read": 3,
        "image": "dumvaya-kitchen-preview.png",
        "image_alt": "Dumvaya Kitchen restaurant website and ordering preview",
        "body": """
<h2>Separate orders, reservations and event enquiries</h2>
<p>Each request type has different information and a different owner. A takeaway order needs the items and pickup details. A table request needs a date, time and party size. An event enquiry usually needs a conversation before staff can commit.</p>

<h2>Decide who owns each status</h2>
<p>For takeaway, keep the first version simple: new, preparing, ready and collected. Agree who moves the order at each stage. For table bookings, decide when a request becomes a confirmed reservation and make that difference clear to the customer.</p>

{{CTA}}

<h2>Test a busy-service scenario</h2>
<p>Run through a sample order, a sold-out item, and a table request arriving close together. Check that notifications reach the right person and that the dashboard still makes it obvious what needs attention.</p>

<h2>Review issues after the first few shifts</h2>
<p>Record which orders needed extra calls, which requests were missed, and which menu options drew questions. Those observations help you improve the menu, form labels, or handoff without rebuilding the whole site.</p>
""",
        "cta": _product_cta(
            "Dumvaya Kitchen",
            "Guests explore the menu, order online or request a table. The kitchen and front desk share one view of what is coming in.",
            "product-dumvaya-kitchen.html",
        ),
        "faqs": [],
        "related": ["whatsapp-business-api-pricing-india", "blog-whatsapp-bookings", "n8n-vs-zapier-small-business"],
    },
    {
        "slug": "blog-hospital-management",
        "title": "Designing a front-desk pilot for hospital appointments",
        "seo_title": "A Front-Desk Pilot for Hospital Appointments | UnityWebWorks",
        "description": "Start with the administrative workflow from appointment request to check-in, with one department and a small, agreed vocabulary.",
        "lede": "Start with the administrative workflow, from appointment request to check-in.",
        "category": "industry",
        "date": "2026-12-15",
        "read": 3,
        "image": "np-hospital-preview.jpg",
        "image_alt": "Hospital Management patient booking page and operations dashboard",
        "body": """
<h2>Start with one department</h2>
<p>Choose a single appointment stream, such as a selected OPD clinic, and name the staff member who owns the schedule. Describe what an online request means and how reception confirms or changes it.</p>

<h2>Agree on the status vocabulary</h2>
<p>Use a small list that staff can apply consistently. For example, scheduled means an appointment is on the list, checked in means reception has recorded arrival, and completed means staff have closed the visit workflow.</p>

{{CTA}}

<h2>Test with fictional records</h2>
<p>Walk through a sample regular appointment, a reschedule, and a walk-in. Verify which team can see or update each record, and keep real patient details out of public demos and training examples.</p>

<h2>Review with the people at the desk</h2>
<p>Ask reception which step still requires an extra call or a duplicate entry. Use their feedback to prioritise the next improvement. Define any access and information-handling requirements with the organisation before expanding to another department.</p>
""",
        "cta": _product_cta(
            "Hospital Management",
            "Patients request an OPD or lab appointment from their phone. Staff find the visit reference and see what is next in the operations workspace.",
            "product-hospital-management.html",
        ),
        "faqs": [],
        "related": ["blog-labbook", "whatsapp-business-api-pricing-india", "blog-whatsapp-bookings"],
    },
    {
        "slug": "blog-indias-4-wheel",
        "title": "A cleaner way to follow up on used-car valuation enquiries",
        "seo_title": "Following Up on Used-Car Valuation Enquiries | UnityWebWorks",
        "description": "Connect each seller request to the vehicle, the person responsible, and the next action, so enquiries stop going cold between shifts.",
        "lede": "Connect each seller request to the vehicle, the person responsible, and the next action.",
        "category": "industry",
        "date": "2026-12-15",
        "read": 3,
        "image": "indias-4wheel-preview.jpg",
        "image_alt": "India's 4 Wheel marketplace, valuation tool and owner dashboard",
        "body": """
<h2>Collect details the team can act on</h2>
<p>Capture the vehicle's make, model, year, variant, mileage, and the seller's preferred contact method. Ask for extra details when they change how staff review the car. Keep the first enquiry short enough to complete on a phone.</p>

<h2>Set expectations around the estimate</h2>
<p>Explain what information the estimate uses and how the dealership will review the vehicle. Tell the seller when to expect a response and when a physical inspection is needed before the team confirms any offer.</p>

{{CTA}}

<h2>Agree on who follows up</h2>
<p>Label a new request, assign it to someone, and record a next step. Use separate statuses for enquiries being reviewed and sellers already contacted so the next shift can pick up the conversation.</p>

<h2>Track the handoff, not just enquiry volume</h2>
<p>Review how many enquiries have an assigned owner and how many are waiting for a reply. If staff are repeatedly asking for the same vehicle information, improve that part of the form before adding more fields elsewhere.</p>
""",
        "cta": _product_cta(
            "India's 4 Wheel",
            "Buyers browse available cars and sellers submit details for a valuation. Your team reviews vehicle enquiries alongside its listings.",
            "product-indias-4-wheel.html",
        ),
        "faqs": [],
        "related": ["google-ads-budget-local-business-india", "whatsapp-business-api-pricing-india", "blog-dumvaya-kitchen"],
    },
]

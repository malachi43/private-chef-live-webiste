"""Generated blocks used inside page files. Each <!--NAME--> marker is replaced by build.py."""
import re

# ---------- Home ----------

MARQUEE = ['Party jollof', 'Ofada stew', 'Ẹ̀fọ́ riro', 'Suya', 'Egusi', 'Pepper soup', 'Grills', 'Continental', 'Small chops', 'Celebration cakes', 'Puff puff', 'Plant-based']


def marquee():
    run = ''.join(f'<tspan>{w}</tspan><tspan class="mq__sep" dx="18" dy="-2">✦</tspan><tspan dx="18" dy="2"></tspan>' for w in MARQUEE)
    return f'''<div class="mq" aria-label="Dishes and cuisines: {', '.join(MARQUEE)}" role="img">
  <svg class="mq__svg" viewBox="0 0 1440 240" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <path id="mq-path" d="M-200 190 Q 720 30 1640 190" fill="none"/>
    <path class="mq__line" d="M-200 214 Q 720 54 1640 214" fill="none"/>
    <text class="mq__text"><textPath href="#mq-path" startOffset="0">{run}{run}{run}</textPath></text>
  </svg>
</div>'''


DISHES = [
    ('cut-jollof', 'Party jollof', 'Smoky, firewood-style', 'Nigerian', '₦6,500'),
    ('cut-efo', 'Ẹ̀fọ́ riro & pounded yam', 'Rich, peppery greens', 'Yoruba', '₦7,000'),
    ('cut-fish', 'Grilled fish & plantain', 'Croaker, charred dodo', 'Grills', '₦9,500'),
    ('table-event', 'Party trays for 50', 'Small chops to dessert', 'Events', '₦380,000'),
]


def dishes():
    rows = ''
    for i, (img, name, note, tag, price) in enumerate(DISHES):
        src = f'img/{img}.webp' if img.startswith('cut-') else f'img/{img}-800.webp'
        rows += f'''<li class="dish" data-img="{src}" data-cut="{1 if img.startswith('cut-') else 0}" data-reveal>
  <span class="dish__n num">0{i + 1}</span>
  <span class="dish__thumb" aria-hidden="true"><img src="{src}" alt="" loading="lazy"></span>
  <span class="dish__name">{name}</span>
  <span class="dish__note">{note}</span>
  <span class="dish__tag">{tag}</span>
  <span class="dish__price">from <b class="num">{price}</b></span>
</li>'''
    return f'<ul class="dishes" data-dishes>{rows}</ul><div class="dish-float" aria-hidden="true"><img alt=""></div>'


TRUST = [
    ('seal-check', 'Every chef is verified', 'Government ID, food safety and business documents, reviewed by our team before a profile goes live. Verified chefs carry the green seal.',
     '<span class="chip-ui chip-ui--ok">{{f:seal-check|pc-i--sm}}Verified chef</span>'),
    ('lock-key', 'Your payment is held', 'You pay when you book, and we hold the money. The chef is paid only after your meal is done. If a chef declines, you get a full refund automatically.',
     '<span class="chip-ui">{{i:lock-key|pc-i--sm}}₦96,000 held safely</span>'),
    ('receipt', 'Every naira, upfront', 'Food, travel and service fees are all shown before you pay. No surprises at the door, no haggling on the day.',
     '<span class="chip-ui"><b>Total</b> ₦104,500 · all fees in</span>'),
    ('map-pin', 'Your address stays private', 'Chefs see your area while they decide. Your exact address is shared only once the booking is confirmed.',
     '<span class="chip-ui">{{i:map-pin|pc-i--sm}}Lekki Phase 1 · exact address hidden</span>'),
]


def trust():
    out = ''
    for i, (ic, h, p, ui) in enumerate(TRUST):
        out += f'''<li class="tcard" style="--i:{i}">
  <div class="tcard__top"><span class="tcard__ic">{{{{i:{ic}}}}}</span><span class="tcard__n num">0{i + 1} / 04</span></div>
  <h3 class="h3">{h}</h3><p>{p}</p><div class="tcard__ui">{ui}</div>
</li>'''
    return f'<ol class="tcards" data-stack>{out}</ol>'


CHEFS = [
    ('chef-amaka', 'Amaka Obi', 'Nigerian · Party jollof', '4.9', '128', '₦25,000'),
    ('chef-tunde', 'Tunde Bakare', 'Continental · Tasting menus', '4.8', '96', '₦40,000'),
    ('chef-zainab', 'Zainab Bello', 'Northern · Grills and suya', '5.0', '74', '₦20,000'),
]


def chefs():
    cards = ''
    for img, name, spec, rating, reviews, price in CHEFS:
        cards += f'''<li class="ccard js-tilt">
  <div class="ccard__img arch">{{{{pic:{img}|w=480,800|sizes=(max-width: 700px) 78vw, 420px|alt=Chef {name.split()[0]} at work}}}}</div>
  <div class="ccard__body">
    <div class="ccard__row"><h3 class="ccard__name">{name}{{{{f:seal-check|pc-i--sm ccard__seal}}}}</h3><span class="ccard__rate">{{{{f:star|pc-i--sm}}}}{rating} <small>({reviews})</small></span></div>
    <div class="ccard__row"><span class="ccard__spec">{spec}</span><span class="ccard__price">from <b class="num">{price}</b><small>/guest</small></span></div>
  </div>
</li>'''
    cards += '''<li class="ccard ccard--join">
  <div class="ccard__join g-cocoa grain"><div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
    <span class="ccard__joinic">{{i:chef-hat|pc-i--lg}}</span>
    <h3 class="h3">Your profile could be next.</h3>
    <p>Lagos chefs and pastry chefs: list your menus, set your prices and get booked. Free for your first 30 days.</p>
    <a class="pc-btn pc-btn--primary js-magnet" href="chefs.html">Become a chef {{i:arrow-right}}</a>
  </div>
</li>'''
    return f'<ul class="ctrack" data-ctrack>{cards}</ul>'


def expand(s):
    s = s.replace('<!--MARQUEE-->', marquee()).replace('<!--DISHES-->', dishes())
    s = s.replace('<!--TRUST-->', trust()).replace('<!--CHEFS-->', chefs())
    return s


# ---------- Inner pages ----------

def phero(eyebrow, title, lead, extra='', art='', cls=''):
    """Shared inner-page hero on Cocoa."""
    return f'''<section class="phero g-cocoa grain {cls}" data-ground="dark">
  <div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="wrap phero__grid">
    <div class="phero__copy">
      <span class="eyebrow" data-reveal>{eyebrow}</span>
      <h1 class="title" data-split>{title}</h1>
      <p class="lead" data-reveal>{lead}</p>
      {extra}
    </div>
    {f'<div class="phero__art" aria-hidden="true">{art}</div>' if art else ''}
  </div>
</section>'''


FAQ = {
    'Clients': [
        ('When does Private Chef launch?', "We're getting ready to launch in Lagos. Join the waitlist and we'll email you first when bookings open."),
        ("What's the difference between Chef at Home and Cook & Deliver?", 'With Chef at Home, the chef comes to your home, cooks in your kitchen and serves. With Cook & Deliver, the chef cooks in their own kitchen and delivers the meal to your door.'),
        ('How far ahead should I book?', 'Most chefs accept bookings up to 30 days ahead. For dinners, two or three days is usually enough; for parties of 20 or more, book at least a week ahead.'),
        ('Can I see where my chef is?', "Yes. Once your chef is on the way, you can follow them live on a map in the app, with an arrival time that updates if they're running late. Location sharing stops when they arrive. You get a notification at each step: shopping, on the way, arrived, served or delivered."),
        ('Can I book meals for the whole week?', 'Yes, with Cook & Deliver. Plan lunch and dinner for the days you want, choose one or two deliveries a week, and one chef cooks it all fresh. You see the full price before you pay.'),
        ('Do I need to buy the ingredients?', 'No. The chef shops for fresh ingredients and the cost is included in the price you see. If you would rather supply them yourself, you can say so in your request.'),
        ('Can the chef cook for allergies or diets?', 'Yes. Add allergies and dietary needs when you book. Chefs confirm what they can do before they accept, so nothing is left to chance on the day.'),
        ('Which areas do you cover?', "We're starting across Lagos: Lekki, Victoria Island, Ikoyi, Ajah, Yaba, Surulere, Ikeja and Gbagada. Chefs choose how far they travel, so you only see chefs who can reach you."),
    ],
    'Bakes': [
        ('What can I order from a pastry chef?', 'Whatever they bake and list: celebration cakes, bread, pastries, small chops trays and more. Each pastry chef sets their own menu and prices.'),
        ('How far ahead should I order a cake?', 'Each pastry chef sets a lead time for every item, often 2 to 5 days for celebration cakes. The earliest ready date shows before you pay.'),
        ('Can I send my own cake design?', 'Yes. Send a custom request with photos, your date and your budget, and the pastry chef replies with a price. Photos are a guide, not an exact copy.'),
        ('Who delivers my order?', 'The pastry chef delivers it, or you pick it up. Each one sets their own delivery areas and fee, and you see them before you pay.'),
        ('How do I pay for bakes?', 'You pay the full price when you order, custom cakes included, and we hold it. The pastry chef is paid once your order has been handed over.'),
        ('Can I cancel a bake order?', 'Yes. Cancel before the pastry chef accepts and you get a full refund. After that, cancel at least 2 days before the ready date and you get 70% back; the rest covers ingredients already bought.'),
        ('What if my order arrives damaged?', 'Report it in the app with a photo within 2 hours of delivery. We hold the payment while we sort it out with the pastry chef.'),
    ],
    'Chefs': [
        ("What does it cost to join?", 'Your first 30 days are free. After that, you pay a monthly plan for what you make: Chef ₦2,995, Pastry Chef ₦2,495, or Multi-skilled Chef ₦4,495 if you cook and bake. Prices may change before launch.'),
        ("I'm a pastry chef or baker. Can I join?", 'Yes. Choose the Pastry Chef plan, list what you bake with your own prices and lead times, and deliver in the areas you choose. If you also cook meals, the Multi-skilled Chef plan covers both.'),
        ('What do I need to get verified?', 'A government ID (NIN slip, passport or driver\'s licence) for everyone, your bank details for payouts and, if you have one, your CAC registration. Chefs also share a food handler certificate or proof of food safety training; for pastry chefs it is optional and adds a badge to your profile.'),
        ('Who sets the prices?', 'You do. Price per guest, per dish or by custom quote. You can change your prices at any time; confirmed bookings keep the price agreed.'),
        ('When do I get paid?', 'Payouts are sent to your bank account within 24 hours of a completed booking.'),
        ('Can I turn down a booking?', 'Yes. You choose which requests to accept. If you decline, the client gets an automatic refund and nothing counts against you.'),
    ],
    'Payments': [
        ('How does payment work?', 'You pay securely when you book or order and we hold the money. The chef is paid only after your meal is done, and the pastry chef once your order is handed over.'),
        ('What fees will I pay?', 'You see the full price before you pay: the food, any travel or delivery fee and a service fee. There is nothing extra to pay on the day.'),
        ('Can I cancel a booking?', "Yes. Every booking shows its cancellation policy before you pay, so you know exactly what's refundable and when."),
        ('Which payment methods can I use?', 'Debit and credit cards, bank transfer and USSD. Payments are processed by a licensed Nigerian payment provider.'),
    ],
    'Safety': [
        ('How are chefs verified?', 'Every chef and pastry chef shares a government ID, and chefs add their food safety documents. Our team reviews them before a profile goes live, and verified profiles carry a green seal.'),
        ('Who sees my address?', 'Chefs see only your area while they decide. Your exact address is shared once the booking is confirmed.'),
        ('What if something goes wrong?', 'Report it in the app or message support. We hold the payment while we look into it, and we reply within 2 hours in support hours.'),
        ('Are reviews real?', 'Only clients with a completed booking can leave a review, so every rating comes from a real meal.'),
    ],
}


def faq_list(groups=None, limit=None, accordion=True):
    out = ''
    for g, items in FAQ.items():
        if groups and g not in groups: continue
        for q, a in items[:limit]:
            out += (f'<details class="qa" data-cat="{g}"><summary><span>{q}</span><span class="qa__ic" aria-hidden="true"></span></summary>'
                    f'<div class="qa__a"><p>{a}</p></div></details>\n')
    return f'<div class="qas"{" data-accordion" if accordion else ""}>{out}</div>'


AREAS = ['Lekki', 'Victoria Island', 'Ikoyi', 'Ajah', 'Yaba', 'Surulere', 'Ikeja', 'Gbagada', 'Somewhere else in Lagos']
MAKES = ['Meals', 'Bakes', 'Both meals and bakes']
CUISINES = ['Nigerian', 'West African', 'Continental', 'Grills and barbecue', 'Cakes and celebration bakes', 'Bread and pastries', 'Small chops', 'Plant-based', 'Other']
YEARS = ['Less than 2 years', '2 to 5 years', '5 to 10 years', 'More than 10 years']
TOPICS = ['A booking', 'A bake order', 'Becoming a chef or pastry chef', 'Partnerships', 'Press', 'Something else']


def help_(): return '<span class="pc-field__help" hidden>{{i:warning-circle|pc-i--sm}}<span></span></span>'


def field(p, name, label, typ, ph, empty, prefix='', auto='', req=True):
    pre = f'<span class="pc-input__prefix">{prefix}</span>' if prefix else ''
    return (f'<div class="pc-field" data-empty="{empty}"><label class="pc-field__label" for="{p}-{name}">{label}</label>'
            f'<span class="pc-input">{pre}<input id="{p}-{name}" name="{name}" type="{typ}" placeholder="{ph}" autocomplete="{auto}"{" required" if req else ""}></span>{help_()}</div>')


def select(p, name, label, opts, empty, req=True):
    o = '<option value="" disabled selected>Choose one</option>' + ''.join(f'<option>{x}</option>' for x in opts)
    return (f'<div class="pc-field" data-empty="{empty}"><label class="pc-field__label" for="{p}-{name}">{label}</label>'
            f'<span class="pc-input"><select id="{p}-{name}" name="{name}"{" required" if req else ""}>{o}</select><span class="caret">{{{{i:caret-down}}}}</span></span>{help_()}</div>')


def textarea(p, name, label, ph, empty):
    return (f'<div class="pc-field" data-empty="{empty}"><label class="pc-field__label" for="{p}-{name}">{label}</label>'
            f'<span class="pc-input pc-input--area"><textarea id="{p}-{name}" name="{name}" placeholder="{ph}" required></textarea></span>{help_()}</div>')


TICK = '<svg class="tick" viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="36"/><path d="M23 37l9 9 17-19"/></svg>'


def waitlist(p, path='client', seg=True, progress=True):
    segh = f'''<div class="pc-seg wl__seg" role="group" aria-label="I am joining as" style="--n:2"><span class="pc-seg__thumb"></span>
    <button class="pc-seg__opt" type="button" aria-pressed="true">{{{{i:users|pc-i--sm}}}}Book a chef</button>
    <button class="pc-seg__opt" type="button" aria-pressed="false">{{{{i:chef-hat|pc-i--sm}}}}I'm a chef</button></div>''' if seg else ''
    return f'''<div class="wl" data-form="waitlist" data-path="{path}"{' data-fixed="chef"' if not seg else ''}>
  <div class="wl__top"><h2 class="wl__title" data-title data-client="Join the waitlist" data-chef="Apply as a chef">{"Join the waitlist" if path == "client" else "Apply as a chef"}</h2>
  {'<span class="progress" aria-hidden="true"><i></i></span>' if progress else ''}</div>
  {segh}
  <form novalidate>
    <div class="wl__fields">
      <div class="form-row">{field(p, 'name', 'Full name', 'text', 'e.g. Tolu Adebayo', 'Enter your name', auto='name')}
      {field(p, 'phone', 'Phone number', 'tel', '803 555 0142', 'Enter your phone number', prefix='+234', auto='tel-national')}</div>
      {field(p, 'email', 'Email', 'email', 'you@example.com', 'Enter your email', auto='email')}
      {select(p, 'area', 'Area in Lagos', AREAS, 'Choose your area')}
      <div class="form-row" data-for="chef"{' hidden' if path == 'client' else ''}>{select(p, 'make', 'What do you make?', MAKES, 'Choose what you make', path == 'chef')}
      {select(p, 'cuisine', 'Main cuisine or speciality', CUISINES, 'Choose your speciality', path == 'chef')}</div>
      <div data-for="chef"{' hidden' if path == 'client' else ''}>{select(p, 'years', 'Years of experience', YEARS, 'Choose your experience', path == 'chef')}</div>
      <p class="form-plan" data-for="chef"{' hidden' if path == 'client' else ''}>{{{{f:sparkle|pc-i--sm}}}}<span data-plan>Meals use the Chef plan, bakes the Pastry Chef plan, both the Multi-skilled Chef plan. First 30 days free.</span></p>
      <button class="pc-btn pc-btn--primary pc-btn--lg pc-btn--block js-submit" type="submit" data-client="Join the waitlist" data-chef="Apply to join">{"Join the waitlist" if path == "client" else "Apply to join"} {{{{i:arrow-right}}}}</button>
      <p class="form-legal">By joining, you agree to our <a href="terms.html">Terms</a> and <a href="privacy.html">Privacy Policy</a>. We'll only contact you about Private Chef.</p>
    </div>
  </form>
  <div class="done" hidden role="status">
    {TICK}
    <h3>You're on the list.</h3>
    <p>We'll email you the moment bookings open in Lagos.</p>
    <div class="share"><span>privatechef.ng/r/tolu-4f7k</span><button class="pc-btn pc-btn--secondary pc-btn--sm js-copy" type="button">{{{{i:copy|pc-i--sm}}}}<span>Copy</span></button></div>
    <button class="pc-btn pc-btn--ghost pc-btn--sm js-again" type="button">Add someone else</button>
  </div>
</div>'''


def contact_form():
    p = 'ct'
    return f'''<div class="wl" data-form="contact">
  <div class="wl__top"><h2 class="wl__title">Send us a message</h2></div>
  <form novalidate>
    <div class="wl__fields">
      <div class="form-row">{field(p, 'name', 'Full name', 'text', 'e.g. Tolu Adebayo', 'Enter your name', auto='name')}
      {field(p, 'email', 'Email', 'email', 'you@example.com', 'Enter your email', auto='email')}</div>
      {select(p, 'topic', 'What is it about?', TOPICS, 'Choose a topic')}
      {textarea(p, 'message', 'Message', 'Tell us how we can help', 'Write your message')}
      <button class="pc-btn pc-btn--primary pc-btn--lg pc-btn--block js-submit" type="submit">Send message {{{{i:paper-plane-tilt}}}}</button>
      <p class="form-legal">We use your details only to reply. See our <a href="privacy.html">Privacy Policy</a>.</p>
    </div>
  </form>
  <div class="done" hidden role="status">{TICK}<h3>Message received.</h3><p>We'll reply soon.</p>
    <button class="pc-btn pc-btn--secondary pc-btn--sm js-again" type="button">Send another message</button></div>
</div>'''


# Plans by what a chef makes (Samuel, 5 Dec 2026). Monthly, in naira; likely to change before launch.
PLANS = [
    ('Chef', 'chef-hat', '₦2,995', 'For chefs who cook meals.', ['Chef at Home and Cook & Deliver bookings', 'Your menus and prices', 'Market map for Chef at Home', 'Payouts within 24 hours'], ''),
    ('Pastry Chef', 'cake', '₦2,495', 'For bakers and pastry chefs.', ['Cakes, bread, pastries and small chops', 'Custom cake requests and quotes', 'Your own delivery areas and fee', 'Paid in full, payout after handover'], ''),
    ('Multi-skilled Chef', 'sparkle', '₦4,495', 'For chefs who cook and bake.', ['Everything in Chef and Pastry Chef', 'One profile with Meals and Bakes', 'Bookings and orders in one calendar', 'Payouts within 24 hours'], 'Cooks and bakes'),
]


def plans():
    out = ''
    for name, ic, price, sub, feats, star in PLANS:
        f = ''.join(f'<li>{{{{i:check|pc-i--sm}}}}{x}</li>' for x in feats)
        out += f'''<li class="plan{' plan--star g-cocoa grain' if star else ''}" data-reveal>
  {f'<span class="plan__flag">{star}</span>' if star else ''}
  <span class="plan__ic">{{{{i:{ic}}}}}</span>
  <h3 class="plan__name">{name}</h3><p class="plan__sub">{sub}</p>
  <div class="plan__price"><b class="num">{price}</b><span>a month</span></div>
  <p class="plan__free">{{{{f:sparkle|pc-i--sm}}}}First 30 days free</p>
  <ul class="plan__feats">{f}</ul>
  <a class="pc-btn {'pc-btn--primary' if star else 'pc-btn--secondary'} pc-btn--lg pc-btn--block" href="#apply">Start free</a>
</li>'''
    return (f'<ul class="plans">{out}</ul>'
            '<p class="plans__note">{{i:info|pc-i--sm}}Prices are per month, in naira, and may change before launch. '
            'We will confirm your price before your free days end. Chefs who also bake can upgrade to Multi-skilled Chef at any time.</p>')


VERIFY = [
    ('user-circle', 'Create your profile', 'Your name, photo, what you make and the areas you cover.', '5 minutes'),
    ('identification-card', 'Confirm your identity', 'NIN slip, international passport or driver\'s licence. Required for every chef and pastry chef.', 'Have it ready'),
    ('certificate', 'Show food safety', 'A food handler certificate or proof of food safety training. Optional for pastry chefs, and it adds a badge to your profile.', 'PDF or photo'),
    ('bank', 'Add payout details', 'Your bank account, and your CAC registration if you have one.', 'Bank account'),
    ('video-camera', 'Meet our team', 'A short video call about your cooking or baking and how you work.', '15 minutes'),
]


def verify():
    out = ''
    for i, (ic, h, p, need) in enumerate(VERIFY):
        out += f'''<li class="vstep" data-reveal><span class="vstep__n num">{i + 1}</span>
  <div class="vstep__body"><h3 class="h3">{h}</h3><p>{p}</p></div>
  <span class="vstep__need">{{{{i:{ic}|pc-i--sm}}}}{need}</span></li>'''
    return f'<ol class="vsteps">{out}</ol>'


WEEK = [
    ('Mon', 'bell-ringing', 'A request comes in', 'Dinner for 8 in Lekki on Saturday. You see the menu, date and area.'),
    ('Mon', 'check-circle', 'You accept', 'One tap. The client has already paid, and we hold the money.'),
    ('Thu', 'chat-circle-dots', 'Plan the menu', 'Chat with the client about allergies and timing.'),
    ('Sat', 'cooking-pot', 'Cook and serve', 'Shop, cook and serve. Leave the kitchen clean.'),
    ('Sat', 'star', 'Get rated', 'The client rates the meal. Good reviews move you up in search.'),
    ('Sun', 'hand-coins', 'Get paid', 'The payout lands in your bank account within 24 hours.'),
]


def week():
    out = ''.join(f'''<li class="wk" data-reveal><span class="wk__day">{d}</span><span class="wk__dot">{{{{i:{ic}}}}}</span>
  <h3 class="wk__h">{h}</h3><p>{p}</p></li>''' for d, ic, h, p in WEEK)
    return f'<div class="week"><span class="week__line" aria-hidden="true"><i data-draw></i></span><ol class="week__list">{out}</ol></div>'


# Lagos map: stylised, not to scale. Points are placed on a 600x380 canvas.
PINS = [('Ikeja', 182, 92), ('Gbagada', 228, 150), ('Yaba', 262, 206), ('Surulere', 196, 232),
        ('Ikoyi', 338, 262), ('Victoria Island', 318, 300), ('Lekki', 432, 284), ('Ajah', 540, 272)]


def lagos_map():
    pins = ''.join(f'''<g class="pin" style="--d:{i * 90}ms" transform="translate({x} {y})"><circle class="pin__pulse" r="14"/><circle class="pin__dot" r="6"/>
  <text x="{12 if x < 500 else -12}" y="-12" text-anchor="{'start' if x < 500 else 'end'}">{n}</text></g>''' for i, (n, x, y) in enumerate(PINS))
    return f'''<svg class="lagos" viewBox="0 0 600 380" role="img" aria-label="Map of the Lagos launch areas: {', '.join(p[0] for p in PINS)}">
  <path class="lagos__land" d="M0 0H600V250C560 238 520 250 480 262C440 274 400 270 360 252C320 236 290 248 262 238C236 230 216 214 188 220C150 228 120 260 80 268C50 274 22 262 0 256Z"/>
  <path class="lagos__water" d="M0 256C22 262 50 274 80 268C120 260 150 228 188 220C216 214 236 230 262 238C290 248 320 236 360 252C400 270 440 274 480 262C520 250 560 238 600 250V318C560 304 520 312 480 316C430 322 390 324 350 318C320 314 296 320 270 330C230 344 190 340 150 336C100 330 50 340 0 346Z"/>
  <path class="lagos__shore" d="M0 346C50 340 100 330 150 336C190 340 230 344 270 330C296 320 320 314 350 318C390 324 430 322 480 316C520 312 560 304 600 318V380H0Z"/>
  <path class="lagos__bridge" d="M262 238L300 296M338 262L360 252"/>
  <path class="lagos__route" d="M182 92C200 120 214 136 228 150S256 190 262 206S300 270 318 300S380 290 432 284S510 276 540 272" pathLength="1"/>
  {pins}
  <text class="lagos__label" x="120" y="306">Lagos Lagoon</text><text class="lagos__label" x="430" y="356">Atlantic Ocean</text>
</svg>'''


# ---------- Market map (For chefs): food markets near the client, for Chef at Home shopping ----------
MARKETS = [
    # key, name, distance from client, travel, hours, known for, pin x, y, route (chef -> market -> client area)
    ('lekki', 'Lekki Market', '1.2 km', '6 min drive', 'Open until 7pm', ['Fresh fish', 'Peppers', 'Grains'], 440, 118,
     'M80 300C150 300 200 250 250 190S370 112 440 118C430 160 400 190 372 206'),
    ('ilasan', 'Ilasan Market', '1.8 km', '9 min drive', 'Open until 6pm', ['Vegetables', 'Spices', 'Palm oil'], 196, 112,
     'M80 300C96 240 130 160 196 112C236 140 266 172 290 196'),
    ('jakande', 'Jakande Market', '2.4 km', '12 min drive', 'Open until 8pm', ['Meat', 'Snails', 'Plantain'], 524, 286,
     'M80 300C200 336 380 346 524 286C474 262 424 248 388 240'),
]


def market_map():
    pins, routes, chips, data = '', '', '', ''
    for i, (k, n, d, t, h, tags, x, y, r) in enumerate(MARKETS):
        pins += (f'<g class="mm-pin" data-mm-pin="{k}" transform="translate({x} {y})">'
                 f'<circle class="mm-pin__halo" r="22"/>'
                 f'<path class="mm-pin__body" d="M0 -30c-11 0-19 8-19 19 0 14 19 31 19 31s19-17 19-31c0-11-8-19-19-19z"/>'
                 f'<path class="mm-pin__basket" d="M-8 -16h16l-2 9h-12z M-5 -16l3-6 M5 -16l-3-6"/></g>')
        routes += f'<path class="mm-route" data-mm-route="{k}" d="{r}" pathLength="1"/>'
        chips += (f'<button type="button" class="mm-chip" role="radio" aria-checked="{"true" if i == 0 else "false"}" data-mm="{k}">'
                  f'{{{{f:storefront|pc-i--sm}}}}<span><b>{n}</b><small>{d}</small></span></button>')
        tag_html = ''.join(f'<i>{x}</i>' for x in tags)
        data += (f'<template data-mm-info="{k}"><b class="mm-sheet__t">{n}</b>'
                 f'<span class="mm-sheet__m">{d} from your client · {t} · {h}</span>'
                 f'<span class="mm-sheet__tags">{tag_html}</span></template>')
    return (
        '<div class="mmap" data-mmap><div class="mmap__map">'
        '<svg class="mm" viewBox="0 0 600 460" role="img" aria-label="Map showing three food markets near a client\'s home in Lekki, '
        'with a route from the chef to the market and on to the client">'
        '<rect class="mm__ground" width="600" height="460"/>'
        '<path class="mm__water" d="M0 0H600V58C520 74 440 62 360 70S200 96 120 84 30 60 0 64Z"/>'
        '<path class="mm__park" d="M420 380c30-18 80-20 110 4s20 60-20 66-110-40-90-70z"/>'
        '<path class="mm__park" d="M40 180c24-16 64-12 74 12s-14 46-44 44-52-36-30-56z"/>'
        '<g class="mm__roads"><path d="M0 120C150 110 300 116 600 104"/><path d="M0 300C200 290 400 276 600 262"/>'
        '<path d="M110 460C140 340 150 220 170 0"/><path d="M330 460C320 330 330 200 352 0"/>'
        '<path d="M480 460C500 340 520 220 560 70"/><path d="M0 410C200 400 400 420 600 400"/></g>'
        '<g class="mm__minor"><path d="M0 210C200 200 400 196 600 186"/><path d="M240 460C250 340 236 200 262 70"/>'
        '<path d="M420 460C420 360 424 250 450 90"/></g>'
        f'{routes}'
        '<g class="mm-area"><circle class="mm-area__ring" cx="330" cy="232" r="56"/><circle class="mm-area__dot" cx="330" cy="232" r="9"/>'
        '<text class="mm-label" x="330" y="312" text-anchor="middle">Your client · approximate area</text></g>'
        '<g class="mm-chef" transform="translate(80 300)"><circle r="17"/><text class="mm-chef__t" y="5" text-anchor="middle">You</text></g>'
        f'{pins}</svg>'
        '<div class="mm-sheet glass-card" aria-live="polite"><span class="mm-sheet__ic">{{f:storefront}}</span>'
        '<div class="mm-sheet__body"></div><span class="mm-sheet__go">{{f:navigation-arrow}}<small>Start</small></span></div>'
        f'{data}</div>'
        f'<div class="mmap__chips" role="radiogroup" aria-label="Markets near your client">{chips}</div></div>'
    )


def phone(screens):
    return f'<div class="phone" aria-hidden="true"><div class="phone__notch"></div><div class="phone__screens">{screens}</div></div>'


STEPS_PHONE = '''
<div class="scr is-on" data-step="0">
  <div class="scr__bar"><b>Chefs near you</b><span>Lekki</span></div>
  <div class="scr__search">{{i:magnifying-glass|pc-i--sm}}Jollof, Saturday, 8 guests</div>
  <div class="scr__row"><img src="img/chef-amaka-480.webp" alt=""><span><b>Amaka Obi {{f:seal-check|pc-i--sm}}</b><small>Nigerian · ★ 4.9</small></span><em>₦25k</em></div>
  <div class="scr__row"><img src="img/chef-zainab-480.webp" alt=""><span><b>Zainab Bello {{f:seal-check|pc-i--sm}}</b><small>Northern · ★ 5.0</small></span><em>₦20k</em></div>
  <div class="scr__row"><img src="img/chef-tunde-480.webp" alt=""><span><b>Tunde Bakare {{f:seal-check|pc-i--sm}}</b><small>Continental · ★ 4.8</small></span><em>₦40k</em></div>
</div>
<div class="scr" data-step="1">
  <div class="scr__bar"><b>Your booking</b><span>Step 2 of 3</span></div>
  <div class="scr__card"><small>Chef at Home</small><b>Saturday 14 Nov · 7:00pm</b><span>8 guests · Party jollof menu</span></div>
  <div class="scr__line"><span>Food, 8 guests</span><b>₦88,000</b></div>
  <div class="scr__line"><span>Travel</span><b>₦4,000</b></div>
  <div class="scr__line"><span>Service fee</span><b>₦4,000</b></div>
  <div class="scr__line scr__line--total"><span>Total</span><b>₦96,000</b></div>
</div>
<div class="scr" data-step="2">
  <div class="scr__bar"><b>Payment</b><span>Secure</span></div>
  <div class="scr__held">{{f:lock-key}}<b>₦96,000 held safely</b><small>Amaka is paid after your meal is done</small></div>
  <div class="scr__chip">{{f:check-circle|pc-i--sm}}Chef confirmed</div>
  <div class="scr__chip">{{i:map-pin|pc-i--sm}}Address shared with Amaka</div>
</div>
<div class="scr" data-step="3">
  <div class="scr__bar"><b>How was dinner?</b><span>Saturday</span></div>
  <div class="scr__rate"><img src="img/chef-amaka-480.webp" alt=""><b>Rate Amaka</b><span class="scr__stars">{{f:star}}{{f:star}}{{f:star}}{{f:star}}{{f:star}}</span></div>
  <div class="scr__quote">"The jollof was the talk of the night."</div>
  <div class="scr__chip scr__chip--ok">{{f:check-circle|pc-i--sm}}Payment released to Amaka</div>
</div>'''


APP_PHONE = '''
<div class="scr is-on">
  <div class="scr__bar"><b>Good evening, Tolu</b><span>{{i:bell|pc-i--sm}}</span></div>
  <div class="scr__hero"><small>Tonight in Lekki</small><b>12 chefs available</b></div>
  <div class="scr__row"><img src="img/chef-amaka-480.webp" alt=""><span><b>Amaka Obi {{f:seal-check|pc-i--sm}}</b><small>Nigerian · ★ 4.9</small></span><em>₦25k</em></div>
  <div class="scr__row"><img src="img/chef-tunde-480.webp" alt=""><span><b>Tunde Bakare {{f:seal-check|pc-i--sm}}</b><small>Continental · ★ 4.8</small></span><em>₦40k</em></div>
  <div class="scr__tabs"><span class="is-on">{{f:house|pc-i--sm}}</span><span>{{i:magnifying-glass|pc-i--sm}}</span><span>{{i:calendar-blank|pc-i--sm}}</span><span>{{i:user|pc-i--sm}}</span></div>
</div>'''


LEGAL = {
    'terms': [
        ('About these terms', 'These terms cover your use of the Private Chef website and app, run by C-ZUCHI GLOBAL SERVICES LIMITED in Lagos, Nigeria. By creating an account or making a booking, you agree to them.'),
        ('Who we are', 'Private Chef is a marketplace. We connect clients with independent chefs and pastry chefs and handle booking, ordering and payment. They are not our employees; each one is responsible for the food they make and the service they give.'),
        ('Your account', 'You must be 18 or older and give accurate details. Keep your login safe; you are responsible for what happens in your account.'),
        ('Bookings and bake orders', 'A chef booking is confirmed when the chef accepts your request and your payment succeeds. A bake order is confirmed when the pastry chef accepts it and your payment succeeds. Before you pay, you see the menu or items, the date or ready date, the total price and the cancellation policy.'),
        ('Payments and fees', 'You pay the full price when you book or order, including custom cakes. We hold the payment and release it to the chef after the booking is complete, or to the pastry chef after your order is handed over. Prices include food, any travel or delivery fee and our service fee.'),
        ('Cancellations and refunds', 'If a chef or pastry chef declines or cancels, you receive a full refund. If you cancel a chef booking, the refund follows the policy shown on your booking. If you cancel a bake order before the pastry chef accepts it, you receive a full refund; after that, cancelling at least 2 days before the ready date returns 70% of the price. Refunds return to your original payment method within 5 to 10 working days.'),
        ('Delivery of bake orders', 'Pastry chefs deliver bake orders themselves, to the areas and for the fee shown before you pay, or you collect them. The pastry chef is responsible for the order until it is handed over. Report damage with a photo within 2 hours of delivery; we hold the payment while we review it.'),
        ('Chefs and pastry chefs', 'Everyone who cooks or bakes on Private Chef must pass verification, including a government ID, keep their documents current and follow food safety law. Plans are chosen by what you make (Chef, Pastry Chef or Multi-skilled Chef), are billed monthly after a 30-day free period, and can be cancelled at any time.'),
        ('Reviews and conduct', 'Reviews must be honest and based on a real booking. We remove content that is abusive, false or unlawful, and may suspend accounts that break these terms.'),
        ('Liability', 'We work to keep the platform safe and available, but we are not liable for losses caused by a chef or client beyond what the law allows. Nothing here limits rights you have under Nigerian consumer law.'),
        ('Changes and contact', 'We may update these terms and will tell you about important changes before they apply. Questions: {{c:email}}.'),
    ],
    'privacy': [
        ('Our approach', 'We collect only what we need to run bookings safely, and we never sell your personal data. This policy follows the Nigeria Data Protection Act 2023.'),
        ('What we collect', 'Your name, phone number, email and area; your address once you book or order; booking, order and payment records; messages with chefs and pastry chefs; and, for chefs and pastry chefs, identity and verification documents.'),
        ('How we use it', 'To create your account, match you with chefs, process payments, keep the platform safe, provide support and, if you agree, send you news about Private Chef.'),
        ('Who we share it with', 'Your chef or pastry chef sees your area while deciding and your exact address once a booking or delivery order is confirmed. Payment providers process payments. We share data with authorities only when the law requires it.'),
        ('How long we keep it', 'Account data is kept while your account is open. Booking and payment records are kept for 6 years for tax and legal reasons. Waitlist details are deleted if we don\'t launch in your area within 12 months.'),
        ('Your rights', 'You can ask to see, correct, export or delete your data, and you can withdraw consent for marketing at any time. Email {{c:email}} and we will reply within 30 days.'),
        ('Security', 'Data is encrypted in transit and at rest. Payment card details are handled by our payment provider and never stored by us.'),
        ('Cookies', 'The website uses essential cookies to work and, with your consent, analytics cookies to improve it.'),
        ('Contact', 'Data protection questions: {{c:email}}. Private Chef, C-ZUCHI GLOBAL SERVICES LIMITED, Lagos, Nigeria.'),
    ],
}


def legal(kind):
    secs = LEGAL[kind]
    toc = ''.join(f'<li><a href="#s{i + 1}">{h}</a></li>' for i, (h, _) in enumerate(secs))
    body = ''.join(f'<section id="s{i + 1}" class="legal__sec"><h2>{i + 1}. {h}</h2><p>{p}</p></section>' for i, (h, p) in enumerate(secs))
    other = ('privacy', 'Privacy policy', 'How we collect, use and protect your data.') if kind == 'terms' else ('terms', 'Terms of use', 'The rules for using Private Chef as a client, a chef or a pastry chef.')
    nxt = (f'<a class="legal__next" href="{other[0]}.html"><span><small>Also read</small><b>{other[1]}</b><em>{other[2]}</em></span>'
           '{{i:arrow-right}}</a>')
    return (f'<div class="legal__grid"><aside class="legal__side">{legal_switch(kind)}<nav class="legal__toc" aria-label="On this page"><h2>On this page</h2><ol>{toc}</ol></nav></aside>'
            f'<div class="legal__body">{body}{nxt}</div></div>')


def legal_switch(kind):
    """Pill switch between the two legal pages, shown in the hero and in the sticky side column."""
    tabs = [('terms', 'Terms of use'), ('privacy', 'Privacy policy')]
    links = ''.join(f'<a class="lswitch__opt" href="{k}.html"{" aria-current=page" if k == kind else ""}>{t}</a>' for k, t in tabs)
    return f'<nav class="lswitch" aria-label="Legal pages" style="--i:{0 if kind == "terms" else 1}"><span class="lswitch__thumb" aria-hidden="true"></span>{links}</nav>'


_old_expand = expand


# ---------- Live tracking demo ("Try it yourself"): Home and How it works ----------
# Each step: key, icon, title, detail, minutes from the planned time, demo position (0-1), live delay (min),
# and the notification the client gets. Map moves along leg 'a' (chef to market) then 'b' (to the client).
import json as _json

TRACK = {
    'home': {
        'label': 'Chef at Home', 'icon': 'chef-hat', 'when': 'Dinner at', 'times': ['13:00', '19:00', '20:30'], 'time': 1,
        'chef': 'Amaka', 'img': 'img/chef-amaka-480.webp', 'day': 'Sat', 'legs': ['a', 'b'],
        'path': [[0, 'a', 0], [0.14, 'a', 0], [0.26, 'a', 1], [0.4, 'b', 0], [0.64, 'b', 1], [1, 'b', 1]],
        'late': [0.5, 8, 'Running 8 minutes late', 'Traffic on Admiralty Way. Your new arrival time is updated.'],
        'steps': [
            ['go', 'shopping-bag', 'Heading to the market', 'Amaka leaves for Lekki Market to buy fresh ingredients.', -240, 0, 0],
            ['shop', 'storefront', 'Shopping at Lekki Market', 'Tomatoes, peppers and fish, bought today. Receipts go in the app.', -205, 0.2, 0],
            ['way', 'navigation-arrow', 'On the way to you', 'Live location on. Follow her across Lekki, minute by minute.', -150, 0.4, 0],
            ['cook', 'cooking-pot', 'Arrived and cooking', 'Amaka is in your kitchen. Location sharing stops on arrival.', -120, 0.66, 8],
            ['serve', 'fork-knife', 'Dinner is served', 'Back on time. Eight guests, one happy host.', 0, 0.84, 0],
            ['done', 'sparkle', 'Kitchen cleaned, all done', 'Rate Amaka and add a tip if you like.', 75, 0.96, 0],
        ],
    },
    'deliver': {
        'label': 'Cook & Deliver', 'icon': 'moped', 'when': 'Delivered at', 'times': ['12:30', '18:30', '20:00'], 'time': 1,
        'chef': 'Zainab', 'img': 'img/chef-zainab-480.webp', 'day': 'Sat', 'legs': ['c'],
        'path': [[0, 'c', 0], [0.42, 'c', 0], [0.88, 'c', 1], [1, 'c', 1]],
        'late': [0.56, 8, 'Running 8 minutes late', 'Rain on Lekki-Epe Expressway. Your food is sealed and warm.'],
        'steps': [
            ['cook', 'cooking-pot', 'Cooking in Zainab\'s kitchen', 'Your order is on the stove, made fresh today.', -180, 0, 0],
            ['pack', 'package', 'Packed and sealed', 'Sealed for the trip. A photo of your order is sent to you.', -55, 0.26, 0],
            ['way', 'moped', 'Out for delivery', 'Live location on. Watch it come to your area.', -45, 0.42, 0],
            ['drop', 'house-line', 'Delivered', 'Handed over at your door. Enjoy your meal.', 0, 0.88, 8],
            ['done', 'star', 'Rate your meal', 'Tell other Lagos food lovers how it was.', 10, 0.96, 8],
        ],
    },
    'bakes': {
        'label': 'Bakes', 'icon': 'cake', 'when': 'Ready Saturday at', 'times': ['10:00', '14:00', '17:00'], 'time': 1,
        'chef': 'Ada', 'img': 'img/bake-baker-640.webp', 'day': 'Sat', 'legs': ['d'],
        'path': [[0, 'd', 0], [0.5, 'd', 0], [0.88, 'd', 1], [1, 'd', 1]],
        'late': None,
        'steps': [
            ['bake', 'cake', 'Baking your cake', 'Three layers of vanilla sponge, in the oven the day before.', -1320, 0, 0],
            ['dec', 'paint-brush', 'Decorating', 'Your design, piped by hand. A photo comes to you to check.', -1080, 0.2, 0],
            ['box', 'package', 'Boxed and ready', 'Boxed, labelled and ready on your date.', -60, 0.36, 0],
            ['way', 'moped', 'Out for delivery', 'Live location on. Your pastry chef brings it to you.', -40, 0.5, 0],
            ['drop', 'gift', 'Handed over', 'Payment is released to the pastry chef after handover.', 0, 0.88, 0],
        ],
    },
}

TRACK_MAP = '''<svg class="tmap" viewBox="0 0 300 560" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <rect class="mm__ground" width="300" height="560"/>
  <path class="mm__water" d="M0 470C60 456 120 478 180 466S270 446 300 452V560H0Z"/>
  <path class="mm__park" d="M196 120c22-12 58-10 66 10s-10 40-36 38-46-30-30-48z"/>
  <path class="mm__park" d="M18 300c18-10 44-6 50 10s-10 30-30 28-34-24-20-38z"/>
  <g class="mm__roads"><path d="M0 180C100 172 200 176 300 168"/><path d="M0 330C100 322 200 312 300 300"/><path d="M70 560C80 420 66 260 92 0"/><path d="M226 560C230 420 226 260 250 0"/></g>
  <g class="mm__minor"><path d="M0 250C100 244 200 240 300 232"/><path d="M150 560C156 420 146 280 166 0"/><path d="M0 410C100 404 200 400 300 392"/></g>
  <path class="tmap__route" data-leg="a" d="M74 410C78 340 70 260 90 178"/>
  <path class="tmap__route" data-leg="b" d="M90 178C130 174 160 176 166 210S172 272 200 290 224 300 232 300"/>
  <path class="tmap__route" data-leg="c" d="M74 410C110 400 150 398 158 370S160 330 190 318 222 304 232 300"/>
  <path class="tmap__route" data-leg="d" d="M60 120C90 118 150 120 162 150S170 228 196 262 224 296 232 300"/>
  <g class="tmap__place" data-place="market" transform="translate(90 178)"><circle r="13"/><path d="M-6 -3h12l-1.5 7h-9z M-3.5 -3l2-4 M3.5 -3l-2-4"/><text y="-20" text-anchor="middle">Lekki Market</text></g>
  <g class="tmap__home"><circle class="tmap__ring" cx="232" cy="300" r="40"/><circle class="tmap__dot" cx="232" cy="300" r="7"/><text x="232" y="356" text-anchor="middle">Your area</text></g>
  <g class="tmap__chef" data-chef><circle class="tmap__pulse" r="22"/><circle class="tmap__rim" r="17"/><clipPath id="tmap-av"><circle r="14"/></clipPath><image data-av href="img/chef-amaka-480.webp" x="-14" y="-14" width="28" height="28" clip-path="url(#tmap-av)" preserveAspectRatio="xMidYMid slice"/></g>
</svg>'''


def tracker():
    s = TRACK['home']
    tabs = ''.join(f'<button type="button" class="trk__tab" role="radio" aria-checked="{"true" if k == "home" else "false"}" data-tsvc="{k}">'
                   f'{{{{i:{v["icon"]}|pc-i--sm}}}}{v["label"]}</button>' for k, v in TRACK.items())
    steps = ''.join(f'<li><button type="button" class="trk__step" data-si="{i}"><span class="trk__dot">{{{{i:{st[1]}|pc-i--sm}}}}</span>'
                    f'<span class="trk__st"><b>{st[2]}</b><small>{st[3]}</small></span><span class="trk__time"></span></button></li>'
                    for i, st in enumerate(s['steps']))
    icons = sorted({st[1] for v in TRACK.values() for st in v['steps']} | {v['icon'] for v in TRACK.values()})
    # every icon the steps can show, ready for the script to clone
    sprites = ''.join(f'<span data-ic="{n}">{{{{i:{n}|pc-i--sm}}}}</span>' for n in icons)
    return f'''<div class="trk" data-trk>
  <div class="trk__ctrl glass-panel" data-reveal>
    <span class="trk__label">1 · Pick a service</span>
    <div class="trk__tabs" role="radiogroup" aria-label="Service">{tabs}</div>
    <span class="trk__label" data-when>2 · {s['when']}</span>
    <div class="trk__times" role="radiogroup" aria-label="Time"></div>
    <div class="trk__go">
      <button type="button" class="pc-btn pc-btn--primary pc-btn--lg js-magnet" data-play><span class="trk__ic trk__ic--play">{{{{f:play}}}}</span><span class="trk__ic trk__ic--pause">{{{{f:pause}}}}</span><span class="trk__ic trk__ic--replay">{{{{i:arrow-counter-clockwise}}}}</span><span data-play-t>Start the demo</span></button>
      <span class="trk__hint">About 20 seconds. Drag the slider or tap a step to jump.</span>
    </div>
  </div>
  <div class="trk__stage" data-reveal>
    <div class="phone trk__phone"><div class="phone__notch"></div><div class="phone__screens">
      <div class="tscr">
        <div class="tscr__status"><b data-clock>3:00</b><span>{{{{f:cell-signal-full}}}}{{{{f:battery-high}}}}</span></div>
        {TRACK_MAP}
        <div class="tscr__top"><small data-svc-label>Chef at Home · Sat</small><b data-title>Heading to the market</b>
          <span class="tscr__eta"><span data-eta-label>Arriving</span> <s data-planned></s> <b data-eta></b></span></div>
        <div class="tscr__toast" data-toast role="status" aria-live="polite"><img src="img/logo-chef-96.png" alt="" width="28" height="31"><span><small>Private Chef · now</small><b data-toast-t></b><span data-toast-m></span></span></div>
        <div class="tscr__sheet">
          <div class="tscr__who"><img data-av-img src="{s['img']}" alt="" width="40" height="40"><span><b><span data-chef-name>{s['chef']}</span> {{{{f:seal-check|pc-i--sm}}}}</b><small data-live>Live location on</small></span>
            <span class="tscr__btns"><i>{{{{f:chat-circle-dots|pc-i--sm}}}}</i><i>{{{{f:phone|pc-i--sm}}}}</i></span></div>
          <div class="tscr__bar"><i data-bar></i></div>
          <p class="tscr__detail" data-detail></p>
        </div>
        <div class="tscr__end" data-end><b>That's live tracking.</b><span>On every booking, in the app.</span>
          <span class="tscr__stars" aria-hidden="true">{{{{f:star}}}}{{{{f:star}}}}{{{{f:star}}}}{{{{f:star}}}}{{{{f:star}}}}</span>
          <a class="pc-btn pc-btn--primary tscr__cta v1" href="join.html">Join the waitlist {{{{i:arrow-right|pc-i--sm}}}}</a><a class="pc-btn pc-btn--primary tscr__cta v2" href="join.html">Get the app {{{{i:arrow-right|pc-i--sm}}}}</a></div>
      </div>
    </div></div>
    <label class="trk__scrub"><span class="sr-only">Move through the demo</span><input type="range" min="0" max="1000" value="0" data-scrub></label>
  </div>
  <ol class="trk__steps" data-steps aria-label="Booking timeline">{steps}</ol>
  <div class="trk__sprites" hidden>{sprites}</div>
  <script type="application/json" data-trk-data>{_json.dumps(TRACK, ensure_ascii=False)}</script>
</div>'''


# ---------- Weekly meal prep ("Plan your week"): Home ----------
PLAN_DISHES = [
    ('jollof', 'Party jollof', 'img/cut-jollof.webp', 6500),
    ('efo', 'Ẹ̀fọ́ riro & pounded yam', 'img/cut-efo.webp', 7000),
    ('egusi', 'Egusi & semo', 'img/cut-egusi.webp', 6800),
    ('fish', 'Grilled fish & plantain', 'img/cut-fish.webp', 9500),
    ('chef', "Chef's choice", '', 7000),
]
PLAN_DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
PLAN_DAYS_LONG = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def planner():
    def token(k, n, img):
        art = f'<img src="{img}" alt="" width="64" height="64" loading="lazy">' if img else '<span class="wkp__chefs">{{f:sparkle}}</span>'
        return art
    tray = ''.join(f'<button type="button" class="wkp__dish" data-dish="{k}" data-name="{n}" data-price="{p}" aria-pressed="false">'
                   f'<span class="wkp__art">{token(k, n, img)}</span><span class="wkp__dn"><b>{n}</b><small>₦{p:,} a portion</small></span></button>'
                   for k, n, img, p in PLAN_DISHES)
    head = ''.join(f'<span class="wkp__day" data-col="{i}" style="--c:{i}"><b>{d}</b><i class="wkp__van" data-van="{i}" title="Delivery day">{{{{f:moped|pc-i--sm}}}}</i></span>' for i, d in enumerate(PLAN_DAYS))
    cells = ''
    for r, meal in enumerate(['Lunch', 'Dinner']):
        cells += f'<span class="wkp__meal" style="--r:{r}">{meal}</span>'
        for i, d in enumerate(PLAN_DAYS_LONG):
            cells += (f'<button type="button" class="wkp__slot" data-slot="{i}-{r}" data-c="{i}" style="--c:{i};--r:{r}" data-day="{d}" data-meal="{meal.lower()}" '
                      f'aria-label="{d} {meal.lower()}: empty"><span class="wkp__plus">{{{{i:plus|pc-i--sm}}}}</span></button>')
    arts = ''.join(f'<template data-art="{k}">{token(k, n, img)}</template>' for k, n, img, p in PLAN_DISHES)
    return f'''<div class="wkp" data-wkp>
  <div class="wkp__board" data-reveal>
    <div class="wkp__tools">
      <div class="wkp__seg" role="radiogroup" aria-label="Portions">
        <span>Portions</span><button type="button" role="radio" aria-checked="true" data-ppl="1">1</button><button type="button" role="radio" aria-checked="false" data-ppl="2">2</button><button type="button" role="radio" aria-checked="false" data-ppl="4">4</button>
      </div>
      <div class="wkp__seg" role="radiogroup" aria-label="Deliveries a week">
        <span>Deliveries</span><button type="button" role="radio" aria-checked="false" data-drops="1">1 a week</button><button type="button" role="radio" aria-checked="true" data-drops="2">2 a week</button>
      </div>
      <span class="wkp__acts"><button type="button" class="wkp__act" data-fill>{{{{f:magic-wand|pc-i--sm}}}}Fill my week</button><button type="button" class="wkp__act" data-clear>{{{{i:arrow-counter-clockwise|pc-i--sm}}}}Clear</button></span>
    </div>
    <div class="wkp__grid" data-grid><span class="wkp__corner"></span>{head}{cells}</div>
    <p class="wkp__how" data-how>{{{{i:hand-pointing|pc-i--sm}}}}<span>Pick a dish, then tap the days you want it. On a computer you can drag it straight in.</span></p>
    <div class="wkp__tray" role="group" aria-label="Dishes">{tray}</div>
  </div>
  <aside class="wkp__sum glass-panel" data-reveal aria-live="polite">
    <span class="wkp__sumlabel">Your week</span>
    <div class="wkp__ring"><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="wkp__track" cx="60" cy="60" r="52"/><circle class="wkp__prog" data-ring cx="60" cy="60" r="52" pathLength="1"/></svg>
      <span><b class="num" data-count-meals>0</b><small>of 14 meals</small></span></div>
    <dl class="wkp__dl">
      <div><dt>Deliveries</dt><dd data-sum-drops>Sun and Wed evening</dd></div>
      <div><dt>Food</dt><dd class="num" data-sum-food>₦0</dd></div>
      <div><dt>Delivery</dt><dd class="num" data-sum-fee>₦0</dd></div>
      <div class="wkp__total"><dt>Estimated week</dt><dd class="num" data-sum-total>₦0</dd></div>
    </dl>
    <a class="pc-btn pc-btn--primary pc-btn--lg pc-btn--block js-magnet v1" href="join.html">Join the waitlist {{{{i:arrow-right}}}}</a>
    <a class="pc-btn pc-btn--primary pc-btn--lg pc-btn--block js-magnet v2" href="join.html">Book this week {{{{i:arrow-right}}}}</a>
    <small class="wkp__fine">Sample dishes and prices. Your chef sets the real menu and price, and cooks in batches on delivery days.</small>
  </aside>
  {arts}
</div>'''



def expand(s):
    s = _old_expand(s)
    s = re.sub(r'<!--FAQ:([^:>]*):?(\d*)-->', lambda m: faq_list(m.group(1).split(',') if m.group(1) != 'all' else None, int(m.group(2)) if m.group(2) else None), s)
    s = re.sub(r'<!--WAITLIST:(\w+):(\w+)(:noseg)?-->', lambda m: waitlist(m.group(1), m.group(2), seg=not m.group(3)), s)
    s = s.replace('<!--CONTACTFORM-->', contact_form()).replace('<!--PLANS-->', plans()).replace('<!--VERIFY-->', verify())
    s = s.replace('<!--TRACK-->', tracker()).replace('<!--PLANNER-->', planner())
    s = s.replace('<!--WEEK-->', week()).replace('<!--MAP-->', lagos_map()).replace('<!--MARKETMAP-->', market_map())
    s = s.replace('<!--PHONE:steps-->', phone(STEPS_PHONE)).replace('<!--PHONE:app-->', phone(APP_PHONE))
    s = re.sub(r'<!--LEGAL:(\w+)-->', lambda m: legal(m.group(1)), s)
    s = re.sub(r'<!--LSWITCH:(\w+)-->', lambda m: legal_switch(m.group(1)), s)
    s = re.sub(r'<!--PHERO\|(.*?)-->', lambda m: phero(*[x.strip() for x in m.group(1).split('|')]), s, flags=re.S)
    s = s.replace('[[CTA]]', '<!--CTA-->').replace('[[APPS]]', '<!--APPS-->')
    s = re.sub(r'\[\[BADGE:([^\]]*)\]\]', lambda m: '<!--BADGE:' + m.group(1) + '-->', s)
    s = re.sub(r'\[\[PHONE:(\w+)\]\]', lambda m: phone(STEPS_PHONE if m.group(1) == 'steps' else APP_PHONE), s)
    return s

Here's a homepage design that reads like a well-edited magazine more than a theme. Type and spacing do most of the work, so it stays fast and easy to read. The plan comes first, then a complete HTML/CSS starting point you can drop into any static site generator.

## The concept: "Technical quarterly"

- **Tone.** It should feel calm and confident. Most engineering blogs look like dashboards or landing pages, so this one looks more like a printed journal that happens to be about software.
- **Hierarchy.** There are three clear levels. One featured essay leads the page, a grid of recent posts sits below it, and a quiet footer for browsing by topic closes it out.
- **Type.**
  - Headlines use a serif with character, such as *Fraunces*, *Newsreader* or *Source Serif 4*.
  - Body text and the interface use a neutral sans, such as *Inter* or the system UI font.
  - Metadata (dates, reading time, tags) uses a monospace, such as *JetBrains Mono* or *IBM Plex Mono*. This is a nod to the subject matter.
- **Colour.** The background is warm off-white paper (`#f7f5f0`) with near-black ink (`#1a1a1a`). A single accent, burnt orange (`#d9480f`), is used only for links, tags and focus states. Dark mode inverts these through CSS variables.
- **Imagery.** Photos are optional. When a post has no image, the card shows a large monospace category label on a tinted block. This avoids stock photos of laptops and keeps the grid looking consistent.

## Page structure

```
┌────────────────────────────────────────────────────────────┐
│ MASTHEAD   wordmark · Essays  Guides  Notes  Archive · ⌕ ◐ │
├────────────────────────────────────────────────────────────┤
│ FEATURED                                                   │
│ ┌──────────────────────────┐  DISTRIBUTED SYSTEMS · 14 min │
│ │                          │  Your Retry Logic Is a        │
│ │       cover image /      │  Denial-of-Service Attack     │
│ │       diagram            │  Standfirst: two lines that   │
│ │                          │  sell the argument…           │
│ └──────────────────────────┘  Author · 2 Dec 2026  → Read  │
├────────────────────────────────────────────────────────────┤
│ RECENT ───────────────────────────────────── View all →    │
│ ┌────────┐ ┌────────┐ ┌────────┐                           │
│ │ card   │ │ card   │ │ card   │   3 columns ≥ 1024px      │
│ └────────┘ └────────┘ └────────┘   2 columns ≥ 640px       │
│ ┌────────┐ ┌────────┐ ┌────────┐   1 column on mobile      │
│ └────────┘ └────────┘ └────────┘                           │
├────────────────────────────────────────────────────────────┤
│ TOPICS: Architecture · Testing · Performance · Career …    │
│ Newsletter signup (one field) · RSS · © footer             │
└────────────────────────────────────────────────────────────┘
```

### Design decisions

1. **The featured article gets the space it earns.** It uses an asymmetric 7/5 split on desktop and stacks on mobile. The headline is the largest text on the page, set with `clamp()` so it scales smoothly between screen sizes. Under it is a short summary paragraph (a "standfirst" in magazine terms), because engineers decide whether to read based on the argument, not the title.
2. **Grid cards show only what helps someone decide to read.** Each card has a category, title, a one-line summary, date and reading time. Author avatars, like counts and view counters are left out.
3. **The whole card is clickable, but stays accessible.** The title holds the only link, and a CSS pseudo-element stretches its click area over the card. Screen readers announce one link per card instead of three.
4. **There is no carousel, hero slider or infinite scroll.** The grid shows 6 posts, followed by a plain "View all posts" link to a paginated archive.
5. **It's fast by default.** The page uses system fonts or two self-hosted variable fonts, no JavaScript is needed for the layout, images use `loading="lazy"` with fixed aspect ratios to avoid layout shift, and colour scheme follows `prefers-color-scheme`.

## Starter code

A single file with semantic HTML and modern CSS (grid, `clamp()`, custom properties, `:focus-visible`), and no framework.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Signal &amp; Noise: writing on software engineering</title>
  <style>
    :root {
      --paper: #f7f5f0;
      --ink: #1a1a1a;
      --muted: #5c5a55;
      --rule: #dcd8ce;
      --tint: #ece8df;
      --accent: #d9480f;
      --serif: "Fraunces", "Newsreader", Georgia, serif;
      --sans: "Inter", system-ui, -apple-system, sans-serif;
      --mono: "JetBrains Mono", ui-monospace, "SF Mono", Menlo, monospace;
      --max: 72rem;
      --gap: clamp(1.25rem, 3vw, 2.5rem);
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --paper: #121212; --ink: #ecebe7; --muted: #a3a09a;
        --rule: #2e2d2a; --tint: #1d1c1a; --accent: #ff7a45;
      }
    }

    * { box-sizing: border-box; margin: 0; }
    body {
      background: var(--paper); color: var(--ink);
      font: 1rem/1.6 var(--sans);
      -webkit-font-smoothing: antialiased;
    }
    a { color: inherit; text-decoration: none; }
    a:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
    .wrap { max-width: var(--max); margin-inline: auto; padding-inline: var(--gap); }

    /* Masthead */
    .masthead { border-bottom: 1px solid var(--rule); }
    .masthead .wrap {
      display: flex; align-items: center; justify-content: space-between;
      gap: 1rem; padding-block: 1.25rem;
    }
    .wordmark { font: 600 1.5rem/1 var(--serif); letter-spacing: -0.01em; }
    .wordmark span { color: var(--accent); }
    .nav { display: flex; gap: 1.5rem; font-size: 0.925rem; color: var(--muted); }
    .nav a:hover { color: var(--ink); }

    /* Shared metadata style */
    .meta {
      font: 500 0.75rem/1.4 var(--mono);
      letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted);
    }
    .meta .cat { color: var(--accent); }

    /* Featured */
    .featured {
      display: grid; gap: var(--gap); align-items: center;
      padding-block: clamp(2.5rem, 6vw, 5rem);
      border-bottom: 1px solid var(--rule);
    }
    @media (min-width: 900px) {
      .featured { grid-template-columns: 7fr 5fr; }
    }
    .featured figure {
      aspect-ratio: 4 / 3; background: var(--tint);
      border-radius: 4px; overflow: hidden;
    }
    .featured img { width: 100%; height: 100%; object-fit: cover; }
    .featured h1 {
      font: 600 clamp(2rem, 4.5vw, 3.5rem)/1.05 var(--serif);
      letter-spacing: -0.02em; margin-block: 0.75rem 1rem;
      text-wrap: balance;
    }
    .featured h1 a:hover { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 6px; }
    .standfirst { font-size: 1.15rem; color: var(--muted); max-width: 36ch; }
    .byline { margin-top: 1.5rem; display: flex; gap: 1rem; align-items: center; }
    .byline .read { color: var(--accent); font-weight: 600; }

    /* Recent grid */
    .section-head {
      display: flex; justify-content: space-between; align-items: baseline;
      padding-block: 3rem 1.5rem;
    }
    .section-head h2 { font: 600 0.8rem/1 var(--mono); letter-spacing: 0.12em; text-transform: uppercase; }
    .section-head a { font-size: 0.9rem; color: var(--accent); }

    .grid {
      display: grid; gap: 2.5rem var(--gap);
      grid-template-columns: repeat(auto-fill, minmax(min(100%, 18rem), 1fr));
      padding-bottom: 4rem; list-style: none; padding-left: 0;
    }
    .card { position: relative; display: flex; flex-direction: column; gap: 0.6rem; }
    .card .thumb {
      aspect-ratio: 16 / 10; background: var(--tint); border-radius: 4px;
      display: grid; place-items: center; overflow: hidden;
      font: 600 1.5rem var(--mono); color: var(--muted);
      transition: transform 0.25s ease;
    }
    .card .thumb img { width: 100%; height: 100%; object-fit: cover; }
    .card h3 { font: 600 1.35rem/1.2 var(--serif); letter-spacing: -0.01em; text-wrap: balance; }
    .card h3 a::after { content: ""; position: absolute; inset: 0; }  /* whole card clickable */
    .card p { color: var(--muted); font-size: 0.95rem; }
    .card:hover .thumb { transform: translateY(-3px); }
    .card:hover h3 { color: var(--accent); }
    @media (prefers-reduced-motion: reduce) { .card .thumb { transition: none; } }

    /* Footer */
    .footer { border-top: 1px solid var(--rule); padding-block: 3rem; color: var(--muted); font-size: 0.9rem; }
    .topics { display: flex; flex-wrap: wrap; gap: 0.5rem 1.25rem; margin-bottom: 2rem; }
    .topics a:hover { color: var(--accent); }
    .signup { display: flex; gap: 0.5rem; max-width: 26rem; }
    .signup input {
      flex: 1; padding: 0.6rem 0.8rem; font: inherit; color: var(--ink);
      background: transparent; border: 1px solid var(--rule); border-radius: 4px;
    }
    .signup button {
      padding: 0.6rem 1rem; font: 600 0.9rem var(--sans); cursor: pointer;
      background: var(--ink); color: var(--paper); border: 0; border-radius: 4px;
    }
  </style>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <a class="wordmark" href="/">Signal<span>&amp;</span>Noise</a>
    <nav class="nav" aria-label="Primary">
      <a href="/essays">Essays</a>
      <a href="/guides">Guides</a>
      <a href="/notes">Notes</a>
      <a href="/archive">Archive</a>
    </nav>
  </div>
</header>

<main class="wrap">

  <article class="featured">
    <figure>
      <img src="/img/retry-storm.webp" alt="Diagram of client retries amplifying load on a failing service" width="1200" height="900">
    </figure>
    <div>
      <p class="meta"><span class="cat">Distributed systems</span> · 14 min read</p>
      <h1><a href="/essays/retry-logic-dos">Your Retry Logic Is a Denial-of-Service Attack</a></h1>
      <p class="standfirst">Exponential backoff alone won't save you. Here's how retry budgets, jitter and load shedding work together, and how to tell which one you're missing.</p>
      <div class="byline meta">
        <span>Maya Okafor · <time datetime="2026-12-02">2 Dec 2026</time></span>
        <a class="read" href="/essays/retry-logic-dos" aria-hidden="true" tabindex="-1">Read →</a>
      </div>
    </div>
  </article>

  <section aria-labelledby="recent-title">
    <div class="section-head">
      <h2 id="recent-title">Recent</h2>
      <a href="/archive">View all posts →</a>
    </div>

    <ul class="grid">
      <li class="card">
        <div class="thumb" aria-hidden="true">{ }</div>
        <p class="meta"><span class="cat">Testing</span> · 8 min</p>
        <h3><a href="/guides/property-based-testing">Property-Based Testing for People Who Hate Math</a></h3>
        <p>Stop writing examples and start describing invariants.</p>
        <p class="meta"><time datetime="2026-11-27">27 Nov 2026</time></p>
      </li>
      <li class="card">
        <div class="thumb" aria-hidden="true">ms</div>
        <p class="meta"><span class="cat">Performance</span> · 11 min</p>
        <h3><a href="/essays/p99-lies">Your p99 Is Lying to You</a></h3>
        <p>Coordinated omission, and why your load tests look better than production.</p>
        <p class="meta"><time datetime="2026-11-20">20 Nov 2026</time></p>
      </li>
      <li class="card">
        <div class="thumb" aria-hidden="true">→→</div>
        <p class="meta"><span class="cat">Architecture</span> · 9 min</p>
        <h3><a href="/essays/boring-queues">In Defence of the Boring Queue</a></h3>
        <p>A Postgres table goes further than you think before you need Kafka.</p>
        <p class="meta"><time datetime="2026-11-13">13 Nov 2026</time></p>
      </li>
      <li class="card">
        <div class="thumb" aria-hidden="true">git</div>
        <p class="meta"><span class="cat">Practice</span> · 6 min</p>
        <h3><a href="/notes/commit-messages">Commit Messages as Design Documents</a></h3>
        <p>The cheapest documentation you'll ever write is already in your workflow.</p>
        <p class="meta"><time datetime="2026-11-06">6 Nov 2026</time></p>
      </li>
      <li class="card">
        <div class="thumb" aria-hidden="true">λ</div>
        <p class="meta"><span class="cat">Languages</span> · 12 min</p>
        <h3><a href="/guides/types-as-tests">Types Are the Tests You Don't Have to Run</a></h3>
        <p>Making illegal states unrepresentable, with examples in TypeScript and Rust.</p>
        <p class="meta"><time datetime="2026-10-30">30 Oct 2026</time></p>
      </li>
      <li class="card">
        <div class="thumb" aria-hidden="true">⌘</div>
        <p class="meta"><span class="cat">Career</span> · 7 min</p>
        <h3><a href="/essays/staff-engineer-writing">The Staff Engineer's Real Job Is Writing</a></h3>
        <p>Influence at scale happens in documents, not in pull requests.</p>
        <p class="meta"><time datetime="2026-10-23">23 Oct 2026</time></p>
      </li>
    </ul>
  </section>
</main>

<footer class="footer">
  <div class="wrap">
    <nav class="topics" aria-label="Topics">
      <a href="/t/architecture">Architecture</a><a href="/t/testing">Testing</a>
      <a href="/t/performance">Performance</a><a href="/t/distributed-systems">Distributed systems</a>
      <a href="/t/languages">Languages</a><a href="/t/career">Career</a>
    </nav>
    <form class="signup" action="/subscribe" method="post">
      <label for="email" class="visually-hidden" hidden>Email</label>
      <input id="email" type="email" name="email" placeholder="you@example.com" required aria-label="Email address">
      <button type="submit">Subscribe</button>
    </form>
    <p style="margin-top:2rem">© 2026 Signal &amp; Noise · <a href="/rss.xml">RSS</a></p>
  </div>
</footer>

</body>
</html>
```

## Variations if you want a different feel

- **Brutalist / terminal.** Use monospace everywhere, put 1px borders around every card, and drop the images. This suits a personal blog with a strong voice.
- **Index-first.** Swap the card grid for a dense, numbered list with a date column on the left and the title on the right, like a table of contents. This suits prolific writers with short posts.
- **Featured plus sidebar.** Put a "Start here" list of three evergreen posts next to the featured article. This is useful if new readers arrive mostly from search.

## Next steps

1. Replace the placeholder name, posts and image with your real content. The six recent posts would normally come from your generator's collection, for example `posts | sort(date) | slice(1, 7)` with the newest post taken out as the featured one.
2. Choose the fonts. If you use self-hosted variable fonts, preload them and set `font-display: swap`.
3. Run Lighthouse and an accessibility checker such as axe. The design aims for WCAG AA contrast in both colour schemes, but check it again after you change any colour.

If you tell me which stack you're on (Astro, Hugo, Eleventy, Next.js, Ghost…), I can turn this into real templates with the data wired up.

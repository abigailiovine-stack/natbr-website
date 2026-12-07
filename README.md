# natbr.org — National Alliance for Traditional Birth Rights

The website for NATBR, the advocacy group I founded to protect the right of families to choose traditional midwives and of traditional midwives to serve them.

**Live site:** https://natbr.org

**Who it's for:** families, traditional midwives, birth workers, journalists and lawmakers.

## What's here
- `pages/` the page code for the live site: About, Change, Issues, Maternal Health, Research, Legal Watch, Heritage, Licensing History, Agenda 27 and the legislators list, Safe Harbor Campaign, Events, Donate and donation tracker, Advocacy Channel, Shop
- `staging/` newer versions being tested before they go live
- `mockups/` home page and Heritage page redesigns (desktop and phone)
- `infographic/` maternal health infographic (HTML template, PNG, PDF)
- `docs/` policy writing: model act appendix, NJ A5404 amendment, Florida amendment, briefing packet
- `video/` a 60-second advocacy video with its sources and a contact sheet
- `screenshots/` desktop (1280 px) and phone (485 px) captures
- `tools/` small Python scripts used to generate pages

## Screenshots
| Research | Legal Watch | Safe Harbor |
|---|---|---|
| ![](screenshots/research-v2_1280.png) | ![](screenshots/legal-watch-v2_1280.png) | ![](screenshots/safe-harbor-campaign-v2_1280.png) |

![Home mockup](mockups/home/natbr_home_mockup_desktop.png)

## Tech
- Squarespace site with custom HTML/CSS code blocks (each file in `pages/` is one page's code)
- Hand-checked sources: every number on the site links to a published report, statute or study
- Python generators for repeated page sections, Playwright screenshots for desktop and phone checks

## How it was built
I wrote the message and decided every page. Grok Bot AI assistants researched bills and studies, drafted the HTML and CSS, took desktop and phone screenshots to check layout, and I approved each change before it went live.

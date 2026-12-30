# SEO · 3.16

[Routes and priorities](CORE.md)

### Step 6. Search and AI systems

1. **Title and H1** say the same thing and contain the main query in a natural phrase. Use plain words, and say enough to show what is inside without piling up details.
2. **Description** in one or two sentences: the situation and the answer. It claims no more than the text does.
3. **Address** is short and made of words from the topic. After publication it changes only with a redirect.
4. **Links from the article** lead to related pages and, in product mode, to the service. The link text says what will open.
5. **Links to the article:** for one to three published pages, write a finished sentence with the link and name the place. If you have no list of pages, write "not selected".
6. **Images** follow [Images and screenshots](IMAGES.md): cover, file name, alt, caption, rights. Personal data is hidden.
7. **Structured data** follows the section below and is built from the final text.
8. **Link preview** has its own title, description and image, as [Link previews](#link-previews) describes.
9. **Languages:** each language has its own address, full text and mutual hreflang links. One page uses one language, menu included. Don't redirect people by country or browser. Give links to the other versions.

## Structured data

It describes the page for a search engine and can produce a richer result. It doesn't raise rankings or guarantee a citation in an AI answer. An important fact appears in the text first and in the markup second. Use JSON-LD, present in the source HTML.

| Page | Type | What to fill in |
|---|---|---|
| Home | Organization, WebSite | name, url, logo, description, sameAs |
| Any inner page | BreadcrumbList | position, name, item |
| Article | Article or BlogPosting | headline, description, image, author, datePublished, dateModified, publisher, inLanguage, citation |
| Author page | ProfilePage, Person | name, image, description, sameAs, jobTitle |
| Visible FAQ | FAQPage together with Article | The question and full answer as on the page. This is for accurate description: Google no longer shows the block in results |
| Service | SoftwareApplication or WebApplication | name, applicationCategory, operatingSystem, offers |
| Product | Product, Offer | name, image, price, priceCurrency, availability |
| Local business | LocalBusiness | name, address, telephone, openingHours, geo |
| Video as the main content | VideoObject | name, thumbnailUrl, uploadDate, description |
| A question answered by users | QAPage | Not suitable for your own FAQ |

Don't use HowTo.

1. Mark up only what is visible. Texts, prices, dates and authors match the page.
2. Author: a Person with a name and page, or an Organization if the editorial team signs. Don't put a job title in name.
3. The company is described once, and other blocks refer to its `@id`.
4. dateModified changes only together with the content.
5. Ratings and reviews are real and visible. Don't import ratings from elsewhere.
6. Remove an unknown field and add it to the list of gaps. Finished markup has no placeholders or invented addresses.
7. Each language has its own markup.

Template for the developer. Replace the brackets with data and remove what you don't need:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://[site]/#organization",
      "name": "[service]",
      "url": "https://[site]/",
      "logo": "[logo address]"
    },
    {
      "@type": "Article",
      "@id": "[article address]#article",
      "mainEntityOfPage": "[article address]",
      "headline": "[H1]",
      "description": "[description]",
      "image": "[image address]",
      "inLanguage": "[language code]",
      "datePublished": "[date, time and time zone]",
      "dateModified": "[date, time and time zone]",
      "author": { "@type": "Person", "name": "[name]", "url": "[author page]" },
      "publisher": { "@id": "https://[site]/#organization" },
      "citation": [{ "@type": "CreativeWork", "name": "[document]", "url": "[link]" }]
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "[section]", "item": "[section address]" },
        { "@type": "ListItem", "position": 2, "name": "[H1]", "item": "[article address]" }
      ]
    },
    {
      "@type": "FAQPage",
      "mainEntity": [
        { "@type": "Question", "name": "[question]", "acceptedAnswer": { "@type": "Answer", "text": "[answer]" } }
      ]
    }
  ]
}
```

**Check.** Record the results separately: JSON syntax, match with the text, [Schema.org validator](https://validator.schema.org/), [Google test](https://search.google.com/test/rich-results). Mark what you couldn't reach as "not checked".

## Link previews

When someone sends a link in a messenger or on a social network, the app reads the tags in the page's `<head>` and builds a card. The site's code is responsible for them: the template fills them in on every public page and in every language. An author shouldn't have to remember.

```html
<meta property="og:type" content="article">
<meta property="og:site_name" content="[site name]">
<meta property="og:title" content="[page title without the site name]">
<meta property="og:description" content="[the situation and the answer]">
<meta property="og:url" content="[canonical address]">
<meta property="og:locale" content="[language and country, such as es_MX]">
<meta property="og:image" content="https://[site]/[image].jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="[what the image shows]">
<meta name="twitter:card" content="summary_large_image">
```

Use `article` for an article and `website` for other pages. X takes the title, description and image from the Open Graph tags, so `twitter:card` is the only separate tag it needs.

**What the code does**

1. The tags are in the source HTML, inside `<head>` and before large scripts and styles. Don't count on scripts that add them later: Apple's Messages doesn't run them. WhatsApp needs the whole `<head>` within the first 300 KB.
2. Values come from the page's own data and in its language. Quotes and special characters are escaped.
3. `og:url` equals the canonical address, with no tracking parameters. The addresses of the page and the image are full, with `https://`.
4. A page without its own image gets the site's default one. An empty tag never reaches the page. An article has its own image.
5. A page behind a sign-in or a private link shows only the site name, a general title and the default image. The card is visible to everyone in the chat, so it holds no names, amounts or document titles.
6. When the image changes, its address changes too. Apps keep the old file by its address.
7. The firewall, CDN and robots.txt let in the programs that build cards, for the page and for the image: `facebookexternalhit`, `WhatsApp`, `TelegramBot`, `Twitterbot`, `LinkedInBot`.

**The image**

- One file per page, 1200 × 630 px, JPG or PNG, under 600 KB. That fits the published limits of Facebook, LinkedIn, X, WhatsApp and Apple's Messages. SVG doesn't work on X.
- Cut it from the [cover](IMAGES.md#search-and-ai-answers) and look at the result.
- Some cards show a small square instead of the wide image. Keep the main subject and any words in the central square. A second square `og:image` doesn't solve this: you can't tell an app which one to take.

**The words.** Put the point first: apps cut long lines. For WhatsApp, two lines of title and about 80 characters of description are enough.

**Check**

1. Run the [page check](../tools/README.md#check-of-a-published-page) on one page of each type in each language.
2. After publication, look at the live link:

| Where | How |
|---|---|
| WhatsApp | Paste the link into a message and wait 10 seconds. You don't have to send it |
| Telegram | Paste the link into Saved Messages. If the card is old, send the link to [@WebpageBot](https://t.me/WebpageBot) |
| LinkedIn | [Post Inspector](https://www.linkedin.com/post-inspector/), which also refreshes the card |
| Facebook | [Sharing Debugger](https://developers.facebook.com/tools/debug/), which also refreshes the card |
| X | Paste the link into a new post without publishing it |

3. A model without access to these apps checks the tags and the image, writes "Live cards: not checked" and gives the owner the links to look at. Correct tags don't guarantee a card: each app decides for itself.

## Site setup

Once, and after major changes. Don't present a check of a mockup as a check of the live site.

**Access**

- [ ] Response 200, the page is open to indexing, the canonical is correct
- [ ] Text, prices and links are in the source HTML without scripts
- [ ] robots.txt admits search crawlers: Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot
- [ ] The owner has decided separately about [AI training](#ai-training-in-robotstxt): GPTBot, ClaudeBot and Google-Extended
- [ ] The CDN and security layer don't block permitted crawlers
- [ ] There is a sitemap, and languages have mutual hreflang links
- [ ] Search Console and Bing Webmaster Tools are connected, plus local tools in your markets: Seznam for Czechia, Naver Search Advisor for Korea, Yandex Webmaster for Russia. Their crawlers are admitted in robots.txt. In Search Console, the site is included in generative AI features

**Trust**

- [ ] The service is described the same way on the site and in its profiles
- [ ] There are pages about the company, the authors and how articles are checked

**Article template**

- [ ] The article and FAQ are inside `<article>`, there is one `<h1>`, and sections have anchors
- [ ] A long article has a table of contents
- [ ] The FAQ is open or folded with `<details>`, and its text is in the HTML
- [ ] Nothing shifts on a phone, and tables are readable
- [ ] Images are `<img>` with `src`, `width`, `height` and `alt`. Those below the first screen load lazily, the cover doesn't
- [ ] A large screenshot opens at full size
- [ ] The template sets the tags for [link previews](#link-previews) on every public page and in every language, and the live card was checked

**Path for an AI agent**

- [ ] Buttons and links are `<button>` and `<a>`, and fields have a `<label>`
- [ ] Price and limitations are available without signing in

### AI training in robots.txt

Search crawlers and training are separate choices. Show the owner the price of each ban and let them decide.

| Line in robots.txt | What a ban changes | The price |
|---|---|---|
| `GPTBot`, `ClaudeBot` | OpenAI and Anthropic don't collect the pages for training | Search in ChatGPT and Claude uses other crawlers, so it stays |
| `Google-Extended` | Google doesn't use the pages to train Gemini | The Gemini app may not use the site as a source and send people to it. Google Search, with its AI answers, isn't affected |
| `__usage_ai-training` | One shared "no training" for several companies | Google plans to read it as a ban on `Google-Extended`, so the price is the same |

- If reach matters most, leave `Google-Extended` open and don't add the shared ban. Training then stays allowed too: Google has no separate switch for the two.
- The shared line is written as a group: `User-Agent: __usage_ai-training`, then `Disallow: /`. It is a draft. On 30 December 2026 Anthropic had started to follow it, and Google, Microsoft and OpenAI had promised to.
- A rule that names `ClaudeBot` or `Google-Extended` is stronger than the shared one. Look for old rules before adding it.

## Optional formats

None of these is required for a page to be found or cited. Add one only if its condition is met, and only after the site setup above.

| Format | When to add it |
|---|---|
| Markdown copy of an article | Developers read the site, or the platform does it with one switch |
| Standard.site records for Bluesky | The site has an active Bluesky account |
| `fediverse:creator` for Mastodon | The author has an account on Mastodon or a compatible network |

Don't add llms.txt specially, and don't look for "markup for AI": Google says there is none for its search. An existing llms.txt does no harm if it is kept up to date.

**Markdown copy.** The article's full text at its own address plus `.md`. Some crawlers and coding assistants read it. Assistants that answer people mostly open the ordinary page, and tests found no clear gain, so the HTML comes first.

1. Build the copy from the same source as the page. The text, prices and dates are the same.
2. Link to it from `<head>`: `<link rel="alternate" type="text/markdown" href="[article address].md">`.
3. Send it as `text/markdown; charset=utf-8` with the header `Link: <[article address]>; rel="canonical"`, so search engines treat the HTML page as the main one.
4. If the page's own address also answers `Accept: text/markdown`, add `Vary: Accept` and check that a browser still gets HTML through the cache.
5. Never replace the HTML with Markdown for crawlers.

**Bluesky.** A link to the article gets a larger card with the publication and the author.

1. In the site's Bluesky account, create one `site.standard.publication` record for the site and one `site.standard.document` record for each article. [Standard.site](https://standard.site/) lists the fields. Plugins and command line tools can do it.
2. The address `/.well-known/site.standard.publication` returns the address of the publication record as plain text.
3. The article's `<head>` has both links, and the publication's home page has the second one:

```html
<link rel="site.standard.document" href="at://[account id]/site.standard.document/[record]">
<link rel="site.standard.publication" href="at://[account id]/site.standard.publication/[record]">
```

4. Paste the article's link into a new Bluesky post and look at the card. You don't have to publish it.

**Mastodon.** The card gets a link to the author's profile.

1. Add `<meta name="fediverse:creator" content="@[name]@[server]">` to that author's articles. Write the handle, not the profile's address.
2. The author opens Preferences → Public profile → Verification and adds the site to "Websites allowed to credit you". Without this the tag does nothing.

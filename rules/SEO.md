# SEO · 3.7

[Routes and priorities](CORE.md)

### Step 6. Search and AI systems

1. **Title and H1** say the same thing and contain the main query in a natural phrase.
2. **Description** in one or two sentences: the situation and the answer. It claims no more than the text does.
3. **Address** is short and made of words from the topic. After publication it changes only with a redirect.
4. **Links from the article** lead to related pages and, in product mode, to the service. The link text says what will open.
5. **Links to the article:** for one to three published pages, write a finished sentence with the link and name the place. If you have no list of pages, write "not selected".
6. **Images** follow [Images and screenshots](IMAGES.md): cover, file name, alt, caption, rights. Personal data is hidden.
7. **Structured data** follows the section below and is built from the final text.
8. **Languages:** each language has its own address, full text and mutual hreflang links. One page uses one language, menu included. Don't redirect people by country or browser. Give links to the other versions.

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

## Site setup

Once, and after major changes. Don't present a check of a mockup as a check of the live site.

**Access**

- [ ] Response 200, the page is open to indexing, the canonical is correct
- [ ] Text, prices and links are in the source HTML without scripts
- [ ] robots.txt admits search crawlers: Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot
- [ ] The owner has decided separately whether to admit GPTBot, ClaudeBot and Google-Extended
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
- [ ] Open Graph: og:title, og:description, og:image, og:url

**Path for an AI agent**

- [ ] Buttons and links are `<button>` and `<a>`, and fields have a `<label>`
- [ ] Price and limitations are available without signing in

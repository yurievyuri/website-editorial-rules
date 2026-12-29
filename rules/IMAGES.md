# Images and screenshots · 3.4

[Routes and priorities](CORE.md)

An image belongs where it shows something words explain badly. Every article has a cover. Images inside the text are added when they do a job, with no set number. Everything important in an image is also in the text.

### When an image is needed

| What the reader needs | What to use |
|---|---|
| Find a button or setting on a busy screen | A screenshot with one mark |
| Know whether it worked | A screenshot of the result |
| See how a process runs or parts connect | A diagram |
| Compare changes or sizes | A chart, with the numbers in the text or a table next to it |
| Recognize an object, a place or a person | A real photo |
| Compare conditions, prices, options | A table in text, not an image |

Test: cover the image. If the reader loses nothing, remove it. Don't put stock photos of smiling people or "mood" pictures inside an article.

### Where to place it

1. The answer first, then the image. It doesn't push the opening answer down.
2. The image comes right after the sentence or step it explains. One image, one point.
3. The text before it says what to look at: "The switch is at the bottom of the screen."
4. Images stand in the same column as the text. Don't alternate them left and right.
5. The caption adds a conclusion, a date or a source. It doesn't repeat the heading.

### Screenshots

1. **Not for every step.** Take one when the place is hard to find, the result is easy to confuse, or the reader sees the program for the first time. "Press Save" needs no picture.
2. **Keep the landmarks.** Show the whole window when the reader first meets a screen. After that you may crop, as long as it stays clear where the detail is.
3. **One mark per image:** a frame, an arrow or a number. Write the explanation in the text, not on the image.
4. **Readable on a phone.** Check at a width of about 360 px. If the words can't be read, crop the image or let the reader open it at full size.
5. **Personal data** is replaced with invented data or covered with a solid fill. Blurring can be reversed.
6. **The real interface.** Don't draw or complete a screen with AI. Record the date and version, and compare the screenshot with the service after the interface changes.
7. **The language of the screenshot matches the article.** If the interface isn't translated, translate the button names in the text.
8. **Code, commands and tables** are published as text, not as a screenshot.

### Search and AI answers

| Goal | What to do |
|---|---|
| SEO | An ordinary `img` element with the address in `src`, not a CSS background. A short file name made of words. The alt text says what is visible and why it is here, without a list of keywords |
| Google Discover | A cover at least 1200 px wide, 16:9, with `max-image-preview:large` |
| Cover | The same image in `og:image` and in the `image` field of the markup. It fits the topic of the article and isn't a logo or a block of large text |
| AEO | The full answer is in the text next to the image. The conclusion and numbers of a chart are written in words too |
| GEO | Facts from the image are repeated in a paragraph, list or table. Don't rely on alt text, a caption or words inside the image |
| Speed | `width` and `height` are set and the file is compressed. Images below the first screen use `loading="lazy"`, the cover doesn't |
| Languages | The alt text, caption and file name are translated |

A purely decorative image has an empty alt: `alt=""`.

### Rights and AI images

- For each image, record the author, the source and the right to use it.
- A diagram or drawing may be made with AI if the facts in it are checked.
- A realistic AI image of people, places, events or a product carries a visible label. In the EU the law requires this when the image could be taken for a real one.
- Such an image proves nothing: not a client's result, not a review, not how the service looks.

### Image check

Use it to answer the image part of [Q12](QUALITY-GATE.md).

1. Each image inside the text helps the reader understand, find or compare.
2. Without images, the article keeps every fact and step.
3. On a phone everything is readable, and the opening answer comes before the image.
4. Screenshots show no personal data, and their interface and language are current.
5. The alt text, rights and cover are in place, and realistic AI images are labeled.

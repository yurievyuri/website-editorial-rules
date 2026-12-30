# Images and screenshots · 3.13

[Routes and priorities](CORE.md)

An image belongs where it shows something words explain badly. Every article has a cover. Images inside the text are added when they do a job, with no set number. Everything important in an image is also in the text.

### When an image is needed

| What the reader needs | What to use |
|---|---|
| Find a button or setting on a busy screen | A screenshot with that place [marked](#marks-on-a-screenshot) |
| Know whether it worked | A screenshot of the result |
| See how a process runs or parts connect | A diagram |
| Compare changes or sizes | A chart, with the numbers in the text or a table next to it |
| Recognize an object, a place or a person | A real photo |
| See the situation or the idea of the article, as on a cover | An [illustration](ILLUSTRATIONS.md) in the style of the site |
| Compare conditions, prices, options | A table in text, not an image |

Test for images inside the text: hide the image. If the reader loses nothing, remove it. The cover stays: check that it tells the topic at the size of a preview. Don't put stock photos of smiling people or "mood" pictures inside an article.

### Where to place it

1. The answer first, then the image. It doesn't push the opening answer down.
2. The image comes right after the sentence or step it explains. One image, one point.
3. The text before it says what to look at: "The switch is at the bottom of the screen."
4. Images stand in the same column as the text. Don't alternate them left and right.
5. The caption adds a conclusion, a date or a source. It doesn't repeat the heading.

### Screenshots

1. **Not for every step.** Take one when the place is hard to find, the result is easy to confuse, or the reader sees the program for the first time. "Press Save" needs no picture.
2. **Keep the landmarks.** Show the whole window when the reader first meets a screen. After that you may crop, as long as it stays clear where the detail is.
3. **Mark the part the text is about,** so the reader doesn't have to search the screen. See [Marks on a screenshot](#marks-on-a-screenshot). Leave the marks out only when the whole screen is the point, such as a finished result.
4. **Readable on a phone.** Check at a width of about 360 px. If the words can't be read, crop the image or let the reader open it at full size.
5. **Personal data** is replaced with invented data, best of all before you take the screenshot, or covered with a solid fill. Blurring can be reversed, and a rectangle on its own layer can be moved away: save a flat image, open it again and look.
6. **The real interface.** Don't draw or complete a screen with AI. Record the date and version, and compare the screenshot with the service after the interface changes.
7. **The language of the screenshot matches the article.** If the interface isn't translated, translate the button names in the text.
8. **Code, commands and tables** are published as text, not as a screenshot.

### Marks on a screenshot

| What to show | Which mark |
|---|---|
| A button, field or area | A frame around it |
| A small icon or switch | An arrow that points at it |
| Several parts, or an order of actions | Numbers 1, 2, 3, with the same numbers in the text |

1. **Mark only what the text names.** Up to three marks on one image. If you need more, crop the image or split it in two.
2. **Don't cover the element or its label.** Leave a small gap between the frame and the button.
3. **One style for the whole site:** the same color, line and shape. The color stands out from the interface, and the mark is still visible at a width of 360 px. If the color gets lost, add a light or dark outline.
4. **The text works without the picture.** Give the name of the element as it appears on the screen, and its place. The alt text names the marked element too.
5. **The explanation stays in the text.** On the image it can't be translated, found by search or read aloud.
6. **Keep a copy without marks and without personal data.** You will need it for other languages and after the interface changes. A copy with real data never goes into the folder with images.
7. **Mark only what is on the screen at the same time.** If a step opens a window over the button, take a second screenshot and go on with the numbers there.

| Weak | Good |
|---|---|
| Open the export settings, as shown in the screenshot. | Press **Export** in the top right corner (1), then choose the period (2). The screenshot has a frame around each, with the same numbers. |

### Search and AI answers

| Goal | What to do |
|---|---|
| SEO | An ordinary `img` element with the address in `src`, not a CSS background. A short file name made of words. The alt text says what is visible and why it is here, without a list of keywords |
| Google Discover | A cover at least 1200 px wide, 16:9, with `max-image-preview:large` |
| Cover | The same picture in the `image` field of the markup and, cut to 1200 × 630, in `og:image`. See [Link previews](SEO.md#link-previews). It fits the topic of the article and isn't a logo or a block of large text |
| AEO | The full answer is in the text next to the image. The conclusion and numbers of a chart are written in words too |
| GEO | Facts from the image are repeated in a paragraph, list or table. Don't rely on alt text, a caption or words inside the image |
| Speed | `width` and `height` are set and the file is compressed. Images below the first screen use `loading="lazy"`, the cover doesn't |
| Languages | The alt text, caption and file name are translated |

A purely decorative image has an empty alt: `alt=""`.

### Rights and AI images

- For each image, record the author, the source and the right to use it. Reworking someone else's photo doesn't replace that right: see [Source photos](ILLUSTRATIONS.md#source-photos).
- A diagram or drawing may be made with AI if the facts in it are checked.
- A realistic AI image of people, places, events or a product carries a visible label. That is our rule for every country. In the EU the law requires it for deepfakes: images that resemble existing people, places, objects or events and could pass for real.
- Such an image proves nothing: not a client's result, not a review, not how the service looks.

### Image check

Use it to answer the image part of [Q12](QUALITY-GATE.md).

1. Each image inside the text helps the reader understand, find or compare.
2. Without images, the article keeps every fact and step.
3. On a phone everything is readable, and the opening answer comes before the image.
4. On screenshots, the parts the text names are marked, unless the whole screen is the point, and nothing important is covered. There is no personal data, and the interface and language are current.
5. The alt text, rights and cover are in place, and realistic AI images are labeled.
6. Each cover or drawing you made passed the [illustration check](ILLUSTRATIONS.md#illustration-check).
7. If a file was replaced under the same address, it was checked again.

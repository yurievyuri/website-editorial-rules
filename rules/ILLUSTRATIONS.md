# Illustrations · 3.16

[Routes and priorities](CORE.md)

How to make a cover or a drawing for an article: from its meaning, from sources you may use, and in one style across the site. Whether an image is needed, and where it goes, is decided in [Images and screenshots](IMAGES.md).

**Order:** style → idea → way of making it → sources → image → check → record.

### Agree on the style once

1. Look for `illustration-style.md` in the project. If the owner has approved a style there, use it and don't ask again.
2. If there is none, look at the site first: colors, fonts, images already published. Choose one [scene](#find-the-idea-in-the-article) from a real article and see which [ways of making it](#choose-how-to-make-it) you have. Then make **three different styles of that scene**, one picture for each. There are no approved references yet, so the written requests differ in more than the technique: change the light, the palette or the framing too. Shrink the three to 360 px. If two look alike there, replace one.
3. Show them as pictures, not as descriptions. For each, say what it suits, what it does badly and what it takes to repeat it. Recommend one. If you can't make pictures, hand over three written requests marked "not made yet".
4. The owner chooses. Change what they ask for, one thing at a time.
5. Before you fix the style, try it on three subjects from the site's other articles: an object, a person doing something, an abstract idea. A style that works for only one of them will break in the next article.
6. Record the approved style in the [style file](#style-file) and save the approved pictures as references.

**The rules hold the principles, the project holds the details.** The style file doesn't have to be perfect on the first day. When the owner corrects a picture, make the correction a line in the style file, so the same mistake doesn't come back in the next article.

Until the owner chooses, go on with the text, but don't publish trial images. Only the owner changes an approved style. If they do, keep the old version in the file and list the articles that still use it.

### Style file

One file for the project, `illustration-style.md`, with the reference pictures in a folder next to it. Link to it from the [project card](CORE.md#step-0-project-card).

| Field | What to record |
|---|---|
| Approval | Who approved it, the date, the version |
| Style in one sentence | What makes these pictures recognizable |
| Technique | Flat shapes, ink line, paper cut, photo collage |
| Colors | Exact values for background, main shapes and accent, and what the accent means. It means the same in every picture |
| Line and texture | Thickness, edges, shadows, grain |
| Composition | Distance to the subject, empty space, angle, sizes for the cover and for the text |
| People | How faces, hands, age and skin are drawn, or "no people" |
| Never | What must not appear |
| Style text | One paragraph for the image generator. It goes into every request word for word |
| References | Three to five approved pictures: an object, a person, an idea |
| Tool | Generator, model, settings and the date, or the code with the parts every picture shares |

Under it, keep a list of images:

| Image | Article | Idea | Request or code file | Sources and licenses | Tool and date | Approved by |
|---|---|---|---|---|---|---|
| [file] | [address] | [one sentence] | [file] | [link, author, license, date opened] | [tool, date] | [who, date] |

### Find the idea in the article

1. Finish this sentence from the text: "After looking at this picture, the reader understands that…"
2. Write down three scenes that show it. Take the moment from the article's story, where the problem or the change is visible.
3. Choose the one that fits only this article. Drop light bulbs, handshakes, robots, glowing brains and people smiling at a laptop.
4. Test the finished picture on someone who hasn't read the article. Ask what it is about. If the answer would fit any article on the site, look for another scene.

| Article | Weak | Good |
|---|---|---|
| A client forgot the appointment | A calendar with a bell | An empty chair under a lamp, the clock showing ten past |

### Choose how to make it

**Vector drawings are for the interface, images are for articles.** Flat vector scenes suit buttons, empty screens, first steps in the service and feature blocks. A cover or a scene in an article is an image with light, depth and texture: a photo reworked into the site's style, a collage or a painted picture. In an article, use vector only for diagrams, charts and marks on screenshots. If the owner has approved another choice in the style file, follow the style file.

| What you need | How to make it |
|---|---|
| A diagram, a chart, exact words or numbers | Code: SVG or HTML. Every number comes from the [claim register](FACT-CHECK.md) |
| A cover or a scene in an article | A [source photo](#source-photos) you may rework, brought into the site's style, or an image generator |
| A symbol or a small scene for the interface | Vector, in code or from a ready set |
| People, animals, hands, complex objects in vector | Artwork by an illustrator with a license that allows changes, or an image generator, such as ChatGPT. Draw them in code only with a tested drawing method: approved examples to compare with and a check of every part up close |
| A real product, place, person or event | A real photo. Don't generate it |
| The service's screen | A [screenshot](IMAGES.md#screenshots) |

A ready drawing skill can give you such a method. For example, the [illustration skills by Meng To](https://github.com/MengTo/Skills/tree/main/agent-skills/illustration) (MIT, opened 29 December 2026) hold 14 vector styles with sample pictures. Read a skill and its scripts before you run them, and choose one style for the whole site.

Several ready drawings go into one picture only if they come from one set, with the same line and colors. Add your own part that carries the idea, so the picture doesn't look like every other site that uses the set.

If you have neither a suitable photo nor an image generator, give the owner a package: the finished request, the reference files in order, the size and the file name. Say that the image isn't made yet.

### Ready sets

Licenses opened on 29 December 2026. Open the license page again on the day you download, because terms change.

**For the interface: vector drawings**

| Set | What is in it | License |
|---|---|---|
| [Open Doodles](https://www.opendoodles.com/about) | People in black ink with one accent color | CC0 |
| [Open Peeps](https://www.openpeeps.com/) | Hand-drawn people you put together from hair, faces and bodies | CC0 |
| [Humaaans](https://pablostanley.gumroad.com/l/humaaans) | Flat people with changeable poses and clothes | CC0 |
| [Transhumans](https://www.transhumans.xyz/) | Science fiction characters | CC0 |
| [IRA Design](https://iradesign.io/license) | Characters, objects and backgrounds in outline and gradients | MIT |
| [unDraw](https://undraw.co/license) | Flat scenes on many topics | Its own: free for business, no credit. No packs, no use in AI development, no search or download by a program without consent |
| [DrawKit](https://www.drawkit.com/license) | Illustrations and icons | Its own: business use allowed, a fee may apply, no credit. No passing the files on, no templates or goods with copies, no AI training |
| [Blush](https://blush.design/license) | Drawings by different artists | Its own: free for business, no credit. No resale, no sharing of the files, no merchandise |

**For articles: material for a collage or a reworked picture**

| Collection | What is in it | License |
|---|---|---|
| [The Met](https://www.metmuseum.org/hubs/open-access) | Over 492,000 images of artworks | CC0 for works marked as open access |
| [Smithsonian](https://www.si.edu/openaccess/faq) | Millions of items: science, technology, nature, history | CC0 only where the item says so |
| [Art Institute of Chicago](https://www.artic.edu/open-access/open-access-images) | Over 50,000 images of artworks | CC0 only where the item says so |
| [National Gallery of Art](https://www.nga.gov/artworks/free-images-and-open-access) | Over 60,000 images | Free for any use where the page of the work offers an open access image |

Photos of today's life come from the sites in [Source photos](#source-photos).

1. If you use a set, keep to one for the site and write it into the style file, with the license and the date.
2. **Read the terms of access before you search.** If a site forbids programs, use its official API or ask the owner to choose and download the file. This also covers Unsplash, Pexels and Pixabay.
3. Don't put the files of a set into a public repository or a template unless the license is CC0 or MIT. With MIT, keep the license text next to them.
4. **"Free" on the page isn't a license.** Fresh Folk, for example, is free, but its [license](https://fresh-folk.com/), CC BY-NC-ND 4.0, forbids commercial use and publishing a changed version.

### Source photos

Changing a photo beyond recognition doesn't give you the right to use it. The right comes from the license or from the person who holds the rights, before you start.

| Source | May you rework it? |
|---|---|
| The owner's photo | Yes, if the owner holds the rights. A photo by a hired photographer may still belong to the photographer. If people can be recognized, get their consent |
| Public domain, CC0 | Yes. Check people, brands and artworks in the picture |
| CC BY | Yes. Give the author, the source, a link to the license with its version, any notice that came with the photo, and say what you changed |
| CC BY-SA | Yes, with the same credit as CC BY. Your picture, not the whole article, is then published under the same or a compatible license |
| Unsplash, Pexels, Pixabay | Yes, under the site's terms on the day you download it. They don't promise the consent of people or brands in the picture. Don't use a photo with a visible brand to promote a service |
| License with ND | No: a changed version can't be published |
| License with NC | No, for a site that promotes a service |
| Image search, social networks, other people's articles, an unknown author | No. Find the original and its license, or get written permission from the person who holds the rights |

1. Open the page of the photo itself. A search engine for free images doesn't guarantee the license.
2. Record the address, author, license and date **before** you rework the photo.
3. **Before you give any file to an outside image generator,** check that you may pass it to that service: a photo, a drawing by a contractor, a screenshot, a reference picture. The same goes for unpublished details in the request. Approval of a style isn't permission to upload. If it isn't clear, describe the picture in words instead.
4. Rework a photo to fit the style, not to hide where it came from. Keep the credit the license asks for.
5. **Any photo may teach you facts:** how a rowing machine is built, what a street in Lisbon looks like. Look at several, write down the facts in words, and draw your own scene. Don't upload the photo, and don't repeat its composition, angle or light.
6. Don't ask for the style of a named artist, studio or brand. Describe the technique.

### Make the image

1. **Save the request before you run it.** Order: the style text word for word, the scene, the composition, what must not appear.
2. **Attach the approved reference pictures** you may upload and say what each one is for: "Images 1 and 2 show the style. Don't copy their objects." Words alone may not hold a style from one article to the next.
3. **No words inside a generated picture.** One picture then serves every language. If words are needed, set them as text on the page or in code.
4. Once the style is approved, make two to four versions, compare them and choose. Then change one thing at a time, and repeat what must stay.
5. After three failed rounds, change the scene or the way of making it, not the adjectives.
6. Don't build a new picture on the last one from article to article. Start from the approved references each time, or small deviations add up.
7. If the picture is drawn in code, keep colors, line widths and repeated objects in one shared file. A new picture then changes only the scene.

### Illustration check

A picture for choosing a style may be shown with open points. A picture for publication passes all of them. Look at the file that will be on the page, not at the original.

1. The picture shows the idea of this article, and a test reader named it. If nobody was free to look, write "self-check" and say so at handover. This point alone doesn't stop publication.
2. Placed next to the references, it looks like part of the same set: technique, colors, line, people.
3. People and objects look drawn by a skilled hand. If a figure is stiff or a thing is hard to recognize, change the way of making it. A good idea doesn't excuse a weak drawing. Hands, faces, objects, clocks and devices are correct. There are no stray letters or logos.
   - The sizes and parts of real things are plausible. If the picture shows how something works or grows, compare it with a reliable description or photo.
   - Look at hands, faces and feet at three times the size or more. The thumb is on the correct side, and every hand leads back to a shoulder.
   - A standing foot touches the ground, and a sitting person's weight rests on something.
   - Two outlines either overlap clearly or stand clearly apart.
4. It reads at a width of 360 px and survives the crop for a social preview. Make the crop and look: a request to keep things in the center isn't proof. For a post where you upload a square image yourself, make a separate version: a wide scene loses its edges. A [link preview](SEO.md#link-previews) has one image for all apps, so its main subject stays in the central square.
5. Every source has a license that allows this use, and its credit is on the page if required.
6. A picture that could be taken for a real photo carries a [visible label](IMAGES.md#rights-and-ai-images).
7. **The mark inside the file.** Generators may put a note about AI into the file, and saving it in another format or size may remove it. Keep the original and check the file for the page. If the note is gone, use an export that keeps it, or write the IPTC field `DigitalSourceType` into the new file:
   - made by a generator as a whole: `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`
   - an existing photo edited with a generator: `http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`
   - origin unknown: leave the field empty and say so at handover

   The field names the way of making, it doesn't restore the signature. Never copy a signature from another file. If the project requires a valid signature, don't publish a file without one.
8. The row in the list of images is filled in.

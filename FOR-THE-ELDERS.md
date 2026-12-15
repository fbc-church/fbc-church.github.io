# For the elders: open items before launch

Only items that still need an answer are listed here. Items already settled
have been removed.

No website wording was written or "improved". All text is copied from the
current website, the constitution, the Church Covenant, the paper "What is a
Reformed Baptist Fellowship?" and the 1689 Confession. Where something is
missing, the draft site shows a dashed **Still needed** box. Those boxes
disappear on launch day.

## 1. Constitution: errors to correct

The Constitution and Bylaws now appear in full on the website at
`/constitution/`, so visitors can read them without leaving the site. The page
is copied word for word from the church's Word file, so these errors appear on
the page exactly as they appear in the document. Nothing was corrected without
your approval.

| Where | What to check |
| --- | --- |
| Article II | Non-profit status is still marked "(pending approval)" |
| Bylaws 1, Section 4 | "compete and mature"; Hebrews 13:17 is listed twice; "must be at all times be governed" |
| Bylaws 1, Section 4D | Cites "Psalm 153", but there are only 150 psalms |
| Bylaws 2 | "afterword" should be "afterward"; Paragraph C is missing a closing parenthesis |
| Bylaws 3, Section 1 | Cites Colossians 1:8 for Christ as Head, likely 1:18 |
| Bylaws 3, Section 5A | Cites 1 Timothy 3:20, but that chapter ends at verse 16 |
| Bylaws 4, Sections 1 and 2 | Two struck-through bits ("dismission~~s~~", "monies ~~or~~ given") are still in the document. The website shows them struck through |

**Decide:** should the constitution be published on the website at all? If
yes, send a corrected Word file and the caretaker rebuilds the page (see
`tools/README.md`).

## 2. What We Believe

The page now centers on three things, all on our own site:

- **The Five Solas.** The Latin and English names come from the church's own Five Solas graphic, and the paragraph comes from the paper.
- **The 1689 Confession** (`/confession/`). The full text is on our site: all 32 chapters with the Scripture proofs, and every paragraph can be linked (for example `/confession/#chapter-1-1`).
- **The Constitution and the Church Covenant.**

The Founders, Gospel tract, Danvers and Chicago links are now in a small
"Further Reading" list at the bottom of the page.
(The Chicago Statement link was broken; it now points to the Evangelical
Theological Society's archive copy.)

**Decide: the Five Solas pop-ups.** Each sola can be hovered over (or tapped
on a phone) to open a short note in the elders' own words. The wording is kept
in `_data/solas.yml`:

| Sola | Pop-up text |
| --- | --- |
| Sola Scriptura | "Of the five Solas, Sola Scriptura is foundational. All of the other Solas rest on Sola Scriptura." and "Inerrant infallible Scripture breathed out by God is alone the basis for Christian faith and practice." |
| Solus Christus | "We are saved in Christ alone." |
| Sola Gratia | "We are saved by grace alone." |
| Sola Fide | "We are saved through faith alone." |
| Soli Deo Gloria | "We are saved for the glory of God alone." |

The rest of the writing (the reformers, special revelation having ceased) is
not on the site yet. It could become a short "The Five Solas" section on What
We Believe if the elders wish.

**Decide: more quotations from the 1689.** Short quotations, word for word,
each linked to its paragraph, now appear in five places. Keep, move or remove
any of them:

- Sermons page: 22.5 (preaching and hearing the Word), on a dark panel
- Calendar, after Weekly Services: 22.7 (the Lord's Day), on a dark panel
- About Us, Our Staff: 26.8 (elders and deacons)
- About Us, Membership: 26.12 (joining a particular church)
- Church Covenant: 26.6 (walking together)

**Confirm: Bible verse pop-ups (NKJV, from Blue Letter Bible).** Every Bible
reference on every page now shows the verses when someone points at it or
taps it, and opens Blue Letter Bible so the verse can be read in context.
This is Blue Letter Bible's free ScriptTagger. The translation is NKJV, so
visitors don't assume the church is KJV-only. It can be changed in the forms
at any time (Church details and times): NKJV, KJV, LSB, NASB or ESV. Blue
Letter Bible holds the publishers' licenses, so no permission is needed from
us.

Privacy: the pop-ups load from blueletterbible.org only. Our checks found no
cookies set on our site and no advertising or analytics services. Blue Letter
Bible's own privacy policy covers its site.

**Check: two Scripture proofs in 1689 paragraph 5.4.** Both copies we compared
read "Genesis 1:20" and "Psalms 1:21". Psalm 1 has only six verses, and
Genesis 1:20 is about the creation of birds and fish, so these may be errors
for Genesis 50:20 and Psalm 50:21. Please check a printed edition. Until then,
"Psalms 1:21" is left without a pop-up.

**Confirm: the Baptist Catechism** (`/catechism/`). The full catechism is now
on our site, with its Scripture proofs. It opens with the elders' sentence "We
practice the Baptist Catechism, sometimes called Keach's Catechism." It also
has a tile on What We Believe.

- **Which edition?** The site uses the 1695 printing, the earliest surviving edition (114 questions, kept in its original spelling and capitals), which is public domain. A later edition with modern wording ("Keach's Catechism", 118 questions) is also public domain. If the class uses that one, it can be swapped in.
- **Check answer 93.** It reads "The outward in ordinary Means, whereby Christ communicateth to us the Benefits of Redemption". The Westminster Shorter Catechism it follows says "outward **and** ordinary". Please check whether this is a copying error.

**Decide: which wording of the 1689 Confession.** The site uses the original
1689 wording, which is public domain, so it can be published without anyone's
permission. The modern English edition from Founders Ministries is under
copyright, so it can only be linked. To publish that edition on our site,
someone must ask Founders for written permission first. The Home page quote
(1.1) now uses the original wording as well.

## 3. Wording only the elders can supply or confirm

- [ ] **Attendance number.** The "about 35 individuals" sentence has been removed from Church History. Should the site give any number? The draft gives none.
- [ ] **Church history spelling.** It uses both "Ebeneezer" and "Ebenezer". It says the church was incorporated in 1896 but also "In November 1895 a new church…". Confirm both.
- [ ] **What to Expect** is now on the Contact page, in the elders' words, under two headings: "On the Lord's Day" and "What to Wear". Two spellings were corrected: "regulatory principal" became "regulative principle", and "Baptism Catechism" became "Baptist Catechism". Still worth adding if the elders wish: how long the service lasts, children in the service, accessibility, and the Lord's Supper.
- [ ] **Wednesday name.** The site says "Prayer and Bible Study" (7:00pm, with "Potluck meal at 6:00pm" under it). The constitution says "Wednesday evening worship". Which name?
- [ ] **Home button.** Approve "Please visit us" or choose other words (editable in the forms).

## 4. Permissions and approvals

- [ ] **Contact page map.** The Contact page now opens with a map of Freedom with the church pinned, like Grace Road's. Grace Road uses a live Google map, which places Google cookies on visitors' devices. Ours is a still picture made from OpenStreetMap, free to use with the credit shown on the map. It sets no cookies, and the "Get Directions" button opens Google Maps only when someone taps it. Approve?

- [ ] **Full covenant and membership requirements.** OK to publish both? The draft assumes yes.
- [ ] **Photos of people.** Confirm everyone shown is happy to be on the site (the Wednesday meal, the elders). Parents must consent for children, and children are never captioned by name.
- [ ] **Free stock photos** are used where the church has no photo of its own, all free under the Unsplash License: an open Bible (Covenant page), a newborn's hand (Conference page), book pages (Confession page) and church pews (Constitution page). Approve these, or replace any of them with a church photo in the Photos form.
- [ ] **Design.** It follows Apple's simple style, and it was made clearly different from the Behold the Glory Ministries site. Approve or ask for changes. Three details:
  - Dark panels are kept for emphasis, at most one per page: the Home page's "What We Believe", the Five Solas on What We Believe, the 1689 quotes on Sermons and Calendar, and the Scripture verse on the Conference page.
  - The photos move gently as you scroll.
  - On the Conference page, the title sits on a darkened photo. The poster does not move, so it can be read.
- [ ] **Sermon thumbnail.** As soon as the page loads, the visitor's browser asks YouTube for the newest sermon's picture and title. No cookies are set, and the YouTube player itself loads only when someone taps Play. OK?

## 5. People and accounts

- [ ] **Website caretaker and a backup.** We need two names.
- [ ] **Facebook.** Should the site link to a page or a group? The draft links to the page.

## 6. Better files, if they exist

- [ ] **Tom Meyer's photo** is small (564 pixels); a larger one would look sharper.
- [ ] **Logo.** The only copy of the logo on Wix is small (195 pixels). Send a larger or original file if one exists.
- [ ] **New photos** from the shot list: the building in more than one season, the entrance, singing, preaching, the Wednesday meal, conversation after worship, the elders.

## 7. Conference

- [ ] Answer the decisions in `REGISTRATION-PLAN.md`:
  - the address for the Saturday 9am clinic session
  - a capacity limit, if any
  - when registration closes
  - whether to ask how many adults and children are coming
  - who looks after the responses
- [ ] Optional: a photo of each speaker, with their permission.

## 8. Check after launch

- [ ] Confirm that live streams show up in the "latest sermon" player. It shows the channel's newest upload.

## 9. Ideas from other 1689 church websites

Nothing on our site was changed because of this research. These are
suggestions for the elders to accept or decline.

**Sites reviewed (December 2026):**

- Grace Covenant Church, Gilbert, AZ (gccgilbert.org)
- Heritage Baptist Church, Mansfield, TX (reformedbaptist.org)
- Grace Family Baptist Church, Conroe, TX (gfbcconroe.com)
- Oak Grove Baptist Church, Angier, NC (ogbcnc.com)
- Emmanuel Reformed Baptist Church, Georgetown, TX
- Trinity Baptist Church, Montville, NJ (trinitymontville.org)
- Bozeman Reformed Baptist Church, MT (bozemanrbc.org)
- Grace Road Church, Rochester, NY, for comparison

All except Trinity and Grace Road are on the Confessional Baptist
Association's member list. Trinity is a well-known Reformed Baptist church.

### Where our site is already ahead

- **The Confession on our own site.** We have the whole Confession, with Scripture pop-ups and a link for every paragraph. Grace Covenant links out to another website for its Confession. Heritage lists the chapter titles.
- **Our Constitution, Covenant and membership requirements are public.** None of the sites reviewed published a constitution.
- **No tracking.** Grace Covenant, Trinity and Bozeman load Google Tag Manager, and Emmanuel loads Facebook's tracking pixel. Our site loads nothing that follows visitors.
- **Quick to load and easy to read on a phone.** Several of these sites have dark full-screen photos with the words printed on top, which are hard to read.

### Suggestions to consider, most useful first

1. **Done: What to Expect,** now on the Contact page. Every site reviewed has one, and it is the page a first-time visitor looks for. Grace Covenant's covers Truth & Love, Christian Education, Biblical Worship, the Ordinances and the Prayer Service. Grace Family's covers a typical Sunday, the Lord's Day, what people wear ("from jeans and boots to suits and ties") and children ("welcome in all of our meetings"). Ours now covers the Lord's Day and what to wear.
2. **One plain sentence about the 1689 on the Home page.** Grace Covenant's home page says it subscribes to the 1689 "as the best summary of biblical teaching". We could use the Constitution's own sentence ("We look to the fullest expression and summary of our historic faith …"), which is already approved text.
3. **A "The Gospel" page.** Grace Covenant has one, and Oak Grove has "What Is The Gospel?" on its home page. We only link to an outside tract. A short page in the elders' own words, or approved Scripture passages, would keep visitors on our site.
4. **Catechism: done** (`/catechism/`). **Creeds: still open.** Bozeman has a Children's Catechism and a "Creeds and Catechisms" page. Grace Family lists creeds and catechisms, and Heritage has the Nicene Creed under "We Affirm". The Baptist Catechism (Keach's, 1693), the Apostles' Creed and the Nicene Creed are public domain. They could be put on our site the same way as the Confession.
5. **Done: Scripture pop-ups everywhere.** Oak Grove and Bozeman use RefTagger from Faithlife. We use Blue Letter Bible's ScriptTagger instead (NKJV), which also links each verse to its context.
6. **Sermons by series or by book.** Bozeman and Trinity let visitors browse by series. YouTube playlists for each series could be linked from our Sermons page.
7. **A listing in 1689 church directories,** so people looking for a 1689 church can find us: the Founders Ministries church directory (church.founders.org), and any association the church joins. Grace Family has an "Associations" page.
8. **A short welcome from the pastor.** Grace Family and Emmanuel each have a "Pastor's Letter" page.
9. **Online giving,** if the elders want it. Grace Covenant, Grace Family and Heritage each have a Give page. It would be a plain link to a reputable giving service.
10. **Live stream link,** if services are streamed. Several of these churches put "Live Stream" in the menu.

### What not to put on our website

These came up on the sites above. Each one would undo something the plan or
the elders have asked for.

- **Tracking and advertising code**, such as Google Analytics or Tag Manager and the Facebook pixel. The plan says no tracking cookies.
- **Live Google Maps or embedded Facebook feeds.** They set Google or Facebook cookies on every visitor. We use a still map and plain links instead.
- **Outside scripts that track or advertise.** The one outside script we use is Blue Letter Bible's ScriptTagger, chosen on purpose for the verse pop-ups. It sets no cookies on our site. Add no others without asking whether they track visitors.
- **Dark full-screen photos with words printed on top.** Heritage, Grace Family and Oak Grove all have them, and their headings are hard to read. Keep words on plain backgrounds, as we have.
- **Content that only appears after animations run.** Heritage's home page shows empty boxes until its script loads.
- **Placeholder or leftover text on the live site.** Bozeman's menu shows "Call 123-456-7890". Heritage's Confession page is titled "Services 4" in the browser tab. Grace Family's What to Expect page repeats the same paragraph twice. Our draft-mode boxes switch off on launch day, and someone should still proofread every page.
- **Sending visitors elsewhere for core beliefs.** Keep the Confession, Constitution and Covenant on our own site.
- **Long or nested menus.** Trinity has 17 menu items and Grace Family over 20. Ours has six.
- **A designer's advertisement in the footer** ("Another amazing website by …").
- **Marketing language** such as "We work hard to create a place where everyone who comes has a place to connect". Use the church's approved words and Scripture only.
- **Pop-up windows, sliding carousels and social media feeds.**
- **Calendars that run out of events.** If no one will keep Upcoming Events current, leave the section hidden.
- **A childcare section.** This does not apply to us, so it is left off.


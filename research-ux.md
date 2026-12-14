# Muse AI Poster: UX Research

Worker 1 of 5, RESEARCH. Date: 2026-12-13 EST.
Scope: Buffer, Hootsuite, and Later queue, compose, and calendar mechanics only.
Method: web search plus opened official pages where available. No posting. No tokens.

## Label key

- VERIFIED: stated on an official product or help page returned or opened in this run.
- UNVERIFIED: stated only by a third party review or guide in this run. Treat as a lead, not a fact, until checked in the live product.
- Proposal sections are design recommendations for Muse AI Poster. They are not claims about the three products.

## 1. Buffer

### Queue mechanic

- VERIFIED: Buffer added one click move to top or bottom of queue, hide empty posting slots, Channel Groups to save sets of channels and publish to them at once, and Bulk Schedule via CSV for up to 100 posts at once.
  Source: https://buffer.com/resources/everything-we-launched-in-buffer-in-2025/
- UNVERIFIED: The classic Buffer model is per channel posting times filled in first in, first out order from a queue, with direct scheduling as a bypass for exact times, and drafts held outside the queue.
  Sources: https://saas.wbakt.com/buffer-content-scheduling-social-media-publishing-service/ and https://smmplanner.io/blog/ultimate-guide-to-the-buffer-social-media-scheduling-tool/

### Compose mechanic

- VERIFIED: From the calendar, New Post or a clicked date and time opens the composer. Channels preselected by the current calendar filter can carry into the composer, so the user must deselect channels that should not receive the post. Customize for each network changes caption, hashtags, and adjustments per channel.
  Source: https://support.buffer.com/articles/how-to-use-buffers-calendar-feature-FSSKbH32DN
- VERIFIED: 2025 composer additions named by Buffer include LinkedIn Mentions, Threads Location and Topic Tags, Instagram Alt Text, and Facebook First Comment.
  Source: https://buffer.com/resources/everything-we-launched-in-buffer-in-2025/

### Calendar mechanic

- VERIFIED: Week and Month toggle. Filter by channel, by post type or status (Draft, Needs approval, Scheduled, Sending, Published, Failed in beta filter wording), and by tag. Create, edit, delete, and drag and drop reschedule inside the calendar. Empty week with three or fewer channels shows recommended Add a Post slots, up to three suggested slots per channel per week, opening the composer with channel and time preselected. Month view shows up to 5,000 posts. Notes on draft posts show an unread marker on the calendar card.
  Source: https://support.buffer.com/articles/how-to-use-buffers-calendar-feature-FSSKbH32DN
- VERIFIED: Calendar Posting Slots show the posting schedule inside calendar view, posts can be dragged into slots, and All Channels View shows scheduled posts across channels in one place.
  Source: https://buffer.com/resources/everything-we-launched-in-buffer-in-2025/

### Steal for Muse AI Poster

- Steal the empty slot as the main call to action. An empty slot already carries channel plus time, so one tap opens compose with both set. No blank form.
- Steal move to top and move to bottom of queue as explicit buttons. Drag alone is slow and error prone on a phone.
- Steal status filter chips with plain names: Draft, Needs approval, Scheduled, Sending, Published, Failed. Failed must never hide inside Scheduled.
- Steal Channel Groups as saved destination sets, named by Git-FED, shown before compose starts.
- Steal draft notes with an unread marker on the card, so review state is visible without opening each post.

### Avoid

- Avoid silent preselection. Buffer itself warns that filtered channels can be preselected in the composer. Muse AI Poster must show every destination as a loud selected chip and require a visible destination check before queueing.
- Avoid hiding empty slots by default. For a poster tool, the gap is the work. Hide can be an option, never the default.
- Avoid a month view that can hold thousands of posts as the home screen. Density reads as clutter and hides failures. Week first, month second.

## 2. Hootsuite

### Queue mechanic

- VERIFIED: Hootsuite scheduling now sits in Perch. Recommended times appear in the Schedule post window and in the calendar, up to three recommended time slots per week in calendar view, with a setting to show or hide them. Recommendations cover Facebook Pages, LinkedIn Pages, Instagram Business profiles, X, and TikTok.
  Source: https://help.hootsuite.com/s/article/recommended-times
- VERIFIED: Bulk Composer schedules up to 350 posts from a CSV, with upload, review and fix errors, edit and customize individually, then schedule. Times must be in the future, at least 20 minutes from upload, ending in 5 or 0.
  Source: https://help.hootsuite.com/s/article/bulk-schedule
- UNVERIFIED: Recurring queue times per account and a list view with filters are claimed by a third party comparison page, not confirmed on an official page in this run.
  Source: https://zerosoft.ai/en/compare/zerosoft-vs-hootsuite

### Compose mechanic

- VERIFIED: Create a post starts from Perch Calendar or Create a post. Select social accounts, search accounts by handle, network, and team, tailor text, mentions, hashtags, and media per network, watch character count update while typing, then Post now, Schedule for later, or save as draft. Tags can be added at creation or later in the calendar.
  Source: https://help.hootsuite.com/s/article/create-publish
- VERIFIED: Wisdom, formerly OwlyGPT, works inside the composer with predefined prompts or a custom prompt to refine a post, and keeps no chat history beyond the current Create session.
  Source: https://help.hootsuite.com/s/article/owlygpt-assistant

### Calendar mechanic

- VERIFIED: The content calendar shows gaps in the posting schedule and supports create, reschedule, edit, delete, or suspend scheduled posts in place. In week view, drag a post to a new time slot to reschedule. Edits need lead time: at least 6 minutes before publishing, 15 minutes for video, 30 minutes if processing is required. Processing and Published labels appear on calendar cards.
  Source: https://help.hootsuite.com/s/article/create-and-schedule
- VERIFIED: On mobile, selecting an empty time slot then Create a new post composes from the calendar, and scheduled posts open for edit or delete from list or calendar view.
  Source: https://help.hootsuite.com/s/article/manage-calendar-mobile

### Steal for Muse AI Poster

- Steal the gap first calendar. The calendar job is to show where nothing is scheduled, not only where posts sit.
- Steal the bulk review step. Upload, then a fix errors screen, then schedule. Never schedule a bulk file blind.
- Steal Processing as a first class card state, separate from Scheduled and Published, with the reason visible.
- Steal character count that updates while typing, per destination, inside compose.
- Steal suspend in place. Pause a scheduled post without deleting it or losing its slot history.

### Avoid

- Avoid enterprise weight. Third party reviewers in this run called the composer and calendar heavy with accumulated surface area. Label: UNVERIFIED opinion, source https://saastracker.org/products/hootsuite . The design lesson still stands: one compose surface, no nested app switcher for the core job.
- Avoid AI help that keeps no history and cannot show what it changed. Any Muse AI Poster rewrite must show before and after and keep the original one tap away.
- Avoid approval workflows as a default gate. Approval belongs as an optional per destination setting, not a wall in front of a solo operator.

## 3. Later

### Queue mechanic

- VERIFIED: Later schedules one post to multiple social profiles from the web, saves drafts to finish later, and auto publishes to Instagram business or creator accounts, TikTok, Facebook, Threads, Pinterest, and LinkedIn. Plan caps in the opened page: 30 posts per profile per month on Starter, 180 on Growth, unlimited on Scale.
  Source: https://later.com/try/trial/ai-social-media-scheduler/
- VERIFIED: Personalized post times for Instagram Feed, Reels, and Stories appear in Calendar and Post Builder, with data driven times also surfaced for TikTok and Facebook in the calendar.
  Source: https://later.com/try/trial/ai-social-media-scheduler/
- UNVERIFIED: A classic first in, first out queue with recurring slots is not confirmed for Later on an official page in this run. Later reads as calendar slot scheduling plus best time placement, not a Buffer style queue. Do not copy a Later queue claim without a live check.

### Compose mechanic

- VERIFIED: Plan and save captions, hashtags, and other text. Hashtag search, automatic hashtag suggestions from caption content, hashtags as first comment on Instagram auto publish, and saved drafts are listed on the official page. Media Library stores unlimited photos and videos, with crop, filters, text on images, video trim, and Reels audio while scheduling.
  Source: https://later.com/try/trial/ai-social-media-scheduler/
- UNVERIFIED: Per network caption customization from one asset is claimed by third party reviews in this run.
  Sources: https://saastracker.org/products/later and https://aitoolscoop.com/ai-agents/later/

### Calendar mechanic

- VERIFIED: Drag and drop media or text only posts onto one visual calendar across all platforms. Color coded calendar notes, shared Instagram calendar preview, post comments, and submit and approve collaboration are listed for higher plans. The Instagram scheduler section promises preview and curate your feed before you post.
  Source: https://later.com/try/trial/ai-social-media-scheduler/
- UNVERIFIED: The full Instagram grid preview that rearranges live as posts move between slots, media collections with labels, and a right side grid panel are described in detail only by third party guides in this run.
  Sources: https://saastracker.org/products/later and https://marketingagency.sg/later-tutorial/

### Steal for Muse AI Poster

- Steal media first entry. Drag a real image or video onto a slot, then write. The picture is the post, the caption serves it.
- Steal the feed preview idea, rebuilt for Git-FED: show how the next nine posts will look as a wall before anything publishes, per destination.
- Steal color coded calendar notes for campaigns, launches, and do not post windows.
- Steal best time markers drawn inside the calendar grid itself, not buried in an analytics page.
- Steal unlimited media library thinking: assets live once, get reused, and carry usage history so repeats are visible.

### Avoid

- Avoid plan caps as UX. A poster tool that stops at 30 posts per profile teaches the user to ration instead of publish. Caps, if any, must be loud before compose, never discovered at schedule time.
- Avoid AI credits as a meter in the compose flow. Credit anxiety kills drafting. Show cost after the fact in settings, not while writing.
- Avoid visual first becoming image only. Text only posts must drag, queue, and preview with the same weight as media posts.

## 4. Cross product verdict

- Buffer wins on queue clarity: slots, order, move to top, channel groups.
- Hootsuite wins on operational states: gaps, processing, suspend, bulk error review.
- Later wins on visual planning: media first drag, feed preview, notes on the calendar.
- Muse AI Poster should combine all three and drop the enterprise and credit metering layers. One operator, one queue, every destination visible, failures loud.

## 5. Proposal for Muse AI Poster

### One structural bet

The queue is the home screen, and the calendar is the queue laid on time. One vertical conveyor of post cards in publish order fills the first screen. Tapping a time rail on the right edge flips the same cards into week view without losing selection, filters, or scroll position. Compose is not a page. Compose is a card that expands in place inside the conveyor, already attached to its slot and destinations. If a post is not in the conveyor, it does not exist. Drafts sit in a holding bay at the bottom of the conveyor, visibly unslotted.

### One visual identity

Night dispatch board. Near black blue background with a real photographic backdrop at low opacity: South Florida night street, car interior glow, phone light, city signs, shot dark and grainy, never a flat color and never a stock office. Cards are dark glass with hard neon edge lighting per destination. Red for Git-FED owned destinations, electric blue for community destinations, amber for needs approval, green only for published, flashing outline only for failed. Real post media fills the left third of every card at full bleed. No blank cards. A text only post gets a generated typographic poster tile with the first line set huge, so the conveyor stays visual end to end.

### Extreme type direction

Poster type, not app type. Destination names and publish times set in a condensed heavy grotesque at display size, uppercase, tight tracking, tabular numbers for times so the rail never jitters. Card headlines at 28 to 40 pixels on desktop, never below 20. Status words set as stamps: QUEUED, SENDING, FAILED, LIVE, rotated zero degrees, boxed, impossible to miss. Body copy stays small and quiet under the stamp. The first screen must read from across the room: what goes out next, where, and at what time.

### Named layout

Layout 47: Split Conveyor. Left 62 percent is the vertical queue conveyor with media full bleed cards. Right 38 percent is the time rail: today and tomorrow slots stacked, empty slots shown as dashed Add a Post targets with best time markers, feed preview wall pinned at the bottom of the rail. Compose expands inside the conveyor card. Week and month are rail expansions, not separate pages. On phone, the rail collapses to a horizontal slot strip pinned under the header, conveyor full width below it.

### Dark themed background with real images

- Base: #07090f near black blue, layered over a real night photo at 18 to 25 percent opacity with a dark gradient scrim for text contrast.
- Photo rotation: Git-FED owned or generated real scene images only, night driving, studio desk, city neon, mascot artwork. No generic gradient mesh, no bright or blank page, no one color theme.
- Card media: the actual post image or video poster frame, full bleed, with destination edge light and status stamp overlaid.
- Empty slots: dashed outline over the photo background with a plus and the slot time in display type, so gaps read as invitations, not errors.

### Design bar check

- Not a generic header, hero, cards, footer page. The conveyor is the page.
- One mechanic is the page: drag a card up or down the conveyor and its slot, rail position, and feed preview update together.
- Idea visible in first screen: next post out, its destinations, its time, and the next empty slot.
- References copied in mechanic, not in look: Buffer slots and move to top, Hootsuite gap and processing states, Later media first drag and feed preview.

## 6. Source list

Official, VERIFIED in this run:

- https://support.buffer.com/articles/how-to-use-buffers-calendar-feature-FSSKbH32DN
- https://buffer.com/resources/everything-we-launched-in-buffer-in-2025/
- https://help.hootsuite.com/s/article/create-publish
- https://help.hootsuite.com/s/article/create-and-schedule
- https://help.hootsuite.com/s/article/recommended-times
- https://help.hootsuite.com/s/article/bulk-schedule
- https://help.hootsuite.com/s/article/owlygpt-assistant
- https://help.hootsuite.com/s/article/manage-calendar-mobile
- https://later.com/try/trial/ai-social-media-scheduler/

Third party, UNVERIFIED in this run:

- https://saas.wbakt.com/buffer-content-scheduling-social-media-publishing-service/
- https://smmplanner.io/blog/ultimate-guide-to-the-buffer-social-media-scheduling-tool/
- https://zerosoft.ai/en/compare/zerosoft-vs-hootsuite
- https://saastracker.org/products/hootsuite
- https://saastracker.org/products/later
- https://aitoolscoop.com/ai-agents/later/
- https://marketingagency.sg/later-tutorial/

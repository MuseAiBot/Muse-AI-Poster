# Muse AI Poster

Queue once. Post everywhere the API allows. Demo mode only until Git-FED orders real posting.

![Queue conveyor](images/queue-conveyor.png)

![API wall](images/api-wall.png)

![Survival path](images/survival.png)

## What it is
FedPoster brought back simple. Space first to play, HTML backup copy in hand, permanent Cloudflare worker later on his explicit go. Not a terminal app. VM reset kills terminal work and starts square one. Space data survives VM reset. Worker queue survives everything.

## Layout 47: Split Conveyor
Left conveyor is the queue in publish order. Right rail is time slots, empty slots loud. Compose expands inside the conveyor. References: Buffer slots and move to top, Hootsuite gap and processing states, Later media first and feed preview. Mechanics stolen, look is night dispatch board.

## API wall
Can post: Bluesky, Discord, Telegram. Limited: Threads, Instagram, Facebook, Fanvue, DeviantArt. Meta and Fanvue rows unverified in research, DeviantArt draft cap unverified, no numeric cap invented. Full table in research-apis-cloudflare.md.

## Cost
Cloudflare Free $0 if runs stay under 10 ms CPU and 50 subrequests. Paid $5 per month flat at poster volume. Plan in WORKER-PLAN.md. No worker deployed.

## Run demo
Open index.html, or run: python3 poster.py demo

No real posting. No tokens in this repo, space, or HTML, ever.

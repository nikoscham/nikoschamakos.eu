---
layout: post
title: "The Ferrari with Fiat Tires: Pentium 4, i845 and PC133 SDRAM"
description: "A 2001 Socket 478 board that pairs a 2 GHz-class Pentium 4 with plain old SDRAM."
date: 2026-12-22
---

In August 2001, a race was underway between Intel and AMD for dominance over the
desktop CPU market. On one hand, we had Intel, whose main strategy was to
increase clock speeds, and on the other, we had AMD trying to prove that clock
speed was not the most important metric for CPU performance. While AMD’s
flagship model was running at just 1.4 GHz, in the summer of 2001, Intel managed
to break the 2 GHz threshold with the Pentium 4 series. We can say that for
Intel, CPU speed was the AI integration of that era. The more you have, the
better.

The Pentium 4 series reached the 2 GHz milestone with some extraordinary prices
for the time (see Table 1). Intel had already introduced a new socket (423) with
the original Pentium 4, and now, not even a year after that, another one (478)
was being introduced alongside the 1.9 and 2 GHz processors [[2]](#ref-2). Everything was set
for the 2 GHz era. However, the tech industry didn't think enough about how to
make these things affordable before they started selling them! We had a Ferrari
engine, and we needed the best tires we could find, but since we had already
blown our budget on the engine, what was left for the average desktop user was
the humble Intel 845 chipset with the old and trusted PC133 SDRAM. For those who
had a larger budget, the best solution (and the most appropriate) was the i850
platform with RDRAM. Yes, Rambus RAM! I kept reading about that mysterious piece
of hardware in tech magazines at the time, but I thought it was some kind of
exotic bird! Never had one, so I stuck with the low-budget Ferrari!

| Pentium 4 | Price in July 2001 | Price on August 27, 2001 |
| --------- | -----------------: | -----------------------: |
| 1.3 GHz   | $162               | $133                     |
| 1.4 GHz   | $169               | $133                     |
| 1.5 GHz   | $233               | $133                     |
| 1.6 GHz   | $294               | $163                     |
| 1.7 GHz   | $335               | $193                     |
| 1.8 GHz   | $562               | $256                     |
| 1.9 GHz   | (not yet out)      | $375                     |
| 2.0 GHz   | (not yet out)      | $562                     |

*Table 1: Pentium 4 prices before and on the day of the 2 GHz launch, as listed by AnandTech
[[1]](#ref-1). The new 1.9 and 2.0 GHz chips came in both Socket 423 and Socket 478 versions [[2]](#ref-2).*

So, say hi to the Ferrari with Fiat tires! This unholy creature here is a DFI
NB32-SL dating back to 2001. It has the then-new Socket 478 for the latest
Pentium 4 CPUs, but it strangles them because it uses slow, slow, and slow
SDRAM. Does it run? Yes! Can I flex about my PC running at almost 2 GHz in the early
2000s? Yes! Can I post it on Instagram? Yes... Oops, Instagram didn't exist back
in 2001! But does it run well? Well, let's see.

At the heart of the system we have the Intel 845 chipset: the poor man's way, we
may say, to have a Pentium 4. Instead of the expensive dual-channel RDRAM used
by the high-end i850 chipset, it relied on good old PC133 SDRAM. And that's
where the trap lies. The Pentium 4's 400 MHz effective front-side bus could
theoretically transfer up to 3.2 GB/s of data. Meanwhile, PC133 SDRAM could
deliver just 1.06 GB/s. In other words, Intel had built a highway capable of
handling three lanes of traffic, only to connect it to a single-lane country
road. But at least we could keep both kidneys in place.

## How I got it

I didn't buy this board on its own. I bought a whole PC, just to get the motherboard out of it.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/donor-pc.jpg' | relative_url }}" alt="A beige tower PC from the early 2000s" loading="lazy">
  <figcaption>The donor: a beige tower, exactly as it arrived.</figcaption>
</figure>

It wasn't quite anonymous, though. Down at the bottom of the front panel, next to the "intel inside, pentium 4"
sticker, was a small badge: Quest Xpand. Quest was the PC brand of Info Quest, a Greek company, so this was a
locally built machine, the kind you would buy from a Greek computer shop in the early 2000s.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/quest-xpand-badge.jpg' | relative_url }}" alt="The bottom of the PC's front panel, with an intel inside pentium 4 sticker and a Quest Xpand badge" loading="lazy">
  <figcaption>The only clue to who built it: a Quest Xpand badge, next to the Pentium 4 sticker.</figcaption>
</figure>

TODO: where you found it, and what you paid.

Inside, under a lot of dust, was the DFI board with a Spire CPU cooler, not Intel's stock one, and a Linkworld
power supply that had seen better days.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/donor-inside.jpg' | relative_url }}" alt="The DFI motherboard inside the donor PC, with a blue-labelled CPU cooler" loading="lazy">
  <figcaption>The DFI NB32-SL as found, still in the donor case.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/spire-cooler.jpg' | relative_url }}" alt="The motherboard from above, with a dust-covered Spire CPU cooler next to the PCI slots" loading="lazy">
  <figcaption>The Spire cooler, with twenty-odd years of dust between its fins.</figcaption>
</figure>

The original DFI setup sheet was still there too, lying on the floor of the case, where it had probably been since
the day the PC was built.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/donor-manual.jpg' | relative_url }}" alt="Inside the donor PC, with the DFI setup sheet lying on the floor of the case" loading="lazy">
  <figcaption>The DFI setup sheet, still in the case after all these years.</figcaption>
</figure>

<!-- TODO: the setup sheet says NB32-SC, but the post says NB32-SL. Check the sticker on the board. -->

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/linkworld-psu.jpg' | relative_url }}" alt="Label of a Linkworld LPH6-250WP power supply" loading="lazy">
  <figcaption>The original Linkworld LPH6-250WP: 250 W on paper, and only 10 A on the 12 V rail.</figcaption>
</figure>

## Meet the machine

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/nb32-board.jpg' | relative_url }}" alt="DFI NB32 motherboard photographed from above" loading="lazy">
  <figcaption>The DFI NB32-SL (Rev. A) out of the case: Socket 478 at the bottom, three DIMM slots for PC133 SDRAM on the left, one AGP and three PCI slots at the top.</figcaption>
</figure>

The board is a compact ATX design. The Socket 478 sits close to the power circuitry at the bottom, next to three
black DIMM slots for the PC133 SDRAM. Above them is the brown AGP slot for the graphics card and three white PCI
slots, with the Intel 845 chip in the middle of it all under a small heatsink. TODO: anything else that catches your
eye: the capacitors, the layout, the colors.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/rear-io.jpg' | relative_url }}" alt="Rear I/O panel of the PC with PS/2, USB, serial, parallel and audio ports" loading="lazy">
  <figcaption>The back of a 2001 PC: PS/2, USB, serial, parallel, audio and a game port.</figcaption>
</figure>

### The engine

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/pentium-4-1900.jpg' | relative_url }}" alt="Intel Pentium 4 processor labelled 1.9GHZ/256/400/1.75V SL5VK Costa Rica" loading="lazy">
  <figcaption>1.9GHZ/256/400/1.75V, SL5VK, made in Costa Rica: a Willamette Pentium 4 from 2001.</figcaption>
</figure>

The label tells the whole story: 1.9 GHz, 256 KB of L2 cache, a 400 MHz front-side bus and 1.75 V. This is an
SL5VK, a Socket 478 Pentium 4 with the original 180 nm Willamette core, made in Costa Rica in 2001. Not quite the
2 GHz flagship, but one step below it, and from the very same launch.

### The parts

<!-- TODO: fill in the rest. Leave a row out if you don't know it. -->

| Part          | What's inside                                        |
| ------------- | ---------------------------------------------------- |
| Motherboard   | DFI NB32-SL, Rev. A (Intel 845, Socket 478)          |
| CPU           | Intel Pentium 4 1.9 GHz (SL5VK, Willamette, 256 KB L2) |
| Memory        | TODO: size and sticks of PC133                       |
| Graphics      | TODO: the AGP card                                   |
| Storage       | TODO                                                 |
| Power supply  | GPS-350EB-101 A, 350 W                               |
| OS            | TODO                                                 |

<!-- TODO: confirm the power supply. The finished build has a 350 W GPS unit instead of the original 250 W Linkworld.
     Say why you swapped it: the 12 V rail, age, noise? -->

## A new home

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/new-case.jpg' | relative_url }}" alt="A white and grey tower case with a DFI badge, a floppy drive and two optical drives" loading="lazy">
  <figcaption>The new case, with a floppy drive, two optical drives and the right stickers.</figcaption>
</figure>

TODO: the case. Where did it come from, and why this one?

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/build-inside.jpg' | relative_url }}" alt="Inside the finished PC: motherboard, cooler, graphics card, rounded IDE cables and a 350 W power supply" loading="lazy">
  <figcaption>The finished build, with rounded IDE cables and a fresh 350 W power supply.</figcaption>
</figure>

## The Fiat tires up close

**[Photo: the PC133 SDRAM stick(s), label visible]**

Here they are: the tires. Plain PC133 SDRAM, the same memory a Pentium III would have been happy with a year
earlier. TODO: how much memory, and how many sticks.

Intel knew this was a compromise. Only a few months later, at the start of 2002, a DDR version of the chipset
(the 845D) arrived and the SDRAM boards quietly became the budget option of the budget option. TODO: one line on how
that feels, owning the "before" version.

## First boot

**[Photo: the POST screen or the BIOS]**

TODO: what happened when you pressed the power button. Did it boot first time? Did anything need replacing: the
CMOS battery, a fan, the capacitors? What did the BIOS say about the CPU and the memory?

## So, how fast is it?

TODO: the numbers. A few ideas that show the "Ferrari with Fiat tires" problem nicely:

- a memory bandwidth test, to see how far below the 3.2 GB/s of the front-side bus the SDRAM really lands
- a CPU-only test, where the 1.9 GHz clock gets to shine
- a game or a 3D benchmark from the era, where both matter

**[Photo or screenshot: the benchmark results]**

## Verdict

TODO: your verdict. Was it worth it in 2001? Is it fun in 2026?

This is the first machine in a series. TODO: one line teasing the next PC.

## References

<ol class="references">
  <li id="ref-1">Anand Lal Shimpi, "<a href="https://web.archive.org/web/20130518115518/http://www.anandtech.com/show/818/3">Intel Pentium 4 2.0GHz: The clock strikes two</a>", page 3: Very Aggressive Pricing. AnandTech, August 27, 2001 (Wayback Machine copy).</li>
  <li id="ref-2">Anand Lal Shimpi, "<a href="https://web.archive.org/web/20150928203916/http://www.anandtech.com/show/818/2">Intel Pentium 4 2.0GHz: The clock strikes two</a>", page 2: Socket-478. AnandTech, August 27, 2001 (Wayback Machine copy).</li>
</ol>


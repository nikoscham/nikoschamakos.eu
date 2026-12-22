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
for the 2 GHz era. Intel did have a cheaper platform planned, but it arrived two
weeks later, on September 10, and it came with a catch [[3]](#ref-3). We had a Ferrari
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
NB32-SC, built around that 2001 chipset. It has the then-new Socket 478 for the latest
Pentium 4 CPUs, but it strangles them because it uses slow, slow, and slow
SDRAM. Does it run? Yes! Can I flex about my PC running at almost 2 GHz in the early
2000s? Yes! Can I post it on Instagram? Yes... Oops, Instagram didn't exist back
in 2001! But does it run well? Well, let's see.

At the heart of the system we have the Intel 845 chipset: the poor man's way, we
may say, to have a Pentium 4. Instead of the expensive dual-channel RDRAM used
by the high-end i850 chipset, it relied on good old PC133 SDRAM. And that's
where the trap lies. The Pentium 4's 400 MHz effective front-side bus could
theoretically transfer up to 3.2 GB/s of data. Meanwhile, PC133 SDRAM could
deliver just 1.06 GB/s, and in real tests even less: Tom's Hardware measured
about 659 MB/s on an i845 with PC133, against 1,588 MB/s on the RDRAM i850, with
the same 2 GHz Pentium 4 [[4]](#ref-4). In other words, Intel had built a highway capable of
handling three lanes of traffic, only to connect it to a single-lane country
road. But at least we could keep both kidneys in place.

## How I got it

I didn't buy this board on its own. I bought a whole PC, just to get the motherboard out of it.

I found it on Vendora, the Greek second-hand marketplace, in May 2024. The listing was as plain as the box: "Used
old desktop (Pentium 4 / mPGA478B / 768 MB RAM)", for €30. For that I got the board, a CPU, some memory, two optical
drives and a floppy drive. The listing got two things wrong, though: there was less than 768 MB of RAM inside, and
the "Pentium 4" part turned out to be only half true. More on that in a moment.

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

Inside, under a lot of dust, was the DFI board with a Spire CPU cooler, not Intel's stock one, and a Linkworld power
supply that had seen better days. Under the cooler sat an Intel Celeron 1.70 GHz: a Pentium 4 with half its cache
cut away (128 KB of L2 instead of 256 KB), a budget CPU in a budget board. Intel only released that Celeron in May
2002, for $83 [[6]](#ref-6), so unless someone swapped the CPU, this PC was built when boards with DDR were already in
the shops. The Pentium 4 in this build came later, from my own collection.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/spire-cooler.jpg' | relative_url }}" alt="Close-up of a Spire CPU cooler, its fan blades and heatsink fins caked in dust" loading="lazy">
  <figcaption>The Spire cooler, with twenty-odd years of dust between its fins.</figcaption>
</figure>

The original DFI setup sheet was still there too, lying on the floor of the case, where it had probably been since
the day the PC was built. It also settled the board's exact model: NB32-SC, the same name as on the small sticker
on the board itself.

## Meet the machine

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/nb32-board.jpg' | relative_url }}" alt="DFI NB32 motherboard photographed from above" loading="lazy">
  <figcaption>The DFI NB32-SC (Rev. B) out of the case: Socket 478 at the bottom, three DIMM slots for PC133 SDRAM on the left, one AGP and three PCI slots at the top.</figcaption>
</figure>

The board is a microATX design, almost square. The Socket 478 sits close to the power circuitry at the bottom, next to three
black DIMM slots for the PC133 SDRAM. Above them is the brown AGP slot for the graphics card and three white PCI
slots, with the Intel 845 chip in the middle of it all under a small heatsink. TODO: anything else that catches your
eye: the capacitors, the layout, the colors.

### The engine

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/pentium-4-1900.jpg' | relative_url }}" alt="Intel Pentium 4 processor labelled 1.9GHZ/256/400/1.75V SL5VK Costa Rica" loading="lazy">
  <figcaption>1.9GHZ/256/400/1.75V, SL5VK, made in Costa Rica: a Willamette Pentium 4 from 2001.</figcaption>
</figure>

The label tells the whole story: 1.9 GHz, 256 KB of L2 cache, a 400 MHz front-side bus and 1.75 V. This is an
SL5VK, a Socket 478 Pentium 4 with the original 180 nm Willamette core, made in Costa Rica. Not quite the
2 GHz flagship, but one step below it, and from the very same launch.

### The parts

| Part          | What's inside                                        |
| ------------- | ---------------------------------------------------- |
| Motherboard   | DFI NB32-SC, Rev. B (Intel 845, Socket 478)          |
| CPU           | Intel Pentium 4 1.9 GHz (SL5VK, Willamette, 256 KB L2) |
| Memory        | 1 GB PC133 SDRAM, three sticks (Hynix, M.tec, Samsung) |
| Graphics      | Sapphire Radeon 9550 (AGP)                           |
| Sound         | Creative Sound Blaster Live! Value (CT4830)          |
| Storage       | 240 GB Crucial SSD (through an IDE-to-SATA adapter), 160 GB Western Digital WD1600AAJB |
| Power supply  | GPS-350EB-101 A, 350 W                               |
| OS            | Windows 98 and antiX                                 |

<!-- TODO: confirm the power supply. The finished build has a 350 W GPS unit instead of the original 250 W Linkworld.
     Say why you swapped it: the 12 V rail, age, noise? -->

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/linkworld-psu.jpg' | relative_url }}" alt="Label of a Linkworld LPH6-250WP power supply" loading="lazy">
  <figcaption>The original Linkworld LPH6-250WP: 250 W on paper, and only 10 A on the 12 V rail.</figcaption>
</figure>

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
earlier: 1 GB in three sticks, from Hynix, M.tec and Samsung.

Intel knew this was a compromise. Even on the day the i845 launched, Intel said that the i850 with RDRAM "continues
to provide the maximum Pentium 4 processor performance" [[3]](#ref-3). Only four months later, on January 7, 2002,
the 845 with DDR support (known as the 845D) arrived [[5]](#ref-5), and the SDRAM boards quietly became the budget option of the budget option. TODO: one line on how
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
  <li id="ref-3">Eric Grevstad, "<a href="https://www.internetnews.com/it-management/intel-officially-releases-i845-chipset/">Intel Officially Releases i845 Chipset</a>". InternetNews, September 10, 2001.</li>
  <li id="ref-4">"<a href="https://www.tomshardware.com/reviews/intel-ddr,403-9.html">Intel Goes DDR – Do We Really Care?</a>", page 9. Tom's Hardware, December 17, 2001.</li>
  <li id="ref-5">Intel, <a href="https://web.archive.org/web/20250708210000/https://www.intel.com/pressroom/archive/releases/2002/20020107comp.htm">press release on the Pentium 4 2.2 GHz and the 845 chipset with DDR support</a>. January 7, 2002 (Wayback Machine copy).</li>
  <li id="ref-6">Intel, <a href="https://web.archive.org/web/20251005011325/https://www.intel.com/pressroom/archive/releases/2002/20020515comp.htm">press release on the Celeron 1.70 GHz</a>. May 15, 2002 (Wayback Machine copy).</li>
</ol>


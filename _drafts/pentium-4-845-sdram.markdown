---
layout: post
title: "The Ferrari with Fiat Tires: Pentium 4, i845 and PC133 SDRAM"
description: "A 2001 Socket 478 board that pairs a 2 GHz-class Pentium 4 with plain old SDRAM."
date: 2027-01-08
tags: [old hardware, benchmarks, linux]
image: /assets/images/posts/pentium-4/pentium-4-1900.jpg
---

In August 2001, a race was underway between Intel and AMD for dominance over the
desktop CPU market. On one hand, we had Intel, whose main strategy was to
increase clock speeds, and on the other, we had AMD trying to prove that clock
speed was not the most important metric for CPU performance. While AMD’s
flagship model was running at just 1.4 GHz, in the summer of 2001, Intel managed
to break the 2 GHz threshold with the Pentium 4 series. We can say that for
Intel, CPU speed was the AI integration of that era. The more you have, the
better.

<figure class="pair">
  <img src="{{ '/assets/images/posts/pentium-4/barrett.jpg' | relative_url }}" alt="Craig Barrett smiling, in a tuxedo and a black bow tie." loading="lazy">
  <img src="{{ '/assets/images/posts/pentium-4/ruiz.jpg' | relative_url }}" alt="Héctor Ruiz in a dark suit and a paisley tie, with a serious look." loading="lazy">
  <figcaption>The two sides of the race: Craig Barrett (left), the CEO of Intel in 2001, and Héctor Ruiz (right), the president of AMD, not impressed by the clock speed. Photos: <a href="https://commons.wikimedia.org/wiki/File:Craig_Barrett_by_Gage_Skidmore.jpg">Gage Skidmore</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>, and <a href="https://commons.wikimedia.org/wiki/File:Hector_ruiz.jpg">World Economic Forum</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a>, cropped.</figcaption>
</figure>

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

<figure>
<table>
  <thead><tr><th>Pentium 4</th><th class="num">July 2001</th><th class="num">August 27, 2001</th><th class="num">Price cut</th></tr></thead>
  <tbody>
    <tr><td>1.3 GHz</td><td class="num">$162</td><td class="num">$133</td><td class="num">−18%</td></tr>
    <tr><td>1.4 GHz</td><td class="num">$169</td><td class="num">$133</td><td class="num">−21%</td></tr>
    <tr><td>1.5 GHz</td><td class="num">$233</td><td class="num">$133</td><td class="num">−43%</td></tr>
    <tr><td>1.6 GHz</td><td class="num">$294</td><td class="num">$163</td><td class="num">−45%</td></tr>
    <tr><td>1.7 GHz</td><td class="num">$335</td><td class="num">$193</td><td class="num">−42%</td></tr>
    <tr><td>1.8 GHz</td><td class="num">$562</td><td class="num">$256</td><td class="num">−54%</td></tr>
    <tr class="mine"><td>1.9 GHz <span class="note">(the one in my PC)</span></td><td class="num">—</td><td class="num">$375</td><td class="num">new</td></tr>
    <tr><td>2.0 GHz</td><td class="num">—</td><td class="num">$562</td><td class="num">new</td></tr>
  </tbody>
</table>
<figcaption>Table 1: Pentium 4 prices a month before and on the day of the 2 GHz launch, as listed by AnandTech <a href="#ref-1">[1]</a>. A dash means the chip wasn't out yet. The new 1.9 and 2.0 GHz chips came in both Socket 423 and Socket 478 versions <a href="#ref-2">[2]</a>.</figcaption>
</figure>

So, say hi to the Ferrari with Fiat tires! This unholy creature here is a DFI
NB32-SC, built around that 2001 chipset. It has the then-new Socket 478 for the latest
Pentium 4 CPUs, but it strangles them because it uses slow, slow, and slow
SDRAM. Does it run? Yes! Can I flex about my PC running at almost 2 GHz in the early
2000s? Yes! Can I post it on Instagram? Yes... Oops, Instagram didn't exist back
in 2001! But does it run well? Well, let's see. The PC I built around it is called maeon, so when you see that name in
the photos and charts below, that's the Ferrari.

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

To be honest, I didn't buy this board on its own. I bought a whole PC, just to get the motherboard out of it!

I found it on Vendora, the Greek second-hand marketplace, in May 2024, and the listing was as plain as the box: "Used
old desktop (Pentium 4 / mPGA478B / 768 MB RAM)", for €30. For that money I got the board, a CPU, some memory, two
optical drives and a floppy drive. Not bad! The listing got two things wrong, though: there was less than 768 MB of
RAM inside, and the "Pentium 4" part was, we may say, only half true. More on that in a moment.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/donor-pc.jpg' | relative_url }}" alt="A beige tower PC from the early 2000s" loading="lazy">
  <figcaption>The donor: a beige tower, exactly as it arrived.</figcaption>
</figure>

But it wasn't just another anonymous beige box. Down at the bottom of the front panel, next to the "intel inside,
pentium 4" sticker, there was a small badge: Quest Xpand. Quest was the PC brand of Info Quest, a Greek company, so
what we have here is a locally built machine, the kind you would buy from a Greek computer shop in the early 2000s.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/quest-xpand-badge.jpg' | relative_url }}" alt="The bottom of the PC's front panel, with an intel inside pentium 4 sticker and a Quest Xpand badge" loading="lazy">
  <figcaption>The only clue to who built it: a Quest Xpand badge, next to the Pentium 4 sticker.</figcaption>
</figure>

Inside, under a lot (and I mean a lot) of dust, was the DFI board with a Spire CPU cooler instead of Intel's stock
one, and a Linkworld power supply that had seen better days. And under the cooler? Surprise! An Intel Celeron 1.70
GHz, which is a Pentium 4 with half its cache cut away (128 KB of L2 instead of 256 KB). A budget CPU in a budget
board! Intel only released that Celeron in May 2002, for $83 [[6]](#ref-6), so unless someone swapped the CPU, this PC
was built when boards with DDR were already in the shops. The Pentium 4 in this build came later, from my own
collection.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/spire-cooler.jpg' | relative_url }}" alt="Close-up of a Spire CPU cooler, its fan blades and heatsink fins caked in dust" loading="lazy">
  <figcaption>The Spire cooler, with twenty-odd years of dust between its fins.</figcaption>
</figure>

The original DFI setup sheet was still there too, lying on the floor of the case, where it had probably been since
the day the PC was built. It also settled the board's exact model: NB32-SC, the same name as on the small sticker
on the board itself.

## Meet the machine

<figure class="tall">
  <img src="{{ '/assets/images/posts/pentium-4/nb32-board.jpg' | relative_url }}" alt="DFI NB32 motherboard photographed from above" loading="lazy">
  <figcaption>The DFI NB32-SC (Rev. B) out of the case: Socket 478 at the bottom, three DIMM slots for PC133 SDRAM on the left, one AGP and three PCI slots at the top. The 845 chip in the middle is bare: its heatsink was off for this photo.</figcaption>
</figure>

The board is a microATX design, almost square. The Socket 478 sits close to the power circuitry at the bottom, next to
three black DIMM slots for the good old PC133 SDRAM. Above them we have the brown AGP slot for the graphics card and
three white PCI slots, with the Intel 845 chip in the middle of it all, under a small heatsink. And after all these
years, everything on it looked fine!

### The engine

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/pentium-4-1900.jpg' | relative_url }}" alt="Intel Pentium 4 processor labelled 1.9GHZ/256/400/1.75V SL5VK Costa Rica" loading="lazy">
  <figcaption>Here it is, the Ferrari engine! 1.9GHZ/256/400/1.75V, SL5VK, a Willamette Pentium 4 from 2001, made not in Maranello but in Costa Rica.</figcaption>
</figure>

The label tells the whole story: 1.9 GHz, 256 KB of L2 cache, a 400 MHz front-side bus and 1.75 V. This is an SL5VK, a
Socket 478 Pentium 4 with the original 180 nm Willamette core, made in Costa Rica. OK, it's not the 2 GHz flagship,
but it's just one step below it, and from the very same launch. So yes, still a Ferrari!

### The parts

| Part          | What's inside                                        |
| ------------- | ---------------------------------------------------- |
| Motherboard   | DFI NB32-SC, Rev. B (Intel 845, Socket 478)          |
| CPU           | Intel Pentium 4 1.9 GHz (SL5VK, Willamette, 256 KB L2) |
| Memory        | 1 GB PC133 SDRAM, three sticks (Hynix, M.tec, Samsung) |
| Graphics      | Sapphire Radeon 9550 (AGP)                           |
| Sound         | Creative Sound Blaster Live! Value (CT4830)          |
| Storage       | 240 GB Crucial SSD (through a StarTech IDE-to-SATA adapter, with antiX, our main OS), 160 GB Western Digital WD1600AAJB (full of Windows 98, a blast from the past for a future episode!) |
| Power supply  | Chieftec GPS-350EB-101A, 350 W                       |
| OS            | antiX, and a backup Windows 98 (for future use)      |

The donor's 250 W Linkworld power supply didn't make the cut. I didn't want to feed a Ferrari with that, so I replaced
it with a used 350 W Chieftec, which looked like the better and more robust of the two.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/linkworld-psu.jpg' | relative_url }}" alt="Label of a Linkworld LPH6-250WP power supply" loading="lazy">
  <figcaption>The original Linkworld LPH6-250WP with just 250 W in total. After more than twenty years of service, the veteran needed some rest!</figcaption>
</figure>

## A new home

<figure class="tall">
  <img src="{{ '/assets/images/posts/pentium-4/new-case.jpg' | relative_url }}" alt="A white and gray tower case on a wooden desk, seen from the front corner, with a CD-RW drive, a floppy drive, a retro inside sticker, and DFI and intel inside pentium 4 badges" loading="lazy">
  <figcaption>maeon's new face: one CD-RW drive, a floppy drive and the right stickers.</figcaption>
</figure>

I have to confess that the case is a small lie: it looks retro, but it's a modern one that I bought new from Skroutz,
the Greek online marketplace. It's a no-name midi tower, listed as the [RJA
253](https://www.skroutz.gr/s/57588393/RJA-253-Midi-Tower-Kouti-Ypologisti-Leyko.html), and the listing promises a
"modern design". Luckily, it doesn't look modern at all! It also came with its own power supply, but that was a no-name
too, so it went straight to recycling and the Chieftec took its place.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/build-inside.jpg' | relative_url }}" alt="Inside the finished PC: motherboard, cooler, graphics card, rounded IDE cables and a 350 W power supply" loading="lazy">
  <figcaption>The finished build, with rounded IDE cables and the 350 W Chieftec power supply.</figcaption>
</figure>

## The Fiat tires up close

**[Photo: the PC133 SDRAM stick(s), label visible]**

So, here they are, the famous Fiat tires! Plain old PC133 SDRAM, the same memory a Pentium III would have been happy
with a year earlier: 1 GB in three sticks, from Hynix, M.tec and Samsung.

And Intel knew very well that this was a compromise. Even on the day the i845 launched, Intel said that the i850 with
RDRAM "continues to provide the maximum Pentium 4 processor performance" [[3]](#ref-3). Only four months later, on
January 7, 2002, the 845 with DDR support (known as the 845D) arrived [[5]](#ref-5), and the SDRAM boards quietly
became the budget option of the budget option. And which one do I have? The "before" version, of course, the one you
bought if you couldn't wait four months!

## Why on earth SDRAM?

You may ask: why would Intel put its shiny new 2 GHz engine on tires from the Pentium III days? Well, we can say that
it wasn't really a choice, because three things pushed Intel there.

First, money. RDRAM was expensive. Like, really expensive. In March 2001, the cheapest 256 MB of PC800 RDRAM that
AnandTech could find cost $377. The same 256 MB of PC133 SDRAM cost $94.50, or just $66 if you could live with
slower timings [[7]](#ref-7). That's four to almost six times the price for the same amount of memory!

Second, a contract. Intel had signed a deal with Rambus, and according to The Register, its terms "forbade Intel
from releasing products based on competing memory technologies before the end of 2001" [[8]](#ref-8). Competing
memory, as in DDR. Intel said the contract had nothing to do with it [[13]](#ref-13), so let's call this one "reported, not proven".

Third, VIA. VIA didn't wait for anyone. It released its own DDR chipsets for the Pentium 4 without Intel's
license, and Intel took VIA to court on September 7, 2001 [[9]](#ref-9). That's three days before the i845
launched. Coincidence? I don't think so!

So, SDRAM wasn't the plan. It was, we may say, a spare set of tires, good enough to get the Ferrari out of the garage
while the real ones were stuck between lawyers and memory makers. And look how fast everything moved:

<figure>
<table>
  <thead><tr><th>Date</th><th>What happened</th><th class="num">Price</th></tr></thead>
  <tbody>
    <tr><td>November 20, 2000</td><td>The first Pentium 4 (1.5 GHz, Socket 423) <a href="#ref-10">[10]</a></td><td class="num">$819</td></tr>
    <tr><td>August 27, 2001</td><td>Pentium 4 at 1.9 and 2.0 GHz, and the new Socket 478 <a href="#ref-11">[11]</a></td><td class="num">$375 / $562</td></tr>
    <tr class="mine"><td>September 10, 2001</td><td>The Intel 845 chipset, with PC133 SDRAM <a href="#ref-3">[3]</a> <a href="#ref-14">[14]</a></td><td class="num">$42</td></tr>
    <tr><td>January 7, 2002</td><td>The Intel 845 with DDR <a href="#ref-5">[5]</a></td><td class="num">$39</td></tr>
    <tr><td>May 15, 2002</td><td>Celeron 1.7 GHz, the CPU of my donor PC <a href="#ref-6">[6]</a></td><td class="num">$83</td></tr>
  </tbody>
</table>
<figcaption>Table 2: From the first Pentium 4 to the 845 with DDR. Prices are Intel's, per 1,000 chips. Socket 423 lasted less than a year.</figcaption>
</figure>

## How bad was it back then?

In December 2001, Tom's Hardware ran the test I would have loved to run back then: one 2 GHz Pentium 4, moved from
board to board, on every chipset of the day [[4]](#ref-4). Same engine, different tires. Here's what came out:

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/memory-bandwidth.svg' | relative_url }}" alt="Bar chart of memory bandwidth with a Pentium 4: 659 MB/s on the i845 with PC133 SDRAM, 1,144 on the i845 with DDR266 and 1,588 on the i850 with PC800 RDRAM, measured by Tom's Hardware in 2001, and 621 MB/s on maeon in 2026. Dashed lines mark the PC133 peak of 1,066 MB/s and the Pentium 4 bus at 3,200 MB/s." loading="lazy">
  <figcaption>Memory bandwidth with a Pentium 4, measured by Tom's Hardware in 2001 <a href="#ref-4">[4]</a>, and maeon in 2026. Tom's used Sandra and I used STREAM, so the two numbers are close relatives, not twins.</figcaption>
</figure>

Look at that! The i850 with RDRAM moved almost two and a half times more data than the i845 with PC133. And here's the
funny part: in the CPU test, all three boards scored almost the same, 2,442, 2,462 and 2,456 points in Dhrystone
[[4]](#ref-4). So there was nothing wrong with the engine, it was the tires! And what about my own board, 25 years
later? 621 MB/s. Once a Fiat tire, always a Fiat tire!

OK, but what did that mean in practice? Games, of course:

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/quake3-640.svg' | relative_url }}" alt="Bar chart of Quake III Arena at 640 by 480 with a Pentium 4 2.0 GHz: 190.4 frames per second on the i845 with PC133 SDRAM, 240.3 on the i845 with DDR266 and 253.4 on the i850 with PC800 RDRAM." loading="lazy">
  <figcaption>Quake III Arena at 640×480 with the same Pentium 4 2.0 GHz on each chipset, measured by Tom's Hardware in 2001 <a href="#ref-4">[4]</a>.</figcaption>
</figure>

In Quake III, the i845 lost a quarter of the frames compared to the i850. DivX encoding was 24% slower, and even
office work lost 9% [[4]](#ref-4). Back in July 2001, before the i845 was even out, Tom's Hardware had put it more
bluntly: a 1.7 GHz Pentium 4 on the i845 performed like a 1.4 or 1.5 GHz Pentium 4 on the i850, or like an Athlon
at 1.2 GHz [[12]](#ref-12). So you paid for 1.7 GHz and drove home with 1.4. Ouch!

## First boot

The first time I pressed the power button, there was no screen attached, so there was no logo to admire and no memory
count to watch. I just listened, and then... beep! If you had a PC back then, you know that sound: the machine has
checked itself and it's ready to go. It was alive!

Once I attached a screen, the BIOS got everything right: the 1.9 GHz Pentium 4 and the full 1 GB of memory. I also
replaced the CMOS battery.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/post-screen.jpg' | relative_url }}" alt="A beige EIZO FlexScan L767 monitor showing the Award BIOS startup screen: Intel Pentium 4 1.90GHz (100x19.0), memory test 1048576K OK, and the BIOS date 09/25/2001 at the bottom" loading="lazy">
  <figcaption>maeon on my EIZO FlexScan L767, a beige LCD monitor that I think suits it perfectly. The startup screen shows the 1.9 GHz Pentium 4, all 1,048,576 KB of memory, and the BIOS date in the bottom corner.</figcaption>
</figure>

The BIOS has its own story to tell, too. It's an Award BIOS dated September 25, 2001, just two weeks after the i845
launched. You won't see it on the screen, but if you ask the BIOS from Linux who made this PC, after all these years
it still answers "infoquest", the company behind the Quest Xpand!

And then, on the very same screen, a motherboard from 2001 starts a Linux from 2026!

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/grub-screen.jpg' | relative_url }}" alt="The beige EIZO FlexScan L767 monitor showing the GNU GRUB boot menu, with six antiX-26 entries over a black and white antiX logo" loading="lazy">
  <figcaption>From the BIOS to antiX 26: the boot menu, a few seconds after the startup screen.</figcaption>
</figure>

## So, how fast is it?

Let's start with the tires, of course. I ran STREAM, the standard memory bandwidth test, under Linux, and its best
result was about 620 MB/s. The Pentium 4's front-side bus can move 3.2 GB/s, and even PC133 itself is rated at 1.06
GB/s, so the memory delivers less than a fifth of what the CPU could take. Is my board just old and tired? No! In
2001, Tom's Hardware measured 659 MB/s on an i845 with PC133 [[4]](#ref-4), so 25 years later the board does almost
exactly what it did when it was new.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/stream.png' | relative_url }}" alt="A terminal window showing STREAM results on maeon: Copy 508.6, Scale 529.3, Add 626.5 and Triad 620.9 MB/s">
  <figcaption>STREAM on maeon: about 620 MB/s, the Fiat tires in numbers.</figcaption>
</figure>

| Test (antiX, median of 3 runs) | Result |
|---|---|
| STREAM Triad, memory bandwidth | 621 MB/s |
| 7-Zip, compression and decompression | 688 MIPS |
| Pi to 3,000 digits with bc | 25.3 s |
| Compiling Lua 5.4.7 | 83.9 s |
| OpenSSL AES-128 | 80.9 MB/s |
| Disk, writing and reading 1 GB | 76 / 88 MB/s |

But where exactly do the Fiat tires start? To find out, I ran a small test of my own: the same STREAM-style
calculation, starting with data so small it fits inside the CPU, and growing it until it only fits in the RAM.

<figure>
  <img src="{{ '/assets/images/posts/pentium-4/cache-curve.svg' | relative_url }}" alt="Line chart of memory bandwidth on maeon against data size: about 9,000 MB/s while the data fits in the 256 KB L2 cache, then a sharp drop to about 560 MB/s once it has to come from the PC133 SDRAM." loading="lazy">
  <figcaption>Memory bandwidth on maeon as the data grows. Inside the Pentium 4's 256 KB L2 cache, about 9,000 MB/s. From the PC133 SDRAM, about 560 MB/s.</figcaption>
</figure>

There's the whole story in one line! As long as the data fits in the Pentium 4's 256 KB cache, it flies at about 9,000
MB/s, and the moment it doesn't, it falls off a cliff to about 560 MB/s. That's 16 times slower! In other words, the
Ferrari runs fine on its own fuel tank, but every trip to the RAM is a trip down the country road.

You can see it in 7-Zip too. With a small dictionary that fits in the cache, compression ran at 947 MIPS. With a
big one that lives in the RAM, it dropped to 684. Decompression, which doesn't need much memory, didn't care at all.

And one more bottleneck I didn't expect: the disk. The SSD sits behind a
[StarTech IDE-to-SATA adapter](https://www.skroutz.gr/s/30073213/StarTech-IDE-to-SATA-HDD-ODD-Adapter.html). The adapter
can go up to 133 MB/s, but the board's IDE controller tops out at 100 MB/s (ATA/100). So my modern SSD wrote at 76 MB/s
and read at 88 MB/s. Not bad, but that's an SSD wearing Fiat tires too!

And then we have the graphics card, which was a story of its own. In Windows 98, the Radeon 9550 runs perfectly with
ATI's own driver. On modern Linux? Not so much, because its 3D never makes it to the screen. The open-source driver
messes up the desktop over AGP until you tell it to treat the card like a plain PCI card, and even then current Linux
can draw 3D on the card but can't show it in a window, so every 3D program falls back to the CPU. The poor Pentium 4
had to draw glxgears on its own, at about 70 frames per second. If you have any clue why this is
happening, [write to me](mailto:{{ site.email }})!

## Verdict

So, was it worth it in 2001? If you wanted a big number on the box, yes! If you wanted the speed you paid for, well,
no. For office work you lost 9%, and we can say that you could live with that. But in Quake III you left a quarter of
your frames on the road, and a 1.7 GHz Pentium 4 could end up next to an Athlon at 1.2 GHz. And the worst part? You
only had to wait four months. In January 2002 the same chipset came with DDR, for $3 less [[5]](#ref-5) [[14]](#ref-14).
Thanks Intel!

And in 2026? I love it! A fast PC with no weak spots is just a fast PC, but this one has a single, huge, honest
mistake, and you can measure it: 9,000 MB/s inside the processor, 560 outside. For €30, that's the best lesson about
memory you can buy, and I got to keep both kidneys. The Ferrari still runs, just don't ask it to take the corners!

This is the first post in a series, and I will change one part at a time. Next comes the flagship itself: the 2.0 GHz
Pentium 4, the $562 one, on the same board and the same Fiat tires. That's 5% more engine (and 50% more money).
Will we feel any of it?

The numbers behind the charts of this post are [on GitHub](https://github.com/nikoscham/nikoschamakos.eu/tree/main/figures/pentium-4).

## References

<ol class="references">
  <li id="ref-1">Anand Lal Shimpi, "<a href="https://web.archive.org/web/20130518115518/http://www.anandtech.com/show/818/3">Intel Pentium 4 2.0GHz: The clock strikes two</a>", page 3: Very Aggressive Pricing. AnandTech, August 27, 2001 (Wayback Machine copy).</li>
  <li id="ref-2">Anand Lal Shimpi, "<a href="https://web.archive.org/web/20150928203916/http://www.anandtech.com/show/818/2">Intel Pentium 4 2.0GHz: The clock strikes two</a>", page 2: Socket-478. AnandTech, August 27, 2001 (Wayback Machine copy).</li>
  <li id="ref-3">Eric Grevstad, "<a href="https://www.internetnews.com/it-management/intel-officially-releases-i845-chipset/">Intel Officially Releases i845 Chipset</a>". InternetNews, September 10, 2001.</li>
  <li id="ref-4">"<a href="https://www.tomshardware.com/reviews/intel-ddr,403-9.html">Intel Goes DDR – Do We Really Care?</a>", pages 6–11 (memory bandwidth on page 9). Tom's Hardware, December 17, 2001.</li>
  <li id="ref-5">Intel, <a href="https://web.archive.org/web/20250708210000/https://www.intel.com/pressroom/archive/releases/2002/20020107comp.htm">press release on the Pentium 4 2.2 GHz and the 845 chipset with DDR support</a>. January 7, 2002 (Wayback Machine copy).</li>
  <li id="ref-6">Intel, <a href="https://web.archive.org/web/20251005011325/https://www.intel.com/pressroom/archive/releases/2002/20020515comp.htm">press release on the Celeron 1.70 GHz</a>. May 15, 2002 (Wayback Machine copy).</li>
  <li id="ref-7">"<a href="https://web.archive.org/web/20240903211133/https://www.anandtech.com/show/727/2">Weekly Memory &amp; Motherboard Price Guide: March 2001 1st Edition</a>", page 2. AnandTech, March 2, 2001 (Wayback Machine copy).</li>
  <li id="ref-8">Tony Smith, "<a href="https://www.theregister.com/2001/09/17/intel_renews_rambus_patent_licence/">Intel renews Rambus patent licence</a>". The Register, September 17, 2001.</li>
  <li id="ref-9">"<a href="https://www.computerweekly.com/news/2240042277/Intel-sues-Via-over-P4-chipsets">Intel sues Via over P4 chipsets</a>". Computer Weekly, September 2001.</li>
  <li id="ref-10">Richard Richtmyer, "<a href="https://web.archive.org/web/20011009124735/http://money.cnn.com:80/2000/11/20/technology/intel/">Intel rolls out Pentium 4</a>". CNNfn, November 20, 2000 (Wayback Machine copy).</li>
  <li id="ref-11">Intel, <a href="https://web.archive.org/web/20250708151503/https://www.intel.com/pressroom/archive/releases/2001/20010827comp.htm">press release on the Pentium 4 at 2 GHz</a>. August 27, 2001 (Wayback Machine copy).</li>
  <li id="ref-12">"<a href="https://web.archive.org/web/20260904134142/https://www.tomshardware.com/reviews/brookdale,340-10.html">First Look At Brookdale – Intel's Upcoming 845 Chipset</a>", page 10. Tom's Hardware, July 2, 2001 (Wayback Machine copy).</li>
  <li id="ref-13">Douglas F. Gray, "<a href="https://www.computerworld.com/article/1354884/amd-intel-up-the-ante-on-desktop-speed.html">AMD, Intel up the ante on desktop speed</a>". Computerworld, January 7, 2002.</li>
  <li id="ref-14">"<a href="https://pc.watch.impress.co.jp/docs/article/20010911/intel.htm">Intel officially announces the 845 chipset with SDRAM support for the Pentium 4</a>" (in Japanese), for the price of $42. PC Watch, September 11, 2001.</li>
</ol>


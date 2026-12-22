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
was being introduced alongside the 1.9 and 2 GHz processors. Everything was set
for the 2 GHz era. However, the tech industry didn't think enough about how to
make these things affordable before they started selling them! We had a Ferrari
engine, and we needed the best tires we could find, but since we had already
blown our budget on the engine, what was left for the average desktop user was
the humble Intel 845 chipset with the old and trusted PC133 SDRAM. For those who
had a larger budget, the best solution (and the most appropriate) was the i850
platform with RDRAM. Yes, Rambus RAM! I kept reading about that mysterious piece
of hardware in tech magazines at the time, but I thought it was some kind of
exotic bird! Never had one, so I stuck with the low-budget Ferrari!

| Processor           | Socket    | Launch         | Price (per 1,000 units) |
| ------------------- | --------- | -------------- | ----------------------- |
| Pentium 4 1.9 GHz   | 423 / 478 | August 2001    | $375                    |
| Pentium 4 2.0 GHz   | 423 / 478 | August 2001    | $562                    |

*Table 1: Intel's 2 GHz-class Pentium 4 processors at launch.*

<!-- TODO: verify the launch prices against a period source (Intel price list or a 2001 review) before publishing. -->

So, say hi to the Ferrari with Fiat tires! This unholy creature here is a DFI
NB32-SL dating back to 2001. It has the then-new Socket 478 for the latest
Pentium 4 CPUs, but it strangles them because it uses slow, slow, and slow
SDRAM. Does it run? Yes! Can I flex about my PC running at 2 GHz in the early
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

## Meet the machine

**[Photo: the whole PC, case open, from the front]**

<!-- TODO: fill in the real parts. Leave a row out if you don't know it. -->

| Part          | What's inside                      |
| ------------- | ---------------------------------- |
| Motherboard   | DFI NB32-SL (Intel 845)            |
| CPU           | TODO: Pentium 4 model and clock    |
| Memory        | TODO: size and sticks of PC133     |
| Graphics      | TODO                               |
| Storage       | TODO                               |
| Power supply  | TODO                               |
| OS            | TODO                               |

**[Photo: the motherboard, top-down, with Socket 478 and the DIMM slots visible]**

The board itself is a typical early Socket 478 design. TODO: two or three things you notice when you look at it:
the layout, the slots, the capacitors, the colors, anything that screams 2001.

**[Photo: close-up of the CPU in Socket 478, or the cooler on top of it]**

TODO: which Pentium 4 sits in the socket. Was it a 180 nm Willamette with 256 KB of L2 cache, or one of the later
130 nm Northwoods with 512 KB? The early Socket 478 boards ran both, so this one could go either way.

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
- a CPU-only test, where the 2 GHz clock gets to shine
- a game or a 3D benchmark from the era, where both matter

**[Photo or screenshot: the benchmark results]**

## Verdict

TODO: your verdict. Was it worth it in 2001? Is it fun in 2026?

This is the first machine in a series. TODO: one line teasing the next PC.


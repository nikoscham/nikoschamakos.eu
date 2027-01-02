---
layout: post
title: "I Bought My 2011 Laptop Again"
description: "My first laptop cost me €676 in 2011. I loved it so much that I bought a second one for €60, and now I want to make it faster than mine ever was."
date: 2027-02-19
tags: [old hardware, benchmarks, linux]
image: /assets/images/posts/dell-n5010/original-board.jpg
---

In May 2011, I bought a laptop with my own money for the first time. It was a Dell Inspiron N5010 with an Intel Core
i5-480M, and it cost me €676. I was in my final year at university, so for me that was a serious amount of money! It
carried me through my diploma thesis, and then it followed me into my PhD. Around 2017 I moved on to something more
modern, and the Dell retired.

Now I have bought another one. Same model, sixteen years later, for €60. Why? Well, we can say that it's a love story,
and like all good love stories, it has some broken bones in it.

## The first time it died

In 2025, I tried to turn my old laptop on again, and... nothing. Dead. The culprit was the graphics chip, which is
soldered onto the motherboard, so you can't just replace it like in a desktop PC.

<figure class="tall">
  <img src="{{ '/assets/images/posts/dell-n5010/original-board.jpg' | relative_url }}" alt="The green motherboard of a Dell Inspiron N5010 on a white table, with an empty white processor socket in the middle and the graphics chip at the top" loading="lazy">
  <figcaption>The original board of my N5010, out of the laptop. The white square is the empty processor socket, and the chip near the top is the Radeon that died.</figcaption>
</figure>

A normal person would recycle it at this point. I found a replacement motherboard for €36, moved my old i5 onto it, and
the transplant was successful! The laptop was alive again, running a modern Linux.

<figure>
  <img src="{{ '/assets/images/posts/dell-n5010/board-swap.jpg' | relative_url }}" alt="An open Dell Inspiron N5010 without its keyboard and palm rest, showing the green motherboard, the fan and a Kingston SSD, with a screwdriver next to it" loading="lazy">
  <figcaption>The transplant, in April 2025. To reach the processor of this laptop, you have to take almost everything else out first.</figcaption>
</figure>

## The second time it (almost) died

And then it fell off a chair.

It still works! But several of its plastic parts broke, and every time I look at it, I see the cracks and not the laptop.
So I bought replacement plastics for it. They arrived, and they were not in good shape either. My OCD hit red!

**[Photo: the broken plastics of the old N5010, and the replacements]**

I could live with a slow N5010. I could live with an old N5010. But a broken N5010? No, I couldn't stand it. I wanted a
perfect one.

## €60, from Romania

I found it on Vinted: a blue N5010 with a Core i5, 4 GB of RAM, a dedicated Radeon and its charger. The listing said
that it was "perfectly functional" and in good condition. I offered €40, because after all it's a very old laptop with
4 GB of RAM. The seller said that €60 was the last price. I thought about it for... OK, I didn't think about it at all.
I paid the €60, plus fees and shipping.

So that's less than a tenth of what I paid for the first one. And two weeks later, this arrived:

**[Photo: the parcel, with the label covered]**

**[Photo: the blue N5010 out of the parcel, lid closed]**

**[What was my first reaction? Is it as good as in the listing? Any scratches, missing screws, a loose hinge?]**

## Does it work?

**[First boot: what happened, as it happened]**

Here is what was inside:

| Part      | What's inside                                   |
| --------- | ----------------------------------------------- |
| Processor | **[Core i5, exact model]**                      |
| Memory    | 4 GB DDR3, **[one stick or two?]**              |
| Graphics  | **[ATI Mobility Radeon HD, exact model]**       |
| Storage   | **[120 GB, SSD or HDD, model]**                 |
| Screen    | 15.6", 1366×768                                 |
| Battery   | **[does it still hold a charge? how long?]**    |
| Charger   | **[65 W or 90 W]**                              |

I didn't touch the seller's disk. I put in an SSD of my own and installed Linux Mint **[version]**, and then I ran the
first benchmark with everything else exactly as it came out of the parcel.

## The plan

Now for the fun part. My drawer has two things that fit this laptop: some DDR3 memory, and an Intel Core i7-740QM.
I found the i7 on eBay, from a seller in China, for about €8 with free shipping.
Notebookcheck lists its original price at $546 [[1]](#ref-1)! The listing says that it's new. A new processor from 2010,
for the price of two souvlakia? Let's say that I'll believe it when it starts.

On paper, that processor is a big step up for a laptop like this: four cores and eight threads, instead of two and four.
But there's a catch, or actually three.

First, heat. The i7 is rated at 45 W [[1]](#ref-1), and the i5 that Dell put in this laptop at 35 W. It's the same small
fan and the same single copper pipe, with 10 W more to get rid of. And that pipe isn't even only for the processor: it
cools the Radeon too, the chip that died in my first laptop!

<figure class="tall">
  <img src="{{ '/assets/images/posts/dell-n5010/heatsink.jpg' | relative_url }}" alt="The motherboard of a Dell Inspiron N5010 on a black surface, with two memory sticks and one copper heat pipe that runs from the processor, over the graphics chip, to a small fan" loading="lazy">
  <figcaption>The replacement board of my old N5010, with its cooler on. One copper pipe starts at the processor, passes over the graphics chip and ends at the fan. That's all the cooling there is.</figcaption>
</figure>

Second, graphics. This i7 has no graphics inside it, so it can only work in an N5010 with a separate Radeon. In the
version with Intel graphics, you would get a black screen.

Third, nobody seems to agree on whether it works at all! In one thread on Dell's own forum, a Dell employee says that you
can't fit an i7 in the N5010. A few hours later, another member answers that Dell seems to have sold this model with
exactly the i7-740QM. And the owner who asked? They tried the very similar i7-720QM, and the laptop didn't
start. A year later the same person came back with one line: "i ve bought another i7 720qm and it works" [[2]](#ref-2).

I have never tried this i7, not even in my old N5010. So, will it start?

I will change one thing at a time, so that we know who deserves the credit:

| Run | Processor              | Memory                |
| --- | ---------------------- | --------------------- |
| 1   | Core i5, as it arrived | 4 GB, as it arrived   |
| 2   | Core i5                | **[8 GB]**            |
| 3   | Core i7-740QM          | **[8 GB]**            |

## Step 1: more memory

The memory is the easy part: one cover at the bottom of the laptop, two slots, one minute.

**[Photo: the memory slots, before and after]**

But more memory is not always faster memory. The processor can read from two sticks at the same time, so what matters for
speed is how many sticks there were in the first place. **[If it came with one stick: this is where the bandwidth should
jump. If it came with two: the bandwidth should stay the same, and only programs that need more than 4 GB will notice.]**

**[Result: STREAM before and after]**

## Step 2: the i7

The processor is not the easy part. Everything has to come out: the keyboard, the palm rest, the motherboard itself, and
then the heatsink.

**[Photo: the i5 and the i7 side by side]**

**[Photo: the i7 in the socket, before the heatsink goes back]**

While I was there, I also cleaned the fan and put new thermal paste on the processor and the graphics chip. This means
that the temperatures of run 3 have a small advantage: part of the difference comes from the paste and not from the i7.

**[And then I pressed the power button. What happened?]**

## So, how much faster is it?

<div class="gallery" aria-label="Benchmark charts">
  <figure>
    <img src="{{ '/assets/images/posts/dell-n5010/7zip.svg' | relative_url }}" alt="[Placeholder chart: 7-Zip with 1 thread and with all threads, for the three runs. Describe the results here.]" width="720" height="244" loading="lazy">
    <figcaption><strong>[Placeholder: 7-Zip with 1 thread and with all threads. Write the caption when the numbers are in.]</strong></figcaption>
  </figure>
  <figure>
    <img src="{{ '/assets/images/posts/dell-n5010/stream.svg' | relative_url }}" alt="[Placeholder chart: STREAM Triad memory bandwidth, for the three runs. Describe the results here.]" width="720" height="244" loading="lazy">
    <figcaption><strong>[Placeholder: STREAM Triad memory bandwidth. Write the caption when the numbers are in.]</strong></figcaption>
  </figure>
  <figure>
    <img src="{{ '/assets/images/posts/dell-n5010/feascript.svg' | relative_url }}" alt="[Placeholder chart: FEAScript simulations per minute, for the three runs. Describe the results here.]" width="720" height="244" loading="lazy">
    <figcaption><strong>[Placeholder: FEAScript simulations per minute. Write the caption when the numbers are in.]</strong></figcaption>
  </figure>
  <figure>
    <img src="{{ '/assets/images/posts/dell-n5010/glmark2.svg' | relative_url }}" alt="[Placeholder chart: glmark2 graphics score, for the three runs. Describe the results here.]" width="720" height="244" loading="lazy">
    <figcaption><strong>[Placeholder: glmark2 graphics score. Write the caption when the numbers are in.]</strong></figcaption>
  </figure>
  <figure>
    <img src="{{ '/assets/images/posts/dell-n5010/temperature.svg' | relative_url }}" alt="[Placeholder chart: the hottest processor temperature, for the three runs. Describe the results here.]" width="720" height="244" loading="lazy">
    <figcaption><strong>[Placeholder: the hottest processor temperature. Write the caption when the numbers are in.]</strong></figcaption>
  </figure>
</div>

| Test (Linux Mint, median of 3 runs)   | As it arrived | + memory | + i7  |
| ------------------------------------- | ------------- | -------- | ----- |
| STREAM Triad, memory bandwidth (MB/s) | **[ ]**       | **[ ]**  | **[ ]** |
| 7-Zip, 1 thread (MIPS)                | **[ ]**       | **[ ]**  | **[ ]** |
| 7-Zip, all threads (MIPS)             | **[ ]**       | **[ ]**  | **[ ]** |
| Compiling Lua 5.4.7, all threads (s)  | **[ ]**       | **[ ]**  | **[ ]** |
| FEAScript, one simulation (s)         | **[ ]**       | **[ ]**  | **[ ]** |
| FEAScript, simulations per minute     | **[ ]**       | **[ ]**  | **[ ]** |
| glmark2, graphics                     | **[ ]**       | **[ ]**  | **[ ]** |
| Hottest processor temperature (°C)    | **[ ]**       | **[ ]**  | **[ ]** |
| Clock speed after 10 minutes (GHz)    | **[ ]**       | **[ ]**  | **[ ]** |

FEAScript is my own project, a library that runs engineering simulations in JavaScript. I did my diploma thesis on this
laptop model, so it's only fair to give it some engineering work again! The version I used solves each problem on one
core, so four cores can't make one simulation faster. But they can run more simulations at the same time, and this is what
the second number counts.

And because I ran the same simulation on other computers too, we can put the Dell in its place in history:

| The same simulation (a cooling fin, 320×160 mesh) | Year | Time (s) |
| ------------------------------------------------- | ---- | -------- |
| Pentium 4 1.9 GHz, my Ferrari with Fiat tires     | 2001 | 41.0     |
| Dell N5010, Core i5                               | 2010 | **[ ]**  |
| Dell N5010, Core i7-740QM                         | 2010 | **[ ]**  |
| Intel N100, a small mini PC                       | 2023 | 4.7      |
| Ryzen 5 9600X, my main PC                         | 2024 | 1.8      |

**[What surprised me? Did the i7 keep its speed when it got hot, or did it slow down? Was the i5 faster at anything?]**

## Verdict

**[Is it a laptop I can really use in 2027? For what? Was the i7 worth the work, or was the memory enough?]**

And the old one? I'm not throwing it away, of course! Its plastics are broken, but its motherboard is fine, and a
motherboard doesn't need a laptop around it. So I'm designing a case for it, to 3D print it and turn it into a mini PC.
But that's a story for another post.

<figure>
  <img src="{{ '/assets/images/posts/dell-n5010/mini-pc-case.png' | relative_url }}" alt="3D drawing of a flat gray case with a large window and hexagonal vents in its lid, lifted to show a green laptop motherboard inside" loading="lazy">
  <figcaption>The next life of the old N5010: its motherboard in a 3D printed case. For now, it only exists on my screen.</figcaption>
</figure>

Could I have bought something faster for the same money? Of course! But it wouldn't be an N5010. Do you also have a piece
of tech that you can't let go? [Write to me](mailto:{{ site.email }})!

## References

<ol class="references">
  <li id="ref-1">"<a href="https://www.notebookcheck.net/Intel-Core-i7-740QM-Notebook-Processor.31146.0.html">Intel Core i7-740QM Notebook Processor</a>". Notebookcheck.</li>
  <li id="ref-2">"<a href="https://www.dell.com/community/Laptops-General-Read-Only/n5010-processor-upgrade/td-p/5034542">N5010 processor upgrade</a>". Dell Community, September 2016 to August 2017.</li>
</ol>

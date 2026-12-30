---
layout: post
title: "The Twin Who Counts Backwards: Debian, MIPS and Guns, Germs, and Steel"
description: "Wheat spread fast from east to west and slowly from north to south. Do programs do the same between processors? I checked with 20 years of Debian."
date: 2027-01-22
---

In *Gulliver's Travels*, two nations go to war over a very serious question: from which end should you break a boiled egg?
The Big-Endians want the big end, the Little-Endians want the little one, and nobody is willing to discuss it. In April 1980,
the computer engineers were having more or less the same war. Some of them stored a number in memory starting from its big
end, the others started from the little end, and each side was sure that the other one was crazy. Danny Cohen tried to stop
them. He borrowed the two names from the book, and he gave his paper the best title in the history of computer science, "On
Holy Wars and a Plea for Peace" [[2]](#ref-2). Well, there was no peace. The PC simply won, and since the PC starts from
the little end, almost everybody else had to follow.

Now let's go some thousands of years back. If you read my post about the [console wars]({{ '/2027/01/08/console-wars-head-start.html' | relative_url }}),
you already know that I'm reading *Guns, Germs, and Steel* by Jared Diamond, and that his head start didn't survive the PlayStation. But I
left one idea half finished there, and it's my favorite one, the axis. Eurasia is wide while the Americas are tall [[1]](#ref-1). If you take
your wheat and walk east or west, the climate stays more or less the same and the wheat keeps growing. If you walk north
or south, the same wheat meets the wrong seasons and needs a very long time to adapt. So the farmers of
Eurasia had a highway, and the farmers of the Americas had a country road full of bumps. And while I was reading about
the poor wheat, I thought: wait a minute, I know this problem! It's called porting!

A program also has a home, the processor it was written on. Take it to a similar processor and it just runs. Take it to a
different one and it may need some work, or it may never arrive at all. So, does software have an east–west axis too?
And can we measure it? Well, let's see.

## Meet the twins

To do this properly we need two processors that are the same in everything, except for the "climate". It sounds like too
much to ask, but Debian Linux had almost exactly that for years: `mips` and `mipsel`. Same family of chips, same
operating system, same programs. Their only real difference is the one from the war of 1980. Think of the number 1234:
`mips` writes it as we do, 1-2-3-4, while `mipsel` starts from the little end and writes 4-3-2-1. (The real thing works
with bytes and not with digits, but you get the idea.) Even the name is a joke, because the `el` at the end is "little
endian" written backwards. Yes, really!

But be careful here! For us, `mipsel` is the strange one, the twin who counts backwards. But the PC counts
backwards too, and most programs are written on a PC! So `mipsel` lives on the same latitude as our PCs, and it's the
normal-looking `mips` that lives somewhere up north, in the cold. If a programmer makes a small mistake with the order of
the bytes, on `mipsel` nobody will ever notice, while on `mips` the program falls on its face.

<figure>
  <img src="{{ '/assets/images/posts/software-axis/sgi-indy.jpg' | relative_url }}" alt="A flat, bright blue desktop computer with the Silicon Graphics logo and the name Indy on the front." loading="lazy">
  <figcaption>A citizen of the cold north: the Silicon Graphics Indy, a MIPS workstation from 1993 that could run the <code>mips</code> version of Debian. Photo: <a href="https://commons.wikimedia.org/wiki/File:Silicon_Graphics_Indy.jpg">Bilby</a>, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>.</figcaption>
</figure>

There is also a second pair, `ppc64el` and `s390x`, both from the expensive world of IBM servers. They count in opposite
directions too, but they are more like distant cousins than twins, so I trust them less.

## Twenty years of package lists

Debian never throws anything away, so its old releases are still online [[3]](#ref-3). I took the package lists of 11 of
them, from sarge (2005) to trixie (2025), about 400 MB of compressed text, and for every program that existed for a normal
PC I asked a very simple question: is it there for the other processor too? The rules of the game were written down before
opening the lists, because if you're allowed to choose the rules afterwards, you will always find something!

<figure>
<table>
  <thead><tr><th></th><th class="num">Like a PC</th><th class="num">The other way</th></tr></thead>
  <tbody>
    <tr class="mine"><td>First pair</td><td class="num">mipsel</td><td class="num">mips</td></tr>
    <tr><td>New programs, 2007–2019</td><td class="num">13,469</td><td class="num">13,469</td></tr>
    <tr><td>There from their first release</td><td class="num">92.95%</td><td class="num">92.04%</td></tr>
    <tr class="mine"><td>Second pair</td><td class="num">ppc64el</td><td class="num">s390x</td></tr>
    <tr><td>New programs, 2015–2025</td><td class="num">13,063</td><td class="num">13,063</td></tr>
    <tr><td>There from their first release</td><td class="num">94.76%</td><td class="num">92.26%</td></tr>
  </tbody>
</table>
<figcaption>Table 1: How many of the new programs were available on each processor in the same release in which they first appeared for the PC.</figcaption>
</figure>

Does the axis exist? Yes! Is it big? Not at all! We are talking about less than one percent between the twins. But
percentages can be misleading, so let's try to turn them into something that we can compare with the good old wheat. Let's
say that programs arrive at a steady rate, like rain filling a bucket. If a share *p* of them has arrived after some
time, then the rate is proportional to −ln(1 − *p*), and the strength of the axis is just one rate divided by the other:

- for `mipsel` we have −ln(1 − 0.9295) = 2.65
- for `mips` we have −ln(1 − 0.9204) = 2.53
- and the axis is 2.65 / 2.53 = **1.05**

So programs reach the "northern" twin about 5% more slowly. Is it just luck? I don't think so, because if we pick the
programs again at random and repeat the calculation 2,000 times, 95% of the answers fall between 1.04 and 1.06. For the
IBM cousins the number is 1.15. The rule was to call the axis large from 1.25 and up, so what we have here is, we may
say, the humble axis. The low-budget version!

## What would the wheat say?

I have also been playing with a model of farmers who carry their crops into a new climate, while the crops adapt a little
bit every year [[4]](#ref-4). There, the strength of the axis depends on one thing above all: how fast the crop adapts.

<figure>
<table>
  <thead><tr><th>The crop closes half the gap to the new climate in</th><th class="num">Strength of the axis</th></tr></thead>
  <tbody>
    <tr><td>10 years</td><td class="num">1.0003</td></tr>
    <tr class="mine"><td>140 years <span class="note">(Debian would be here)</span></td><td class="num">1.05</td></tr>
    <tr><td>200 years</td><td class="num">1.10</td></tr>
    <tr><td>500 years</td><td class="num">1.50</td></tr>
  </tbody>
</table>
<figcaption>Table 2: My calculation, for a crop that tolerates 5 °C, farmers who advance 1.1 km per year, and a climate that changes by 0.7 °C every 100 km. A strength of 1.5 means that the crop moves 1.5 times faster from east to west than from north to south.</figcaption>
</figure>

Of course a processor isn't a field, so don't take the 140 years too seriously. What matters is the direction. A crop that
adapts slowly has a strong axis, and a crop that adapts fast has practically none. And how does a program adapt so fast?
It has help! Debian runs a whole network of machines that take the source code of each program and build it automatically,
once for every processor [[5]](#ref-5). Imagine a farmer with an army of robots, who plants every seed in every climate of
the planet and gets a message when something doesn't grow. With an army like that, who cares about the latitude?

## The plot thickens

At this point I could go home happy with my humble axis. However, I also counted the programs that exist on one twin and
not on the other, and things got a lot more interesting.

<figure>
  <img src="{{ '/assets/images/posts/software-axis/gap.svg' | relative_url }}" alt="Column chart of programs available on mipsel but not on mips, by Debian release: 7 in 2007, 3 in 2009, 30 in 2011, 34 in 2013, 53 in 2015, 71 in 2017 and 104 in 2019. The part that needs another missing program grows from 0 to 51." loading="lazy">
  <figcaption>Programs that were available on mipsel but not on mips, its northern twin. In the opposite direction the count never passed 9.</figcaption>
</figure>

Look at that! In 2009 the twins were practically equal, with just 3 programs missing only from the northern one. Ten years
later there were 104, and only 4 the other way around. Debian itself didn't even double in size during that time, while the
gap became more than thirty times bigger. What happened? Did programmers forget how to count?

Not really. If you look at the names of the 104 programs, you don't find 104 different stories. You find families. The
biggest one hangs from a single package called Qt WebEngine, which is a web browser engine that other programs put inside
their own windows. It never made it to `mips`. So KMail didn't make it either, because it needs the browser engine just
to show you an e-mail (yes, that's where we are now!). Neither did the Falkon browser or the Nextcloud client. In
total, 26 programs were waiting behind that one closed door, and another 13 were waiting behind Mono, which runs programs
made for Microsoft's .NET.

In 2009, not a single one of the missing programs was waiting for another missing program. In 2019, 51 of the 104 were.
There may have been nothing wrong with them at all. They were just stuck in traffic behind a broken truck! If you have
ever tried to install something modern on an old PC, you know the feeling very well: you want one small program, and it
wants half of the internet.

The IBM cousins tell the same story, with an even stranger villain. In 2025 there were 324 programs missing only from
`s390x`, and the biggest family there is AMD's software for doing calculations on graphics cards. Then again, `s390x` is a
mainframe, and I don't think that many people are trying to flex about the graphics card of their mainframe!

This is my favorite part, and it wasn't in the plan. One program alone crosses the border easily. But programs lean on
other programs, a little more every year, and when one brick is missing, the whole wall is missing. Diamond says something
similar about farming: wheat alone doesn't make a civilization. You need the whole package!

## Late, or never?

There is one more thing I wanted to know. When a program is late, is it just slow, or is it never coming? The trick is to
watch what happens with time. If all the late programs are simply slow, then about the same share of them should arrive with
every new release. If some of them are really stuck, then the easy ones arrive first, and after that, silence.

<figure>
<table>
  <thead><tr><th>Of the programs still missing</th><th class="num">mipsel</th><th class="num">mips</th><th class="num">ppc64el</th><th class="num">s390x</th></tr></thead>
  <tbody>
    <tr><td>Arrived one release later</td><td class="num">33%</td><td class="num">34%</td><td class="num">37%</td><td class="num">35%</td></tr>
    <tr><td>Of the rest, arrived in the next one</td><td class="num">28%</td><td class="num">27%</td><td class="num">15%</td><td class="num">16%</td></tr>
  </tbody>
</table>
<figcaption>Table 3: What happens to the late programs. Debian releases come about every two years.</figcaption>
</figure>

For the MIPS twins the share hardly falls, so their programs were mostly slow and not stuck. The bus does come, but you had
better bring a book! For the IBM cousins, on the other hand, the bus almost stops coming. But it stops for both of them, so
this time we can't blame the eggs.

## What could be wrong

Before you go and tell everybody that software has latitudes, please read this list first:

- Two pairs of processors are just two pairs. That's a hint, not a law.
- The result passed, but with its tongue hanging out. I had asked for the gap to have the right sign in at least 6 of the 8
  releases, and it was right in exactly 6. In one of them, by two programs!
- Debian shows what *can* be built for a processor, not what people really use.
- Some programs belong to one processor on purpose, like boot loaders. This should be more or less the same for both twins.
- The families and the growing gap were found after looking at the results, so they are an observation and not a test.

## Verdict

So, does software have an east–west axis? Yes, a small one, and it stays small because somebody pays for an army of
robots. And what happened to our twins? In July 2019, right after the last release in my chart, the Debian developers who
took care of `mips` proposed to drop it. It could use only 2 GB of memory, it was one of the last big-endian processors
left in Debian, which made porting "increasingly difficult", and fewer and fewer people were interested. They asked for
volunteers, they waited for a month, and nobody came [[6]](#ref-6).

But here comes the best part. In the same message they mention that many newer MIPS chips can switch direction, so they can
simply run `mipsel` instead. In other words, nobody managed to teach the wheat to grow in the north, so they picked up the
whole field and moved it to the south! After almost forty years of holy war, that's one way to make peace!

If you want to try it yourself, download the `Packages` files of the `main` section for `i386`, `amd64` and your favorite
processor. Keep only the packages whose `Architecture` is that processor (and not `all`), group them by `Source`, because
one program may give many packages, and then compare the lists. No kidneys needed, just some patience!

## References

<ol class="references">
  <li id="ref-1">Jared Diamond, <em>Guns, Germs, and Steel: The Fates of Human Societies</em>. W. W. Norton, 1997. The axes are in chapter 10.</li>
  <li id="ref-2">Danny Cohen, "<a href="https://www.rfc-editor.org/ien/ien137.txt">On Holy Wars and a Plea for Peace</a>". Internet Experiment Note 137, April 1, 1980.</li>
  <li id="ref-3">Debian, <a href="http://archive.debian.org/debian/dists/">archive of old releases</a> and <a href="https://deb.debian.org/debian/dists/">current releases</a>. Package lists downloaded on December 30, 2026.</li>
  <li id="ref-4">The equations come from biology: Mark Kirkpatrick and Nick Barton, "Evolution of a species' range". <em>The American Naturalist</em> 150, 1997. The use for crops and the numbers in Table 2 are mine, and nobody has reviewed them.</li>
  <li id="ref-5">Debian, "<a href="https://www.debian.org/devel/buildd/">Autobuilder network</a>".</li>
  <li id="ref-6">Aurelien Jarno, "<a href="https://lists.debian.org/debian-mips/2019/07/msg00010.html">Dropping mips architecture for bullseye and sid</a>". debian-mips mailing list, July 20, 2019, and the <a href="https://lists.debian.org/debian-mips/2019/08/msg00020.html">follow-up in August</a>.</li>
</ol>

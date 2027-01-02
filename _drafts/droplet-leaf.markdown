---
layout: post
title: "Why Does a Droplet Roll Off a Leaf?"
description: "Water runs away from a lotus leaf and hangs upside down from a rose petal. I spent my PhD on droplets like these, so I tilted one in a simulation until it let go."
date: 2027-04-16
tags: [engineering, simulation]
image: /assets/images/posts/droplet/tilt-share.png
preview: /assets/images/posts/droplet/tilt.svg
---

Put a droplet of water on a lotus leaf and it becomes a small ball. Tilt the leaf a little and the ball is gone, and it takes the dust
with it [[1]](#ref-1). Now put the same droplet on the petal of a red rose. It becomes a ball there too. But turn the petal upside down, and the
droplet stays there, hanging like a bat [[2]](#ref-2)!

Both surfaces hate water. If you take a photo from the side, the two droplets look almost the same. So why does one run away, while the
other one refuses to leave?

I should know this. I spent my whole PhD on droplets, at the National Technical University of Athens [[3]](#ref-3). So I went
back to them, to answer the question that a kid would ask.

<figure class="pair wide">
  <img src="{{ '/assets/images/posts/droplet/lotus.jpg' | relative_url }}" alt="A big droplet of water, almost a ball, on a green lotus leaf." loading="lazy">
  <img src="{{ '/assets/images/posts/droplet/salvinia.jpg' | relative_url }}" alt="A droplet of water, like a glass ball, on the small hairs of a green Salvinia leaf." loading="lazy">
  <figcaption>A droplet on a lotus leaf (left) and another one on Salvinia molesta, a fern that floats on water (right). Photos: Wilhelm Barthlott (<a href="https://commons.wikimedia.org/wiki/File:Lotus-Effekt_(Droplet_on_Leaf)_%C2%A9_W._Barthlott,_Lotus-Salvinia.de.jpg">1</a>, <a href="https://commons.wikimedia.org/wiki/File:Salvinia_molesta_droplet_(c)_W._Barthlott.jpg">2</a>), <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, resized.</figcaption>
</figure>

## The angle that says almost everything

People who work with droplets love one number, the contact angle. It's the angle between the surface and the side of the droplet, measured
through the water. On clean glass it's small and the water spreads. On wax it's a bit more than 90°, and the droplet
stands up. On a lotus leaf it's about 160° [[1]](#ref-1), so almost a full ball.

But no smooth material does this alone. The leaf has a trick. It's covered with tiny bumps, and the bumps are covered
with even smaller tubes of wax [[4]](#ref-4). The droplet sits on top of them, like a fakir on his bed of nails, and under it there
is mostly air.

And the rose? It has bumps too, but there the water goes in between them, at least partly [[2]](#ref-2). From the outside you can't see
the difference.

My favorite is the third plant, *Salvinia molesta*, the one in the right photo. Its leaf is full of small hairs that look like egg beaters, and they hate water.
But the very tip of each hair loves it [[5]](#ref-5)! So the droplet stays on top, with air under it, and at the same time it's glued
to the tips. The plant does this to keep a layer of air when it's under water. Many countries have a less romantic opinion, because it's an invasive weed that covers whole lakes.

## Not even Herakles

So let's simulate it. How hard can it be? It's only a droplet!

The problem is the line where the water, the air and the solid meet. The classic equations of flow say that water touching a
solid doesn't move. But then how does a droplet move at all? If you insist, the equations answer that you need an infinite force. Two
researchers, Huh and Scriven, wrote in 1971 that "not even Herakles could sink a solid" if this was really true [[6]](#ref-6). As a Greek, I
approve this reference.

The usual way out is to tell the computer what happens at that line: where it is, and what angle it has. For one droplet on a flat table, fine.
But on a leaf the droplet touches many bumps, and each one has its own lines. Some of them appear and some disappear while you
compute, and you don't know how many there are before you find the solution. That's a bad day for a programmer.

## My PhD in one paragraph

Our idea was to stop looking for the line. I worked on it with [Michalis Kavousanakis](https://www.chemeng.ntua.gr/dep/mihkavus/) and
[Thanasis Papathanasiou](https://pathan.chemeng.ntua.gr/), and the first paper came out in 2013
[[7]](#ref-7). The whole surface of the droplet is one closed curve, the part that touches the air and the part that touches
the solid, with the same equation everywhere. The solid pulls the water when it's near and pushes it back when it's too near. You choose how
strong the pull is, which means how much the material likes water. After that, nobody tells the droplet where to touch or what angle to make. It finds them alone.

Well, almost alone. The code doesn't start from nothing. You give it a first shape, and it corrects it step by step until everything balances. If
the first shape is too wrong, it gets lost. For the whole droplet, finding that first shape was the hardest task of all, and I almost wrote the
solution by hand!

The code that did this is called DropS, about 7,000 lines of Fortran. It finds how a droplet rests on a bumpy surface, and it can also
put electricity under it, but that's another story. The last paper that I used it for came out in
<a href="https://doi.org/10.1021/acs.jpcc.5b00718">2015</a>. I tried it again for this post, and the part that I
needed compiled and ran without changing a single line! I only had to ask my mesh program for an older file format. How many phone apps from 2013
still open today?

Other parts had aged less well. The one with the electricity was asking for a droplet with zero volume, and then it wondered why it couldn't find it. Also,
for droplets on bumps the gravity was switched off, and without weight, nothing rolls off. So DropS got a retouch. It's now about 5,000 lines, it has gravity everywhere, and
it has tests, so the next person who opens it, probably me, will suffer less.

But there is still one thing that it can't do. It computes half of the droplet and mirrors the rest, so the surface is always horizontal. And a leaf that you can't tilt is not very
useful for this post.

## A smaller one, with a slope

So there is now a second code, in JavaScript, with the same idea and a slope. It's about 250 lines. The equation is the same, and these are the differences:

- **The droplet.** DropS computes one half and mirrors it. The new code computes all of it, so the two sides can be different. This is why it can tilt.
- **The way to the answer.** DropS solves the equation (the one of Young and Laplace, plus the pull of the solid) directly, so it can also
  find shapes that balance like a pencil on its tip, which a real droplet would leave at once. The new code starts from a droplet that is not in balance and lets
  the forces move it, little by little, until nothing moves. Then the equation is solved too, but it finds only the shapes that stay.
- **The surface.** DropS works out the distance from the solid on a mesh, so the bumps can have many shapes. The new code has a simple formula, for a flat
  surface or for pillars with round corners, and nothing else.
- **The rest.** DropS also has the electricity, and it needs a mesh program and a library for the big systems of equations. The new code needs only Node.js.

So the new one does much less, but it can tilt. And before I trust something so small, I want to see it agree with its big brother:

<figure>
  <img src="{{ '/assets/images/posts/droplet/codes.svg' | relative_url }}" alt="A droplet resting on a flat surface, drawn twice. The thick gray curve of DropS and the thin green curve of the new code are on top of each other. Both have a height of 1.82257." loading="lazy">
  <figcaption>The thick line is DropS and the thin one is the new code. The height is measured in radii of the round droplet.</figcaption>
</figure>

They agree to the fifth decimal. With gravity they agree too. I compared them on pillars as well, without gravity, and the new code accepts the shapes of DropS,
but I had to help it: it started from them, and it borrowed from DropS the distance to the solid. Only the tilt has no big brother to check it, so for that part
you have to trust the small one alone.

## Let's tilt it

My leaf is a row of small pillars, and the droplet is water with a radius of 2 mm. The material is like wax, 110°. I took the same droplet
twice. The first one sits on top of the pillars, with air under it, like on the lotus. The second one has fallen between them, more like on the
rose. Then I tilted them, slowly. Now you can do it too:

<figure id="tilt" data-shapes="{{ '/assets/images/posts/droplet/tilt.json' | relative_url }}">
  <img src="{{ '/assets/images/posts/droplet/tilt.svg' | relative_url }}" alt="Two droplets on a row of pillars. The left one sits on top of the pillars, with air between them, on a slope of 64 degrees, and it lets go at 66. The right one is on a vertical wall. Its upper part fills the gaps between the pillars, and it still holds." loading="lazy">
  <figcaption>The left droplet sits on air and leaves between 64° and 66°. The right one is sunk between the pillars, and it's still there on a vertical wall. I computed the shapes while the leaf was tilting up, one every 2°.</figcaption>
</figure>
<script src="{{ '/assets/js/droplet-tilt.js' | relative_url }}" type="module"></script>

The one on air lets go at about 65°. The sunk one is on a vertical wall, and it doesn't care! Its lower part has even moved onto new pillars,
with air under it, but its upper part is still deep in the gaps.

Look at the upper end of each droplet, because this is where everything is decided. The lower end has an easy job. It only has to lean
forward and lie down on the next pillar. But the upper end has to leave a pillar behind, and water doesn't like to leave. When there is air
around the pillar, the droplet loses only a small flat top. When it's sunk, it has to come out of the whole gap, walls and floor included. It's like
pulling your foot from the sand, or from the mud.

So the angle that you see in the photo is not the answer. The answer is how hard it is to leave.

## The smooth leaf

Then I did the obvious check. I removed the pillars and I put the same droplet on a flat surface, same material. You would
expect it to hold better than on air, no? It left at 1°!

At first this looks like a mistake, but it isn't. My flat surface is *perfectly* flat. Whatever the droplet leaves behind, it finds exactly the same one
step ahead, so the move costs nothing. Real surfaces are never like this. They have scratches, dust and dirt, and the droplet
holds on to them. This is why the drops on your window don't fall at once, even though the glass looks flat to you.

So the bumps of the lotus don't make the leaf more slippery than a perfect surface. But a perfect surface doesn't exist, and a leaf lives outside,
with dust and insects. What the bumps do is to keep the water away from almost all of it.

## But a real lotus doesn't need 65°

No, it doesn't. So what is missing?

First, the wax. The bumps of the lotus are not smooth like my pillars. With the small tubes on them, each bump alone has an angle
of more than 140° [[4]](#ref-4). So I gave my pillars 150°, and the same droplet left between 10° and 12°. Bumps on bumps, this is the real trick!

Second, the size. With 110° again, but with a droplet of 3 mm and not 2, the one on air left at about 25° and not 65°. The weight grows faster than the grip. You have seen
this on every rainy window: the small drops stay, they meet each other, and then the big one runs down.

And this time the sunk one left too, at about 33°. A rose has the same limit. If the droplet is bigger than about 10 microliters, it
falls [[8]](#ref-8).

<figure>
<table>
  <thead><tr><th>Droplet</th><th>Material</th><th class="num">2 mm</th><th class="num">3 mm</th></tr></thead>
  <tbody>
    <tr><td>On a perfectly flat surface</td><td>110°</td><td class="num">1° or less</td><td class="num"></td></tr>
    <tr class="mine"><td>Sitting on air</td><td>150°</td><td class="num">10–12°</td><td class="num"></td></tr>
    <tr><td>Sitting on air</td><td>110°</td><td class="num">64–66°</td><td class="num">25–26°</td></tr>
    <tr><td>Sunk between the pillars</td><td>110°</td><td class="num">holds at 90°</td><td class="num">33–34°</td></tr>
  </tbody>
</table>
<figcaption>Table 1: The slope where each droplet lets go, in my simulation. I didn't run the empty ones.</figcaption>
</figure>

## Don't tilt your leaf with my numbers

Trust the order of these numbers, not the degrees. My droplet is flat, like a slice, so my pillars are really long walls, and the droplet
has to leave the whole wall at once. On a real leaf it leaves the bumps one by one, which is easier. My pillars are also huge, 0.3 mm wide, while the bumps of a leaf
are so small that you need a microscope. The size of the pillars changed the result only a little. But the pull of the solid reaches 5 micrometers in my simulation, much
more than in reality, and when I made it shorter, the droplets held a bit more.

And did it roll or did it slide? I can't tell you! The new code knows only the shape of the droplet, and not how the water moves inside it. So it
can answer "when", but not "how". I know, the title says "roll". Let's keep it, it's a nice word.

So, why does a droplet roll off a leaf? Because it was never really on the leaf. It was sitting on air, on the tips of some very small bumps, and it
had almost nothing to let go of.

The next time it rains, go out and find a cabbage, because it does the same trick [[4]](#ref-4) and it's easier to find than a lotus. Your neighbors may have questions.

The new code and its results are [on GitHub](https://github.com/nikoscham/nikoschamakos.eu/tree/main/experiments/droplet).

## References

<ol class="references">
  <li id="ref-1">Wilhelm Barthlott and Christoph Neinhuis, "<a href="https://doi.org/10.1007/s004250050096">Purity of the sacred lotus, or escape from contamination in biological surfaces</a>". <em>Planta</em> 202, 1997.</li>
  <li id="ref-2">Lin Feng and others, "<a href="https://doi.org/10.1021/la703821h">Petal effect: a superhydrophobic state with high adhesive force</a>". <em>Langmuir</em> 24, 2008.</li>
  <li id="ref-3">Nikolaos Chamakos, "<a href="https://doi.org/10.26240/heal.ntua.2654">Design of micro- and nano-structured surfaces with tunable wettability</a>". PhD thesis, National Technical University of Athens, 2017.</li>
  <li id="ref-4">Hans J. Ensikat and others, "<a href="https://doi.org/10.3762/bjnano.2.19">Superhydrophobicity in perfection: the outstanding properties of the lotus leaf</a>". <em>Beilstein Journal of Nanotechnology</em> 2, 2011. The cabbage is there too, as <em>Brassica oleracea</em>.</li>
  <li id="ref-5">Wilhelm Barthlott and others, "<a href="https://doi.org/10.1002/adma.200904411">The Salvinia paradox: superhydrophobic surfaces with hydrophilic pins for air retention under water</a>". <em>Advanced Materials</em> 22, 2010.</li>
  <li id="ref-6">Chun Huh and L. E. Scriven, "<a href="https://doi.org/10.1016/0021-9797(71)90188-3">Hydrodynamic model of steady movement of a solid/liquid/fluid contact line</a>". <em>Journal of Colloid and Interface Science</em> 35, 1971. We also quoted it in "<a href="https://arxiv.org/abs/1601.06540">Droplet spreading on rough surfaces: tackling the contact line boundary condition</a>", 2016.</li>
  <li id="ref-7">Nikolaos Chamakos, Michail Kavousanakis and Athanasios Papathanasiou, "<a href="https://doi.org/10.1039/c3sm51377g">Enabling efficient energy barrier computations of wetting transitions on geometrically patterned surfaces</a>". <em>Soft Matter</em> 9, 2013.</li>
  <li id="ref-8">Wikipedia, "<a href="https://en.wikipedia.org/wiki/Wetting#Petal_effect_vs._lotus_effect">Wetting</a>", the part about the petal effect.</li>
</ol>

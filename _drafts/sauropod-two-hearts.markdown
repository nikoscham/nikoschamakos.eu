---
layout: post
title: "One Heart or Two? How a Sauropod Gets Blood to Its Head"
description: "In 1992, two researchers gave a dinosaur eight hearts. I simulated the plumbing, first of a giraffe and then of a sauropod, to see if it needed even two. Then I put it in a lake."
date: 2027-04-02
tags: [dinosaurs, engineering, simulation]
image: /assets/images/posts/sauropod/necks-share.png
preview: /assets/images/posts/sauropod/necks.svg
---

In August 1992, *The Lancet*, one of the most serious medical journals in the world, published a paper about the heart of a dinosaur.
Actually, about the hearts. The authors looked at the neck of *Barosaurus*, they thought about the poor heart that had to push blood
all the way up there, and they made what they called "an educated guess": it had seven more of them along the way [[1]](#ref-1).
Eight hearts! Each one takes the blood from the one below and passes it to the one above, like people passing buckets up a ladder.

I have loved dinosaurs since I was a kid, and I'm an engineer, so I can't leave something like this alone. A neck is a pipe, a heart is a
pump, and blood is a liquid that somebody has to lift. So let's forget eight for a moment and ask something simpler. Did it need
even two?

## The bill for being tall

Every meter that you lift blood costs you about 78 mmHg, the same unit that the doctor uses on your arm. Your own pressure is around
120 over 80, so a neck of two meters already costs more than you have. A giraffe pays that bill every day. The mean pressure at its heart
is between 200 and 250 mmHg [[2]](#ref-2), and if your doctor saw this number on you, you wouldn't be going home.

Now take a *Barosaurus*, with a neck of 8.5 meters [[3]](#ref-3), and lift it straight up. The blood column alone costs 660 mmHg, and the brain wants some
pressure too. Roger Seymour and Harvey Lillywhite did this math in 2000, they found about 700 mmHg, and they decided that it was too
much for any reasonable heart [[4]](#ref-4). For *Barosaurus*, the left ventricle alone would weigh about two tonnes
[[5]](#ref-5). That's a car inside the chest, and it has to beat!

So, either the neck stayed low, or there was a trick.

## First, a giraffe

Nobody has ever measured the blood pressure of a sauropod, for obvious reasons. So I built a giraffe first, because for a giraffe we have
numbers to compare with. It's a circuit in Python: a heart that beats, elastic arteries, a body, a head, and neck veins that can collapse.
I told it to keep 100 mmHg at the head, 1.6 meters above the heart, and to pump 16 liters per minute, as measured in real giraffes
[[6]](#ref-6).

It answered with 226 mmHg at the heart, right in the middle of the real range. Don't clap yet, because this one is easy. It's mostly the 100
that I gave it, plus the weight of the blood. The veins are a better test.

There is an old idea that says the heart doesn't have to lift anything. The blood that goes down pulls up the blood that goes up, like
when you empty a fish tank with a hose. It's called a siphon, and if it worked, my giraffe would need only 106 mmHg. But for this, the
pressure in the vein near the head must fall to 115 mmHg *below* zero, and a vein is not a hose. It's soft, so it goes flat. In real
giraffes the pressure there is positive [[2]](#ref-2). In 2016 some researchers even built the siphon of a sauropod with real tubes, and at about
14 meters the water started to boil at the top and the siphon broke [[7]](#ref-7). No free lunch for tall animals.

My giraffe isn't perfect. When it lowers its head to drink, the pressure at its heart falls, as it does in real ones [[8]](#ref-8). But 1.9 liters
of blood collect in its neck veins, and the real number is closer to 1.2 [[9]](#ref-9). My veins are probably too big.

## The shape of a flat vein

How easily does blood go through a vein that has collapsed? The easy way is to pretend that it's a smaller round pipe, but a flat vein looks
more like a dumbbell, with two small channels at the sides and the walls touching in the middle. For this part I used
[FEAScript](https://feascript.com/), my open source finite element library in JavaScript. The flow inside a straight pipe has the
same equation as heat in a metal plate, so the library doesn't even need to know that it's looking at a giraffe.

The flat vein lets through only 36% of the blood that a round one with the same area would. And how much does this change at the heart? Nothing!
The vein just opens a bit more, and the heart never finds out. I spent some time on it, so now you have to know it too.

## Now, the big one

So I took a big *Barosaurus*, of 20 tonnes. The estimates go from 12 to 20 [[10]](#ref-10). I scaled its heart from the giraffe, and it came out with 21 beats and about
250 liters per minute, which is a full bathtub and a bit more. Then I started to lift the neck, first with one heart:

<figure>
  <img src="{{ '/assets/images/posts/sauropod/necks.svg' | relative_url }}" alt="Drawing of a sauropod with its neck at six angles, next to a person and a typical conifer of 24 meters. The head of the animal with its neck up is at 12 meters. The pressure that its heart needs is 103 mmHg with the neck horizontal, 273 at 15 degrees, 433 at 30, 569 at 45, 674 at 60 and 763 with the neck vertical. The two lowest necks are green, because a giraffe does about the same." loading="lazy">
  <figcaption>The same animal, six necks, and what each one asks from the heart. The neck, the person and the tree are to scale.</figcaption>
</figure>

With the neck horizontal, one heart is fine and the whole question disappears. At 15 degrees it needs 273 mmHg, a bit more than a giraffe, and we
know that this is more or less possible, because giraffes exist. After that we are alone, and with the neck straight up the heart needs 763 mmHg.

So how did it eat from the big trees? It didn't! We have four fossil logs from the same rocks as *Barosaurus*, and the smallest one was a tree of at least 19 meters, a typical
one was about 24, and the tallest at least 28 [[11]](#ref-11). With the neck straight up, the head of my animal is at 12. So there is no angle that brings it to the top of a grown
tree. It can pay all the 763 mmHg and still look at the middle of the trunk.

But maybe most of its food wasn't up there. The mouths and the teeth of *Diplodocus* and *Apatosaurus*, two cousins of *Barosaurus*, show that they were eating near the
ground, with a wide mouth that takes everything, like a lawn mower [[12]](#ref-12). Others, like *Brachiosaurus*, probably ate higher, and the same study says so. The living relatives of the plants down there, like the horsetails, give about as
much energy as the leaves that animals eat today [[13]](#ref-13). And the big conifers started small too. With the neck at only 15 degrees, the head is already at 6 meters,
higher than a giraffe, so it could eat a young tree of this size from the top to the ground. And it can move left and right for a whole lunch without one step. Maybe the long neck was not a ladder. Maybe it was the hose of a vacuum cleaner.

Back to the hearts. I put a second one inside the neck, and I asked how much of the animal's energy goes to pumping:

<figure>
  <img src="{{ '/assets/images/posts/sauropod/energy.svg' | relative_url }}" alt="Line chart of the energy that the hearts use against the angle of the neck. With one heart it rises from 5% with a horizontal neck to 14% at 15 degrees and 38% with a vertical neck. With a second heart in the middle of the neck it reaches 18%. With a second heart low in the neck it stays between 5 and 6%. A dashed line shows the giraffe at 12%." loading="lazy">
  <figcaption>The energy that the hearts burn, as a part of everything that the animal burns at rest. The flat dashed line is my giraffe, with the same calculation.</figcaption>
</figure>

With the neck straight up, the one heart burns more than a third of the energy of the animal, only to keep the blood moving. It's not the first
time that somebody finds something like this. Seymour did the math again in 2009, and he got about half of the energy that it eats [[14]](#ref-14).

And with two hearts? About 6%, at any angle!

<figure>
<table>
  <thead><tr><th>Neck straight up</th><th class="num">Pressure at the main heart</th><th class="num">Main ventricle</th><th class="num">Second one</th></tr></thead>
  <tbody>
    <tr><td>One heart</td><td class="num">763 mmHg</td><td class="num">306 kg</td><td class="num">none</td></tr>
    <tr><td>Second heart mid-neck</td><td class="num">345 mmHg</td><td class="num">110 kg</td><td class="num">3 kg</td></tr>
    <tr class="mine"><td>Second heart low in the neck</td><td class="num">100 mmHg</td><td class="num">26 kg</td><td class="num">8 kg</td></tr>
  </tbody>
</table>
<figcaption>Table 1: What the hearts must do and how much muscle they need, in my simulation.</figcaption>
</figure>

## The elevator

Why is the difference so big? Somebody still has to lift the blood 8.5 meters, no? Yes, but look at how much blood. Only 2% of it goes to the head.
The rest goes to the legs, the stomach and the tail, and it doesn't need 763 mmHg at all. But one heart has one pressure for everybody. It's like
a block of flats where one person lives on the 20th floor, and to bring them water you raise the pressure in the whole building. A second
pump, only for that flat, is much cheaper.

This also says where to put it. I expected the middle of the neck, half the way for each heart, very fair. Wrong! In the middle, the
main heart still has to push more than 4 meters up, and it does it with all the blood. The best place is low, right at the start of the neck. So the ladder
with the buckets is not the best design. One good pump at the bottom is enough.

## Now all of them

*Barosaurus* was not the only one with this problem, so I put five more real animals in the same circuit, with their published necks [[15]](#ref-15) and weights [[10]](#ref-10) [[16]](#ref-16), and with the neck straight up. I don't say that they
all stood like this, it's only a fair race:

<figure>
  <img src="{{ '/assets/images/posts/sauropod/species.svg' | relative_url }}" alt="Drawing of six sauropods with the neck straight up, next to a conifer of 24 meters. The pressure at the heart and the energy that the heart burns: Brachytrachelopan, with a neck of 1.1 meters, 186 mmHg and 9%. Diplodocus, 6.5 meters, 608 and 31%. Barosaurus, 8.5 meters, 763 and 38%. Giraffatitan, 8.5 meters, 762 and 38%. Mamenchisaurus, 9.5 meters, 842 and 42%. Supersaurus, 15 meters, 1272 and 65%." loading="lazy">
  <figcaption>The length of the neck and the weight of each animal are under its name. All of them have the same body, only bigger or smaller, because I'm not a paleontologist.</figcaption>
</figure>

Look at *Barosaurus* and *Giraffatitan*. The second one is 10 tonnes heavier, and it pays the same 38%! A bigger animal has a bigger heart, but it also burns more, so the weight
cancels out. In my circuit only the neck counts. *Brachytrachelopan*, with its 1.1 meters, lives easier than a giraffe. And *Supersaurus*, with 15 meters, would need 1,272 mmHg and two thirds of its
energy, only to look up. With a second heart, five of them pay about 6% or less, and *Supersaurus* 9%.

And even *Supersaurus*, the tallest of them all, doesn't reach the top of the tree.

## Let's build the second heart

All this time the second heart was only a few lines in a circuit. So I built it in 3D, with [OpenFOAM](https://www.openfoam.com/), the free software
that engineers use for pipes, cars and airplanes. It's an egg as big as a large mug, with one pipe in and one pipe out. Its walls squeeze
once every 2.8 seconds, and each time they push out 230 mL of blood, a small glass.

For those who like the details, I cut the blood into 58,752 small tetrahedra, about 4 mm each, and the mesh moves together with the walls. OpenFOAM (`pimpleFoam`)
solves the flow 1,600 times in each beat, so every 1.7 milliseconds. The blood is a simple liquid, four times thicker than water, without a turbulence model.
Three beats take 5 minutes on 6 cores of my computer.

<figure>
  <img src="{{ '/assets/images/posts/sauropod/heart-mesh.jpg' | relative_url }}" alt="Three views of the mesh of the second heart, an egg with two pipes on top made of small triangles. First from outside, then cut open so that the tetrahedra inside are visible, and then cut open when it is squeezed, narrower and with smaller cells." loading="lazy">
  <figcaption>The 58,752 pieces. When the heart squeezes, the same pieces fit in less space.</figcaption>
</figure>

And this is what the blood does inside:

<figure>
  <img src="{{ '/assets/images/posts/sauropod/heart-3d.jpg' | relative_url }}" alt="Four 3D views of an egg-shaped chamber with two pipes on top, its front wall transparent like glass, and the paths of the blood drawn inside as thin tubes. First, it squeezes and red, fast blood leaves from the right pipe. Second, it is narrow and almost empty. Third, blood comes down from the left pipe and fills it. Fourth, the blood inside turns in one large circle." loading="lazy">
  <figcaption>One beat of the second heart, with the front wall made of glass so that we can look inside. The tubes show where the blood is going at that moment. Blue is slow and dark red is fast, up to 1.5 meters per second.</figcaption>
</figure>

Look at the last picture! The blood that comes in doesn't stop at the bottom. It turns around and makes one big vortex, and something similar
happens inside your own heart, right now [[17]](#ref-17). There is even a number for it, how long the jet is compared to its width, and in healthy hearts
it's about 4 [[18]](#ref-18). Mine has 4.0! Don't be impressed, because I chose the width of the pipe myself, so a part of it is luck.

I wanted to know two things. First, does the blood lose a lot of pressure at the exit? No, only about 3 mmHg, next to the 680 that the heart has
to make. In my circuit I had assumed 13, so I was too strict, but the 6% stays 6%. Second, does the old blood get out? Because blood that
stands still makes clots, and a clot on the way to the brain is the last thing that you want.

For this we can compare with real people. In healthy hearts, measured with MRI, 38% of the blood comes in and leaves with the very next beat, like
somebody who only entered the shop to ask for the time, and 30% stays for two beats or more [[19]](#ref-19). In mine, only 11% goes straight through, and
36% stays. So your heart is the better design, and I'm glad to hear it! Mine pushes out only a third of its blood with each beat, while a human one
pushes out more than half.

But can we trust the mesh? The usual test is to make the cells smaller and see if the answer changes, so I did it three times, with smaller time steps too:

<figure>
<table>
  <thead><tr><th>Cell size</th><th class="num">Cells</th><th class="num">Steps per beat</th><th class="num">Pressure lost</th><th class="num">Old blood left</th></tr></thead>
  <tbody>
    <tr><td>6&nbsp;mm</td><td class="num">18,362</td><td class="num">800</td><td class="num">3.5 mmHg</td><td class="num">36%</td></tr>
    <tr class="mine"><td>4&nbsp;mm</td><td class="num">58,752</td><td class="num">1,600</td><td class="num">3.4 mmHg</td><td class="num">37%</td></tr>
    <tr><td>3&nbsp;mm</td><td class="num">137,410</td><td class="num">2,400</td><td class="num">3.3 mmHg</td><td class="num">36%</td></tr>
  </tbody>
</table>
<figcaption>Table 2: The same heart on three meshes, with the pressure lost at the exit and the old blood that is still inside after two beats. The pictures come from the middle one.</figcaption>
</figure>

The percentage of old blood stays almost the same. The pressure still falls a little, but between 3.5 and 3.3 no dinosaur will notice.

So, as a pump, it works, but nobody would give it a prize. And be careful, because I cheated in the most important place. I told the walls how to move, and they obeyed. If a real
muscle could squeeze against 680 mmHg, all day and for a whole life, no simulation of the blood can tell you.

## Or just add a lake

There is one more way out, and it's older than the eight hearts. If you had an old book about dinosaurs, you know the picture. A huge sauropod stands at the bottom of a
lake, and only the head comes out, like the periscope of a submarine. The neck was a snorkel! And for the heart this is not a stupid idea. Blood is heavy, but
water is almost as heavy, and it presses the body from outside. For each meter, the blood costs 78 mmHg and the water pays back 74.

So I took the animal with one heart and the neck straight up, and I filled the lake slowly:

<figure>
  <img src="{{ '/assets/images/posts/sauropod/snorkel.svg' | relative_url }}" alt="Drawing of a sauropod with its neck vertical in a lake, with the surface of the water at five heights. When it holds its breath, its heart needs 763 mmHg with the water at the heart, 615 with 2 meters of water over the heart, 468 with 4, 321 with 6 and 137 with 8.5. When it breathes, it needs 763 at every depth." loading="lazy">
  <figcaption>The same heart, with the water at five heights. Look at the first column, and don't look at the second one yet.</figcaption>
</figure>

With 8.5 meters of water over the heart, it needs only 137 mmHg, and the energy falls from 38% to 7%. No second heart, no eight hearts, just a lake. I was
ready to write that the old books were right.

But you saw the second column, didn't you? The first one is for an animal that holds its breath. Its lungs are closed, so everything inside has the pressure of the
lake. When it breathes, the snorkel is open at the top, and its lungs have the pressure of the air. The heart lives next to them, in the same chest, so it has
to lift the blood 8.5 meters again, alone. The lake helps the heart only while the animal doesn't breathe. As a design, this has a small problem.

And the breath itself? To take air in, the chest has to open with the whole lake sitting on it. When healthy men suck air as hard as they can, they make about 100
centimeters of water, and women about 70 [[20]](#ref-20). The unit says it all. One meter over your lungs, and your best breath ever is just enough. Let's say that a big
animal can do it, and let's only send the bill. With the lungs of a mammal of this size [[21]](#ref-21), at 8.5 meters the breathing alone would cost 114% of the energy that the animal
burns at rest. Sauropods probably breathed more like birds, with less air, but half of the air is still 57%. Kenneth Kermack said already in 1951 that
the water wouldn't let the lungs open [[22]](#ref-22). I just didn't expect the same argument to kill the heart too.

One animal really does it. The elephant crosses rivers walking on the bottom, with only the tip of its trunk outside. It has only about 2 meters of water over its lungs, and
even for this, its lungs are glued to the chest with strong tissue, probably because the small vessels there would break
[[23]](#ref-23). My *Barosaurus* wants 8.5 meters.

So, one deep breath and then down, like a whale? By a rough sum it could stay almost half an hour. Only that it can't go down, because it floats! A sauropod, with all the air in
its body, had about 80% of the density of water [[24]](#ref-24), and digital sauropods in digital water even tip over [[25]](#ref-25). To sink, mine would have to eat 5 tonnes of stones first.

## Verdict

So, did the sauropods need two hearts? With the neck low, no. With the neck high all day, a second heart would be a
wonderful idea, and that's exactly the problem, because a wonderful idea is not a fossil. Nobody has found a trace of a second heart, and
hearts almost never fossilize anyway. Extra hearts do exist in nature. An octopus has three, and the idea was defended with
examples like this [[26]](#ref-26). But the small one in my table, with its 8 kilos, has to make about 680 mmHg, three times the
pressure of a giraffe. The animal doesn't escape the problem. It only makes it smaller and moves it to the neck. Seymour and
Lillywhite looked at the extra hearts too, and they said that they were not feasible [[4]](#ref-4).

And the lake works only for a sauropod that is full of stones and doesn't breathe.

If I had to bet, I would bet on one heart and a neck that stayed low most of the time, and went up only when there was something really good up
there. But not everybody agrees. Other researchers looked at how living animals hold their necks, and they think that the sauropods held
them high [[14]](#ref-14). If they are right, then somebody has to explain the pump.

And now the fine print. My *Barosaurus* is a giraffe that was scaled up, with the metabolism of a mammal, and nobody knows if it had
one. My second heart feeds only the head, while a real neck is full of muscles that want blood too. I tried four times more blood, and the two
hearts still needed only 8%. And my single heart weighs 306 kg, very far from the two tonnes of the published one. Their animal
is about twice as heavy as mine, and I give mine only the muscle that it needs, but this doesn't explain all of it. The valves of the
3D heart are perfect, they open and close on time and they have no leaflets, so a real one would lose more. In the lake it has the lungs of a mammal, and I left out its windpipe of 8.5 meters. So trust the
shape of the lines more than the kilos.

Eight hearts, then? No, I don't think so. But I'm not going to laugh at the two authors either. They saw a real problem, and more than
thirty years later we still don't know how the animal solved it. Life found a way. It just didn't leave us the drawings.

The code and the results of this post are [on GitHub](https://github.com/nikoscham/nikoschamakos.eu/tree/main/experiments/sauropod-hearts).

## References

<ol class="references">
  <li id="ref-1">Daniel Choy and Peter Altman, "<a href="https://doi.org/10.1016/0140-6736(92)91722-K">The cardiovascular system of barosaurus: an educated guess</a>". <em>The Lancet</em> 340, 1992.</li>
  <li id="ref-2">Graham Mitchell and others, "<a href="https://journals.biologists.com/jeb/article/209/13/2515/16123/The-origin-of-mean-arterial-and-jugular-venous">The origin of mean arterial and jugular venous blood pressures in giraffes</a>". <em>Journal of Experimental Biology</em> 209, 2006.</li>
  <li id="ref-3">Mike Taylor and Mathew Wedel, "<a href="https://www.miketaylor.org.uk/dino/pubs/svpca2016/abstract.html">How big did Barosaurus get?</a>". 2016. The 8.5 meters are for the skeleton in New York.</li>
  <li id="ref-4">Roger Seymour and Harvey Lillywhite, "<a href="https://doi.org/10.1098/rspb.2000.1225">Hearts, neck posture and metabolic intensity of sauropod dinosaurs</a>". <em>Proceedings of the Royal Society B</em> 267, 2000.</li>
  <li id="ref-5">University of Adelaide, "<a href="https://www.adelaide.edu.au/news/news180.html">Dinosaurs: new study counters age-old theory</a>".</li>
  <li id="ref-6">Morten Smerup and others, "<a href="https://cob.silverchair.com/jeb/article/219/3/457/16781/The-thick-left-ventricular-wall-of-the-giraffe">The thick left ventricular wall of the giraffe heart normalises wall tension, but limits stroke volume and cardiac output</a>". <em>Journal of Experimental Biology</em> 219, 2016. The giraffes were under anaesthesia.</li>
  <li id="ref-7">"<a href="https://journals.biologists.com/jeb/article/219/8/1154/16774/Neck-length-and-mean-arterial-pressure-in-the">Neck length and mean arterial pressure in the sauropod dinosaurs</a>". <em>Journal of Experimental Biology</em> 219, 2016.</li>
  <li id="ref-8">"<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC12012874/">Hemodynamics and drinking in the giraffe</a>". <em>Acta Physiologica</em>, 2025.</li>
  <li id="ref-9">Emil Brøndum and others, "<a href="https://journals.physiology.org/doi/full/10.1152/ajpregu.90804.2008">Jugular venous pooling during lowering of the head affects blood pressure of the anesthetized giraffe</a>". <em>American Journal of Physiology</em> 297, 2009.</li>
  <li id="ref-10">Martin Sander and others, "<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3045712/">Biology of the sauropod dinosaurs: the evolution of gigantism</a>". <em>Biological Reviews</em> 86, 2011. The weights are in its table. The estimates for one animal can be very different, so I took a round number between them.</li>
  <li id="ref-11">Carole Gee and others, "<a href="https://giw.utahgeology.org/giw/index.php/GIW/article/view/41">Silicified logs of Agathoxylon hoodii from Rainbow Draw, and their implications for araucariaceous conifer forests in the Upper Jurassic Morrison Formation</a>". <em>Geology of the Intermountain West</em> 6, 2019.</li>
  <li id="ref-12">John Whitlock, "<a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3071828/">Inferences of diplodocoid feeding behavior from snout shape and microwear analyses</a>". <em>PLoS ONE</em> 6, 2011.</li>
  <li id="ref-13">Jürgen Hummel and others, "<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2600911">In vitro digestibility of fern and gymnosperm foliage: implications for sauropod feeding ecology and diet selection</a>". <em>Proceedings of the Royal Society B</em>, 2008.</li>
  <li id="ref-14">Wikipedia, "<a href="https://en.wikipedia.org/wiki/Sauropod_neck_posture">Sauropod neck posture</a>".</li>
  <li id="ref-15">Mike Taylor and Mathew Wedel, "<a href="https://peerj.com/articles/36">Why sauropods had long necks; and why giraffes have short necks</a>". <em>PeerJ</em> 1, 2013. The six necks are from its table, and those of <em>Brachytrachelopan</em>, <em>Barosaurus</em> and <em>Supersaurus</em> are estimates.</li>
  <li id="ref-16">Wikipedia, "<a href="https://en.wikipedia.org/wiki/Brachytrachelopan">Brachytrachelopan</a>", for its 5 tonnes.</li>
  <li id="ref-17">Philip Kilner and others, "<a href="https://doi.org/10.1038/35008075">Asymmetric redirection of flow through the heart</a>". <em>Nature</em> 404, 2000.</li>
  <li id="ref-18">Morteza Gharib and others, "<a href="https://www.pnas.org/doi/10.1073/pnas.0600520103">Optimal vortex formation as an index of cardiac health</a>". <em>PNAS</em> 103, 2006.</li>
  <li id="ref-19">"<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5833126/">Test-retest variability of left ventricular 4D flow cardiovascular magnetic resonance measurements in healthy subjects</a>". 45 healthy people.</li>
  <li id="ref-20">"<a href="https://pubmed.ncbi.nlm.nih.gov/9817693/">Determinants of maximal inspiratory pressure. The Baltimore Longitudinal Study of Aging</a>". Healthy people from 20 to 90 years old.</li>
  <li id="ref-21">Walter Stahl, "Scaling of respiratory variables in mammals". <em>Journal of Applied Physiology</em> 22, 1967. I took the numbers from the table of <a href="https://arxiv.org/abs/2005.12362">a newer paper</a>.</li>
  <li id="ref-22">Kenneth Kermack, "A note on the habits of the sauropods". <em>Annals and Magazine of Natural History</em> 4, 1951. I read about it in Michael Taylor, "<a href="https://arxiv.org/abs/1302.5142">Aspects of the history, anatomy, taxonomy and palaeobiology of sauropod dinosaurs</a>".</li>
  <li id="ref-23">John West, "<a href="https://www.elephants.com/pdf/whyelephantscansnorkel.pdf">Why doesn't the elephant have a pleural space?</a>". <em>News in Physiological Sciences</em> 17, 2002.</li>
  <li id="ref-24">Times Higher Education, <a href="https://www.timeshighereducation.com/node/45994">article about the work of Donald Henderson</a>.</li>
  <li id="ref-25">Donald Henderson, "<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC1810024">Tipsy punters: sauropod dinosaur pneumaticity, buoyancy and aquatic habits</a>". <em>Proceedings of the Royal Society B</em> 271, 2004.</li>
  <li id="ref-26">"<a href="https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(05)60870-7/fulltext">Multiple hearts in animals other than Barosaurus</a>". <em>The Lancet</em> 352, 1998.</li>
</ol>

{% comment %}
To check in the full papers before publishing, because I have seen only abstracts and summaries:
- [1] the seven extra hearts; [2] pressure of a giraffe at the heart, 200 to 250 mmHg, and positive pressure in the jugular
- [6] 16 liters per minute; [9] the 1.2 liters in the neck veins (from a later review); [8] pressure falls with the head down
- [7] the siphon breaks; [14] half of the energy (Seymour 2009); [5] two tonnes and 5% of the body; [26] which animals it mentions
- [17] the vortex; [18] the number is about 4; [19] 38% direct flow and 30% residual volume
- [11] read: 19.3, 22.4 or 22.8, 25.0 and 28.4 m, all minimum heights. 24 m is the middle of the four. Newer work gives even taller trees
- [12] read in part: ground height for Diplodocus and Apatosaurus; Brachiosaurus "probably mid- to upper-canopy", from the neck and the limbs. [13] only the abstract; Hummel thinks that the high browsers did eat Araucaria
- [20] and [25] only the abstract; [22] only through Taylor; [24] only a search summary of the article, 80%
- [23] read in full. The 2 meters are an assumption of the paper, from the height of the elephant
- the oxygen of one breath (almost half an hour) is my own rough estimate
- [3] abstract; [10] table read: Diplodocus carnegii 12 to 15.2 t, Barosaurus 12.0 and 20.0, Giraffatitan (as Brachiosaurus brancai) 16 to 78, most 29 to 47, Mamenchisaurus hochuanensis 14.3 to 18.2, Supersaurus 40.2; [16] only Wikipedia
- [15] the table read in the arXiv version
{% endcomment %}

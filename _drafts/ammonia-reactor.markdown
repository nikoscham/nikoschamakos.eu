---
layout: post
title: "Bread from Air: How Many People Can One Reactor Feed?"
description: "Half of the world eats thanks to a chemical reactor that most people have never heard of. I'm a chemical engineer, so I simulated one."
date: 2027-01-15
---

In July 1909, some people from BASF went to the laboratory of Fritz Haber to see a small miracle. On the table there was a
strange machine full of tubes, and from one side of it a liquid was coming out, slowly, about 250 milliliters every two hours
[[1]](#ref-1). It wasn't gold and it wasn't whiskey. It was ammonia, a thing that smells like an old public toilet. But the nitrogen
in it came from the air, and that changed everything. Until that day, if you wanted nitrogen for your fields, you had manure, you
had beans, or you had ships that crossed the ocean with bird droppings from Peru and nitrate from the desert of Chile
[[2]](#ref-2). Yes, really! Bird droppings were a very serious business.

<figure>
  <img src="{{ '/assets/images/posts/ammonia/guano-ships.jpg' | relative_url }}" alt="Old black and white photo of a rocky coast, with many sailing ships anchored close to the cliffs." loading="lazy">
  <figcaption>Ships waiting for bird droppings at the Chincha Islands of Peru, around 1866. Photo from the album of HMS Topaze, <a href="https://commons.wikimedia.org/wiki/File:Carguio_de_guano_en_las_islas_Chincha..jpg">Wikimedia Commons</a>.</figcaption>
</figure>

The funny thing is that nitrogen is everywhere. It's 78% of the air that you are breathing right now. The plants are swimming in it and
they are starving for it, because the two atoms of the N₂ molecule hold each other so tightly that no wheat can separate them. It's
like sitting in front of a full fridge with a lock on the door. Haber found the key, Carl Bosch made it big enough for a
factory, and today about half of the people on this planet eat from that fridge [[3]](#ref-3).

<figure class="pair">
  <img src="{{ '/assets/images/posts/ammonia/haber.jpg' | relative_url }}" alt="Portrait of Fritz Haber, bald, with a mustache and pince-nez glasses." loading="lazy">
  <img src="{{ '/assets/images/posts/ammonia/bosch.jpg' | relative_url }}" alt="Portrait of Carl Bosch, with short hair, a mustache, round glasses and a bow tie." loading="lazy">
  <figcaption>Fritz Haber (left) found the key, and Carl Bosch (right) made it big. Photos: Nobel Foundation, Wikimedia Commons (<a href="https://commons.wikimedia.org/wiki/File:Fritz_Haber.png">Haber</a>, <a href="https://commons.wikimedia.org/wiki/File:Carl_Bosch.jpg">Bosch</a>).</figcaption>
</figure>

I'm a chemical engineer, so for us this is something like the Beatles. Every student meets the ammonia reactor sooner or later. But there is a
simple question that you will not find in most textbooks: how many people does one reactor feed? Well, let's see.

## A reaction that can't make up its mind

On paper it's the easiest recipe in the world. You take one nitrogen, you take three hydrogens, and you get two ammonias:

> N₂ + 3H₂ ⇌ 2NH₃

The trouble is in this double arrow, which means that the reaction goes both ways. On one hand, we have equilibrium, which likes it
cold. At 300 °C and 100 atmospheres, 53% of the gas can become ammonia, while at 500 °C only 10%. On the other, we have the
catalyst, which likes it hot, because at low temperatures the reaction is so slow that you will retire before you see a drop. So if you
go cold, you can have a lot of ammonia but never. And if you go hot, you can have it right now, but almost nothing. Isn't it lovely?

The way out is pressure. Four molecules become two, so if you squeeze the gas, it prefers to be ammonia:

<figure>
<table>
  <thead><tr><th>Pressure</th><th class="num">300 °C</th><th class="num">400 °C</th><th class="num">500 °C</th><th class="num">600 °C</th></tr></thead>
  <tbody>
    <tr><td>10 atm</td><td class="num">14.7%</td><td class="num">3.8%</td><td class="num">1.2%</td><td class="num">0.5%</td></tr>
    <tr><td>100 atm</td><td class="num">53.3%</td><td class="num">25.2%</td><td class="num">10.4%</td><td class="num">4.5%</td></tr>
    <tr class="mine"><td>300 atm</td><td class="num">76.2%</td><td class="num">48.3%</td><td class="num">25.4%</td><td class="num">12.6%</td></tr>
  </tbody>
</table>
<figcaption>Table 1: The most ammonia that you can get at each temperature and pressure, from my calculation. The gas is three parts hydrogen and one part nitrogen.</figcaption>
</figure>

But 300 atmospheres is the pressure under 3 kilometers of water, and we want it inside a hot steel tube full of hydrogen.
When BASF heard that the new process
needed 100 atmospheres, the head of its laboratories was horrified. "Just yesterday we had an autoclave under a mere seven
atmospheres flying into the air!" [[9]](#ref-9). Haber opened the lock, but it was Bosch who had to build the door.

<figure class="tall">
  <img src="{{ '/assets/images/posts/ammonia/reactor-karlsruhe.jpg' | relative_url }}" alt="A tall, narrow and rusty steel cylinder with thick bolted flanges, standing on the grass in front of a university building." loading="lazy">
  <figcaption>The door: a high-pressure ammonia reactor that BASF built in 1921, now at the university in Karlsruhe, the city where Haber had his laboratory. Photo: <a href="https://commons.wikimedia.org/wiki/File:Karlsruhe,_Hochdruckreaktor_zur_Ammoniak-Synthese_--_2013_--_5282.jpg">Dietmar Rabich</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, resized.</figcaption>
</figure>

## Let's build one

So I wrote a small model of a reactor, with the numbers of a paper from 1986 that describes an industrial one: 262 atmospheres, and
50 kg of gas every second [[4]](#ref-4). Inside there are two beds of iron catalyst. The gas enters the first one at about 350 °C, the
reaction starts, and since it gives off heat, the gas gets hotter by itself. Hotter means faster, faster means hotter, and everything
goes great until, suddenly, it hits a wall:

<figure>
  <img src="{{ '/assets/images/posts/ammonia/two-beds.svg' | relative_url }}" alt="Chart of ammonia content against temperature. The first bed rises from 3.6% at 349 °C to 15% at 522 °C, where it meets the falling equilibrium line. The gas is cooled to 387 °C, and the second bed rises to 21% at 471 °C, close to the equilibrium line again." loading="lazy">
  <figcaption>The way of the gas through my reactor. In each bed it climbs until it gets close to equilibrium. Then you cool it and you let it climb again.</figcaption>
</figure>

That wall is equilibrium. At 522 °C the gas has 15% ammonia and it can't take more. So what do you do? You cool it down and you send
it to a second bed, where it climbs again up to 21%. It's exactly like climbing a mountain with a break in the middle to catch
your breath. Can't we just add more catalyst? We can, but it's a waste of money. When I went from 30 to 100 cubic meters, more
than three times the catalyst, the production went up by just 20%. The wall doesn't care about your budget!

Does the model work? The equilibrium at 450 °C and 300 atmospheres came out at 35.6%, and the published value is 35.5%
[[5]](#ref-5). Also, the authors of that paper say that if you could hold the best possible temperature at every point of the
reactor, you would need about half of the catalyst. I tried it, and I got 54%. I love it when this happens!

## The traffic jam inside the pellet

But wait, because I was cheating a little. My model believed that the catalyst works perfectly everywhere, and the catalyst is not a
powder. It's pellets, a few millimeters each, full of tiny pores. The gas has to walk in, react, and then the ammonia has to walk
out again through the same narrow corridors. And that's where the trap lies: if the pellet is too big, the ammonia gets stuck in traffic, the
center fills up, and the iron there has very little to do. You paid for the whole pellet, and mostly the outside is working!

To see how bad it is, you have to solve diffusion and reaction together inside a small sphere. Luckily, I happen to have a tool for this
kind of thing. [FEAScript](https://feascript.com/) is my open source finite element library in JavaScript, and I have been building it
for problems exactly like this one. So I cut the pellet into small elements, from the center to the surface, and let it do the work:

<figure>
  <img src="{{ '/assets/images/posts/ammonia/pellet.svg' | relative_url }}" alt="Chart of ammonia from the center to the surface of three pellets. At the surface all have 11%. In the center, the 2 mm pellet has a little more than that, the 6 mm pellet clearly more, and the 10 mm pellet almost 20%, on its way to the equilibrium line at 26%." loading="lazy">
  <figcaption>Ammonia inside three pellets at 450 °C and 262 atmospheres, solved with FEAScript. In the center of the big one, the reaction runs five times slower than at the surface.</figcaption>
</figure>

A pellet of 2 mm uses 93% of its catalyst. One of 10 mm uses only 51%, so half of it is there for decoration! Can we trust it? In 1968,
Dyson and Simon published a formula for real pellets of 6 to 10 mm [[7]](#ref-7), and for 8 mm my numbers differ from it by 0.065 on average,
on a scale from 0 to 1. Not bad for a library that runs in your browser! So why don't we make all the pellets tiny? Because then you have
to push 50 kg of gas every second through something that looks like sand. In engineering, nothing is free.

With pellets of 8 mm, the same reactor needs 85 cubic meters of catalyst instead of 60.

## The bill

So, this is our machine: 1,000 tonnes of ammonia every day, with 85 cubic meters of catalyst. That's a bit more than one big shipping container,
the 40-foot one. Now let's do the math. In 2022 the world made 123 million tonnes of nitrogen for
fertilizer, and the best estimates say that it was feeding 48% of all people, which means 3.85 billion [[3]](#ref-3)
[[6]](#ref-6). In other words, 32 kg of nitrogen per person per year. If the reactor works 90% of the time, we get this:

<figure>
<table>
  <thead><tr><th>Machine</th><th class="num">Ammonia per day</th><th class="num">People it feeds</th></tr></thead>
  <tbody>
    <tr><td>Haber's table, 1909</td><td class="num">2 kg</td><td class="num">about 16</td></tr>
    <tr><td>The first plant, Oppau, 1913 <a href="#ref-8">[8]</a></td><td class="num">30 tonnes</td><td class="num">about 250,000</td></tr>
    <tr class="mine"><td>My reactor</td><td class="num">1,000 tonnes</td><td class="num">about 8.5 million</td></tr>
  </tbody>
</table>
<figcaption>Table 2: How many people each machine feeds, with today's farms and today's diet.</figcaption>
</figure>

Eight and a half million people! From a container and a bit of iron. You would need about 460 of them for everybody who depends on
this reaction, and all their catalyst together would fit in 16 Olympic pools. I don't know about you, but I find this a bit scary.
Four billion people, and 16 swimming pools of rust with some additives.

## The detonator

So, did this reaction really change the size of humanity? I went to check, because it sounds like something that chemical engineers say to
each other to feel better. And yes, it did! In 1999 Vaclav Smil, who wrote a whole book about ammonia, called it the "detonator of the
population explosion". The population of the world, he says, could not have grown from 1.6 billion in 1900 to 6 billion without it.
Airplanes, computers and nuclear energy? Very nice, but none of them comes close [[9]](#ref-9).

<figure>
  <img src="{{ '/assets/images/posts/ammonia/population.svg' | relative_url }}" alt="Line chart of world population from 1900 to 2023. The total rises from 1.6 to 8.1 billion. The part that could be fed without synthetic nitrogen rises from 1.6 to 4.2 billion. The gap between the two opens slowly until 1950 and very fast after that." loading="lazy">
  <figcaption>The world with and without synthetic nitrogen. Estimates of Erisman and others until 2008 <a href="#ref-3">[3]</a>. After that, Our World in Data keeps the share at 48% <a href="#ref-6">[6]</a>.</figcaption>
</figure>

Look at how late it starts. In 1950, 37 years after the first plant, only 8% of the people depended on it. Then it takes off! If we cut the
century into four pieces and ask who fed the new people of each piece, the answer changes completely:

<figure>
  <img src="{{ '/assets/images/posts/ammonia/growth.svg' | relative_url }}" alt="Bar chart of world population growth in four periods of 25 years. 1900 to 1925: 0.4 billion, 22% fed by synthetic nitrogen. 1925 to 1950: 0.5 billion, 24%. 1950 to 1975: 1.6 billion, 57%. 1975 to 2000: 2.1 billion, 77%." loading="lazy">
  <figcaption>The growth of the world population, and how much of it matches the growth of the people fed by synthetic nitrogen. My calculation from the same estimates <a href="#ref-3">[3]</a>, <a href="#ref-6">[6]</a>.</figcaption>
</figure>

But let's be fair, because the ammonia didn't make the babies! The population exploded mainly because people, and especially children, stopped
dying so early, while families were still big [[10]](#ref-10).

<figure>
  <img src="{{ '/assets/images/posts/ammonia/births-deaths.svg' | relative_url }}" alt="Two line charts. Left: children who die before age 5, of every 100 born, fall from 41 in 1900 to 4 in 2023. Right: births per year rise from 92 million in 1950 to 132 million in 2023, while deaths go from 48 to 62 million." loading="lazy">
  <figcaption>Left: child deaths <a href="#ref-11">[11]</a>. Right: births and deaths per year; the colored area is the growth, and the bump at the end is the pandemic <a href="#ref-12">[12]</a>.</figcaption>
</figure>

In 1900, 41 of every 100 children died before their fifth birthday. Today it's 4. And look at the deaths on the right. In 2000 the
world had two and a half times the people of 1950, and almost the same number of deaths per year!

In other words, better health lit the match, and the nitrogen made sure that there was enough food on the table. Also, nobody can rerun
the twentieth century without Haber and Bosch. Maybe we would have fewer people, maybe we would eat much less meat, and probably a bit of both.

## The other side of the key

I would love to finish here, but the same key opens some other doors too. With ammonia you make fertilizer, and with the same
ammonia you make explosives, so when the British Navy cut off the nitrate from Chile in the First World War, Germany could
continue without it [[2]](#ref-2). Haber himself went to Ypres in 1915 to watch the first big attack with chlorine gas,
which was his project [[13]](#ref-13). Three years later he got the Nobel Prize for the ammonia. I don't think that there is another
person in the history of science with such a heavy plus and such a heavy minus in the same line.

And there is also the smaller bill, the one that comes every month. The hydrogen usually comes from natural gas, and the whole process
is responsible for about 3% of the CO₂ emissions of the world [[14]](#ref-14). We have a lock on the fridge, we have the key, but the
key runs on gas. That's why so many people now try to make ammonia with hydrogen from water and electricity. The reactor would be more or
less the same. After more than a century, nobody has found a better door.

## Verdict

So, how many people can one reactor feed? About 8.5 million, with a pile of iron that you could park in front of your house (please
don't). We talk all day about chips, rockets and AI, but if I had to choose the one machine that we can't switch off, it would be this
one, and most people don't even know its name.

And now the fine print. My reactor is a simplified one. There is no pressure drop, the catalyst never gets old, and I had to assume how
difficult the corridors inside the pellet are. A real one needs more catalyst. It also makes ammonia from clean gas that somebody else prepared, and preparing it is
the most expensive part. The 48% is an estimate, and the 32 kg per person is an average of how we farm and eat today. With less
waste and less meat, the same reactor could feed many more. Still, the next time that you eat a slice of bread, remember that about
half of the nitrogen in you has passed through a hot steel tube like this one [[14]](#ref-14). You are partly a product of chemical engineering. You're welcome!

## References

<ol class="references">
  <li id="ref-1">Wikipedia, "<a href="https://en.wikipedia.org/wiki/History_of_the_Haber_process">History of the Haber process</a>", after the books of Vaclav Smil and Thomas Hager.</li>
  <li id="ref-2">Science History Institute, "<a href="https://www.sciencehistory.org/stories/magazine/dirty-business/">Dirty business</a>". <em>Distillations</em>.</li>
  <li id="ref-3">Jan Willem Erisman and others, "<a href="https://doi.org/10.1038/ngeo325">How a century of ammonia synthesis changed the world</a>". <em>Nature Geoscience</em>, 2008.</li>
  <li id="ref-4">Bengt Månsson and Bjarne Andresen, "<a href="https://www.fys.ku.dk/~andresen/BAhome/ownpapers/ammonia.pdf">Optimal temperature profile for an ammonia reactor</a>". <em>Industrial &amp; Engineering Chemistry Process Design and Development</em>, 1986. The equation of state, the equilibrium and the kinetics (Temkin–Pyzhev, with Nielsen's constants) are from here.</li>
  <li id="ref-5">"<a href="https://www.sciencedirect.com/science/article/pii/S1110062120304670">Simple new correlation for the prediction of equilibrium constant (K<sub>P</sub>) of Haber reaction covering the industrial conditions</a>".</li>
  <li id="ref-6">Our World in Data, "<a href="https://ourworldindata.org/how-many-people-does-synthetic-fertilizer-feed">How many people does synthetic fertilizer feed?</a>", and its data on nitrogen production, from the FAO.</li>
  <li id="ref-7">Diogo Jorqueira and others, "<a href="https://doi.org/10.4236/aces.2018.83009">Modeling and numerical simulation of ammonia synthesis reactors using compositional approach</a>". <em>Advances in Chemical Engineering and Science</em>, 2018. The formula of Dyson and Simon (1968) is printed there.</li>
  <li id="ref-8">BASF, "<a href="https://www.basf.com/rs/sr/who-we-are/History/chronology/1902-1924/1913">First ammonia synthesis plant</a>".</li>
  <li id="ref-9">Vaclav Smil, "<a href="https://www.nature.com/articles/22672">Detonator of the population explosion</a>". <em>Nature</em> 400, 1999.</li>
  <li id="ref-10">Our World in Data, "<a href="https://ourworldindata.org/demographic-transition">Demographic transition</a>".</li>
  <li id="ref-11">Our World in Data, "<a href="https://ourworldindata.org/grapher/global-child-mortality-timeseries">Global child mortality</a>". Data from Gapminder and the UN Inter-agency Group for Child Mortality Estimation.</li>
  <li id="ref-12">Our World in Data, "<a href="https://ourworldindata.org/grapher/births-and-deaths-projected-to-2100">Births and deaths</a>". Data from UN World Population Prospects 2024.</li>
  <li id="ref-13">Wikipedia, "<a href="https://en.wikipedia.org/wiki/Fritz_Haber">Fritz Haber</a>".</li>
  <li id="ref-14">Wikipedia, "<a href="https://en.wikipedia.org/wiki/Haber_process">Haber process</a>".</li>
</ol>

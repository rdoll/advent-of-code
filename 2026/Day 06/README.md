# 2026 Day 06

## Part One

https://adventofcode.com/2026/day/6

<article class="day-desc"><h2>--- Day 6: Obscured Airfield ---</h2><p>Visibility from the storms is so bad that you don't even notice the towering <a href="https://en.wikipedia.org/wiki/Air_traffic_control#Airport_traffic_control_tower" target="_blank">control tower</a> until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of <em>pixie dust</em> is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.</p>
<p>Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a <em>large, square grid of lights</em>; each light is connected to the orthogonally (<span title="Yep, still dishonorable.">not diagonally</span>) adjacent lights by <em>wires</em>.</p>
<p>There's just one problem: the lighting system is currently <em>all tangled up</em>, and the Elves are having trouble untangling it. Fortunately, it comes with an <em>instruction manual</em> (your puzzle input) which describes <em>which lights are connected</em> to which other lights.</p>
<p>For example, suppose you had the following instruction manual:</p>
<pre><code>7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
</code></pre>
<p>Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line <code>7-8</code> means "light <code>7</code> is connected to light <code>8</code>", while the line <code>5-7,6,2</code> means "light <code>5</code> is connected to light <code>7</code>, light <code>6</code>, and light <code>2</code>" (but says nothing about whether lights <code>7</code>, <code>6</code>, or <code>2</code> are connected with each other). Connections aren't directional; <code>1-2</code> means the same thing as <code>2-1</code>.</p>
<p>Visually, the above example unfolds into the following shape:</p>
<pre><code>4--9--2
|  |  |
1--<em>6</em>--5
|  |  |
3--8--7
</code></pre>
<p>To begin, the Elves would like to know the ID of the light which is <em>exactly in the middle of the grid</em>. In the above example, the ID of the light in the middle of the grid is <code><em>6</em></code>.</p>
<p>Analyze the wire connections described in the instruction manual. <em>What is the ID of the light which is exactly in the middle of the grid?</em></p>
</article>

### My Solution

* My input was [input.txt](input.txt)
* I wrote [part1.py](part1.py)
* My [part1-output.txt](part1-output.txt) was correct

## Part Two

See [README2.md](README2.md)

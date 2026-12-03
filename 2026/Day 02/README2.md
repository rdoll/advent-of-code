# 2026 Day 02

## Part One

See [README.md](README.md)

## Part Two

https://adventofcode.com/2026/day/2#part2

<article class="day-desc"><h2 id="part2">--- Part Two ---</h2><p>Unfortunately, you've confirmed the Elves' suspicions: this program simply <em>won't take the robot far enough</em>.</p>
<p>The Elves would just give the robot a longer program, but some of the keys on their keyboard are broken, so they can't type the letters they need. The only thing they can do is <em>rearrange the colors in the existing program</em>.</p>
<p>However, they do know a trick for making the robot travel long distances. Whenever the robot is about to move, it should always get the instruction that would <em>cause it to move the furthest</em>. So, if the robot is at an <em>orange</em> waypoint, it would be best if the robot's next instruction were <code>o</code> (for distance 6); if there aren't any <code>o</code> instructions left, the next-best instruction would be <code>r</code> (for distance 5), and so on.</p>
<p>So, your job is to rearrange the colors in the robot's program so that each color causes the robot to move as far as possible. For example, suppose the robot had an initial program of <code>rybryb</code>:</p>
<ul>
<li>The robot starts at a <em>red</em> waypoint.</li>
<li>The first instruction in the rearranged program could be <code>r</code> (distance 6), <code>y</code> (distance 2), or <code>b</code> (distance 4), so the first instruction should be <code>r</code>.</li>
<li>The next instruction could again be <code>r</code> (distance 6), <code>y</code> (distance 2), or <code>b</code> (distance 4), so the next instruction should be <code>r</code>.</li>
<li>Next, there are no more <code>r</code> instructions left to use; the options are <code>y</code> (distance 2) or <code>b</code> (distance 4). So, the next instruction should be <code>b</code>.</li>
<li>Now, the options are <code>b</code> (distance 6) or <code>y</code> (distance 4), so the next instruction should again be <code>b</code>.</li>
<li>Finally, the only instructions left are all <code>y</code>, so the last two instructions will both be <code>y</code> (distance 4, then distance 6).</li>
</ul>
<p>So, the program <code>rybryb</code> could be rearranged into <code>rrbbyy</code>, giving a total distance of <code><em>32</em></code>.</p>
<p>Here are a few more examples:</p>
<ul>
<li>The program <code>vrvbvg</code> could be rearranged into <code>rvvvbg</code>, a total distance of <code><em>33</em></code>.</li>
<li>The program <code>groovyyoyo</code> could be rearranged for a total distance of <code><em>55</em></code>.</li>
<li>The program <code>roygbvroygbvroygbv</code> could be rearranged for a total distance of <code><em>103</em></code>.</li>
</ul>
<p>Use the Elves' trick to rearrange the instructions in the program. Starting at a red waypoint, <em>what distance would the rearranged program cause the robot to travel?</em></p>
</article>

### My Solution

* My input was [input.txt](input.txt)
* I wrote [part2.py](part2.py)
* My [part2-output.txt](part2-output.txt) was correct

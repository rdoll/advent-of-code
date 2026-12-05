# 2026 Day 03

## Part One

See [README.md](README.md)

## Part Two

https://adventofcode.com/2026/day/3#part2

<article class="day-desc"><h2 id="part2">--- Part Two ---</h2><p>As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be <em>rotated</em>!</p>
<p>Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:</p>
<pre><code>#...#
.....
.....
.....
#...#
</code></pre>
<pre><code>.#...
....#
.....
#....
...#.
</code></pre>
<pre><code>..#..
.....
#...#
.....
..#..
</code></pre>
<pre><code>....#..
.......
#......
.......
......#
.......
..#....
</code></pre>
<p>These maps each contain <code><em>6</em></code> squares (four small squares, a <span title="What do you call a psychic Dwarf who has escaped from prison? A small medium at large!">medium</span> square, and a large square):</p>
<pre><code>#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
</code></pre>
<pre><code>..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
</code></pre>
<p>This map contains <code><em>5</em></code> squares:</p>
<pre><code>#.###
.##.#
##.##
.#.#.
.##.#
</code></pre>
<p>This map contains <code><em>196</em></code> squares:</p>
<pre><code>#######
#######
#######
#######
#######
#######
#######
</code></pre>
<p>Analyze your map again. Allowing for rotated squares, <em>how many squares does the map contain?</em></p>
</article>

### My Solution

* My input was [input.txt](input.txt)
* I wrote [part2.py](part2.py)
* My [part2-output.txt](part2-output.txt) was correct

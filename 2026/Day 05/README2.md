# 2026 Day 05

## Part One

See [README.md](README.md)

## Part Two

https://adventofcode.com/2026/day/5#part2

<article class="day-desc"><h2 id="part2">--- Part Two ---</h2><p>Sometimes, when their code is <a href="https://xkcd.com/303/" target="_blank">compiling</a>, the Elves have time for <em>more</em> than three button presses. They'd like to know <em>every</em> number they can make using the buttons on the fancy microwave.</p>
<p>Of course, even fancy microwaves have limits, regardless of what the fancy salespeople want you to believe. In this case, the fancy microwave's screen can only display <em>at most four digits</em>. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead <em>does nothing</em>.</p>
<p>So, if the displayed value were <code>4096</code>, pushing <code>[*2]</code> would change the value to <code>8192</code>. However, pushing <code>[*2]</code> while the screen shows <code>8192</code> would have no effect, leaving the displayed value as <code>8192</code>.</p>
<p>Consider the above example again. Starting from <code>0</code>, you could obtain many different numbers with <em>any number of button presses</em>. The sum of every distinct number you could obtain is <code><em>35332647</em></code>.</p>
<p><em>What is the sum of every number reachable in any number of button presses?</em></p>
</article>

### My Solution

* My input was [input.txt](input.txt)
* I wrote [part2.py](part2.py)
* My [part2-output.txt](part2-output.txt) was correct
